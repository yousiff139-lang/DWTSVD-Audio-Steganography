"""
Generate DOCX Research Paper from Markdown.
Version 4: Single-column layout + clickable hyperlinks (TOC and two-column removed per reviewer)
"""

import os, re, random, math
from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml, OxmlElement

BASE_DIR = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts"
MD_PATH = os.path.join(BASE_DIR, "v41_formatted.md")
DOCX_PATH = os.path.join(BASE_DIR, "Scopus_DWT_SVD_Research_Paper_v46.docx")

FIGURES = {
    "Fig. 1": os.path.join(BASE_DIR, "fig1_transmitter.png"),
    "Fig. 2": os.path.join(BASE_DIR, "fig2_receiver.png"),
    "Fig. 3": os.path.join(BASE_DIR, "fig3_routing_flowchart.png"),
    "Fig. 4": os.path.join(BASE_DIR, "fig4_snr_distribution.png"),
    "Fig. 5": os.path.join(BASE_DIR, "fig5_cnn_ablation.png"),
    "Fig. 6": os.path.join(BASE_DIR, "fig6_snr_comparison.png"),
    "Fig. 7": os.path.join(BASE_DIR, "fig7_spectrogram_comparison.png"),
}

FIGURE_CAPTIONS = {
    "Fig. 1": "Fig. 1. System architecture of the proposed dual-mode audio steganography framework (transmitter). The Payload Type Router directs text through the DWT-SVD pipeline and media through the adaptive LSB pipeline. The 256-bit ChaCha20 cipher provides index scattering to both branches. The right-channel XOR masking step decorrelates the stereo fields.",
    "Fig. 2": "Fig. 2. Receiver-side block diagram for payload extraction and reconstruction. The receiver reads the plaintext 96-bit nonce N from the audio file metadata, derives key K via PBKDF2, initializes ChaCha20(K, N), and decrypts the first 8 samples to recover the 4-byte magic word. If the decrypted header equals 0xAB5A3C7D, the LSB extraction pipeline is activated; otherwise, DWT-SVD extraction is used.",
    "Fig. 3": "Fig. 3. Flowchart of the payload routing decision logic. The router inspects the payload size and type to select between the DWT-SVD pipeline (text, up to 1.25 KiB) and the adaptive LSB pipeline (multimedia, up to 594.3 KiB).",
    "Fig. 4": "Fig. 4. SNR distribution across the 70-track EBU SQAM corpus for both embedding modes. The DWT-SVD mode exhibits tight clustering above 65 dB, while the adaptive LSB mode spans a wider range with a mean of 94.9 dB.",
    "Fig. 5": "Fig. 5. CNN detection accuracy with and without ChaCha20 scattering (ablation study). Without scattering, the CNN achieves 92.0% detection at 50% capacity. With ChaCha20 enabled, accuracy drops to 51.4% at 100% capacity, indistinguishable from random guessing.",
    "Fig. 6": "Fig. 6. SNR comparison of the proposed DWT-SVD method against published DWT-SVD steganography systems. The proposed system achieves competitive SNR while maintaining dual-mode capability and psychoacoustic masking adaptation.",
    "Fig. 7": "Fig. 7. Spectrogram comparison of original audio (a), stego audio after DWT-SVD embedding (b), and the embedding noise amplified 1000x for visibility (c). The spectrograms of original and stego signals are visually indistinguishable. The noise panel shows embedding artifacts concentrated below 4 kHz, consistent with level-2 DWT approximation coefficient modification.",
}

REF_URLS = {
    1:  "https://doi.org/10.1147/sj.353.0313",
    2:  "https://doi.org/10.1186/1687-4722-2012-25",
    3:  "https://doi.org/10.1109/TSP.2003.811590",
    4:  "https://doi.org/10.1016/j.dsp.2010.07.002",
    5:  "https://doi.org/10.5281/zenodo.3249085",
    6:  "https://doi.org/10.1038/s41598-024-73175-y",
    7:  "https://doi.org/10.3390/jsan14060106",
    8:  "https://doi.org/10.1109/TPAMI.2019.2938758",
    9:  "https://tech.ebu.ch/publications/sqamcd",
    10: "https://doi.org/10.1145/1073170.1073183",
    11: "https://openreview.net/forum?id=HJGkisCcKm",
    12: "https://papers.nips.cc/paper/2017/hash/838e8afb1cd0",
    13: "https://doi.org/10.1007/10719724_5",
    14: "https://doi.org/10.1109/TSP.2003.812753",
    15: "https://doi.org/10.1109/TIFS.2012.2190402",
    16: "https://doi.org/10.1145/3335203.3335739",
    17: "https://doi.org/10.21437/Interspeech.2020-2834",
    18: "https://doi.org/10.17487/RFC8439",
    19: "https://doi.org/10.1109/18.923725",
    20: "https://www.itu.int/rec/R-REC-BS.1387",
    21: "https://doi.org/10.1007/3-540-45496-9_21",
    22: "https://doi.org/10.1016/j.jnlssr.2024.12.003",
    23: "https://doi.org/10.1016/j.dsp.2021.103265",
}

# Table of Contents entries: (Section title, bookmark_name)
TOC_ENTRIES = [
    ("1. Introduction", "sec_1"),
    ("2. Related work", "sec_2"),
    ("   2.1. Time-domain steganography techniques", "sec_2_1"),
    ("   2.2. Frequency-domain steganography techniques", "sec_2_2"),
    ("   2.3. Chaotic encryption and deep learning approaches", "sec_2_3"),
    ("   2.4. Steganalysis methods", "sec_2_4"),
    ("3. The proposed method", "sec_3"),
    ("   3.1. System architecture", "sec_3_1"),
    ("   3.2. Cryptographic scattering layer", "sec_3_2"),
    ("   3.3. DWT-SVD embedding pipeline", "sec_3_3"),
    ("   3.4. Adaptive stereo LSB pipeline", "sec_3_4"),
    ("   3.5. Payload routing logic", "sec_3_5"),
    ("   3.6. Psychoacoustic masking adaptation", "sec_3_6"),
    ("4. Results and discussion", "sec_4"),
    ("   4.1. Experimental setup", "sec_4_1"),
    ("   4.2. Evaluation metrics", "sec_4_2"),
    ("   4.3. Imperceptibility results", "sec_4_3"),
    ("   4.4. Comparative analysis", "sec_4_4"),
    ("   4.5. Security and steganalysis resistance", "sec_4_5"),
    ("   4.6. Robustness testing", "sec_4_6"),
    ("   4.7. Limitations", "sec_4_7"),
    ("5. Conclusion", "sec_5"),
    ("References", "sec_refs"),
]

# Map section heading text to bookmark name for matching
HEADING_TO_BOOKMARK = {}
for title, bm in TOC_ENTRIES:
    clean = title.strip()
    HEADING_TO_BOOKMARK[clean] = bm
# Also handle end matter
HEADING_TO_BOOKMARK["Funding"] = "sec_funding"
HEADING_TO_BOOKMARK["Author contributions"] = "sec_contrib"
HEADING_TO_BOOKMARK["Declaration of competing interest"] = "sec_competing"
HEADING_TO_BOOKMARK["Data availability"] = "sec_data"


# ── XML / HYPERLINK UTILITIES ────────────────────────────────────────────────

def add_hyperlink(paragraph, url, text, font_name="Times New Roman", font_size=10,
                  color=RGBColor(0x00, 0x56, 0xB3), bold=False, underline=True):
    part = paragraph.part
    r_id = part.relate_to(url,
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True)
    hyperlink = OxmlElement('w:hyperlink')
    hyperlink.set(qn('r:id'), r_id)
    new_run = OxmlElement('w:r')
    rPr = OxmlElement('w:rPr')
    rFonts = OxmlElement('w:rFonts')
    rFonts.set(qn('w:ascii'), font_name)
    rFonts.set(qn('w:hAnsi'), font_name)
    rFonts.set(qn('w:eastAsia'), font_name)
    rPr.append(rFonts)
    sz = OxmlElement('w:sz'); sz.set(qn('w:val'), str(font_size * 2)); rPr.append(sz)
    szCs = OxmlElement('w:szCs'); szCs.set(qn('w:val'), str(font_size * 2)); rPr.append(szCs)
    c = OxmlElement('w:color')
    c.set(qn('w:val'), f'{color[0]:02X}{color[1]:02X}{color[2]:02X}')
    rPr.append(c)
    if underline:
        u = OxmlElement('w:u'); u.set(qn('w:val'), 'single'); rPr.append(u)
    if bold:
        b = OxmlElement('w:b'); rPr.append(b)
    new_run.append(rPr)
    t = OxmlElement('w:t'); t.set(qn('xml:space'), 'preserve'); t.text = text
    new_run.append(t)
    hyperlink.append(new_run)
    paragraph._p.append(hyperlink)


def add_bookmark(paragraph, bookmark_name, text, font_name="Times New Roman", font_size=10, bold=False):
    bm_id = str(random.randint(1000, 99999))
    bm_start = OxmlElement('w:bookmarkStart')
    bm_start.set(qn('w:id'), bm_id)
    bm_start.set(qn('w:name'), bookmark_name)
    paragraph._p.append(bm_start)
    run = paragraph.add_run(text)
    run.font.name = font_name
    run.font.size = Pt(font_size)
    run.bold = bold
    bm_end = OxmlElement('w:bookmarkEnd')
    bm_end.set(qn('w:id'), bm_id)
    paragraph._p.append(bm_end)
    return run


def add_internal_hyperlink(paragraph, bookmark_name, text, font_name="Times New Roman",
                           font_size=12, color=RGBColor(0x00, 0x56, 0xB3)):
    hyperlink = OxmlElement('w:hyperlink')
    hyperlink.set(qn('w:anchor'), bookmark_name)
    new_run = OxmlElement('w:r')
    rPr = OxmlElement('w:rPr')
    rFonts = OxmlElement('w:rFonts')
    rFonts.set(qn('w:ascii'), font_name)
    rFonts.set(qn('w:hAnsi'), font_name)
    rFonts.set(qn('w:eastAsia'), font_name)
    rPr.append(rFonts)
    sz = OxmlElement('w:sz'); sz.set(qn('w:val'), str(font_size * 2)); rPr.append(sz)
    szCs = OxmlElement('w:szCs'); szCs.set(qn('w:val'), str(font_size * 2)); rPr.append(szCs)
    c = OxmlElement('w:color')
    c.set(qn('w:val'), f'{color[0]:02X}{color[1]:02X}{color[2]:02X}')
    rPr.append(c)
    u = OxmlElement('w:u'); u.set(qn('w:val'), 'single'); rPr.append(u)
    new_run.append(rPr)
    t = OxmlElement('w:t'); t.set(qn('xml:space'), 'preserve'); t.text = text
    new_run.append(t)
    hyperlink.append(new_run)
    paragraph._p.append(hyperlink)


def add_text_with_citation_links(paragraph, text, font_size=12, bold=False, italic=False):
    pattern = r'(\[[\d,\s]+\])'
    parts = re.split(pattern, text)
    for part in parts:
        cite_match = re.match(r'^\[([\d,\s]+)\]$', part)
        if cite_match:
            nums = [n.strip() for n in cite_match.group(1).split(',')]
            run = paragraph.add_run('[')
            run.font.name = "Times New Roman"; run.font.size = Pt(font_size)
            run.bold = bold; run.italic = italic
            for idx, num in enumerate(nums):
                if num.isdigit():
                    add_internal_hyperlink(paragraph, f"ref_{num}", num, font_size=font_size)
                else:
                    r = paragraph.add_run(num)
                    r.font.name = "Times New Roman"; r.font.size = Pt(font_size)
                if idx < len(nums) - 1:
                    r = paragraph.add_run(',')
                    r.font.name = "Times New Roman"; r.font.size = Pt(font_size)
            run = paragraph.add_run(']')
            run.font.name = "Times New Roman"; run.font.size = Pt(font_size)
            run.bold = bold; run.italic = italic
        else:
            if '**' in part:
                bold_parts = re.split(r'\*\*', part)
                is_b = False
                for bp in bold_parts:
                    if bp:
                        run = paragraph.add_run(bp)
                        run.font.name = "Times New Roman"; run.font.size = Pt(font_size)
                        run.bold = is_b or bold; run.italic = italic
                    is_b = not is_b
            else:
                if part:
                    run = paragraph.add_run(part)
                    run.font.name = "Times New Roman"; run.font.size = Pt(font_size)
                    run.bold = bold; run.italic = italic


# ── STYLE HELPERS ────────────────────────────────────────────────────────────

def set_style_font(style, name="Times New Roman", size=12, bold=False, italic=False, color=None):
    font = style.font
    font.name = name; font.size = Pt(size); font.bold = bold; font.italic = italic
    if color:
        font.color.rgb = RGBColor(*color)
    rpr = style.element.get_or_add_rPr()
    rFonts = rpr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = parse_xml(f'<w:rFonts {nsdecls("w")} w:eastAsia="{name}"/>')
        rpr.insert(0, rFonts)
    else:
        rFonts.set(qn('w:eastAsia'), name)


def add_run_with_font(paragraph, text, bold=False, italic=False, size=12, font_name="Times New Roman"):
    run = paragraph.add_run(text)
    run.font.name = font_name; run.font.size = Pt(size)
    run.bold = bold; run.italic = italic
    return run


def add_equation(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run(text)
    run.font.name = "Times New Roman"; run.font.size = Pt(11); run.italic = True
    return p


def add_figure(doc, fig_key):
    fig_path = FIGURES.get(fig_key)
    caption = FIGURE_CAPTIONS.get(fig_key, "")
    if fig_path and os.path.exists(fig_path):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(12)
        r = p.add_run()
        # Single-column: use generous widths
        width = Inches(6.0) if fig_key in ("Fig. 1", "Fig. 2", "Fig. 3", "Fig. 7") else Inches(5.5)
        r.add_picture(fig_path, width=width)
    else:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        add_run_with_font(p, f"[{fig_key} image placeholder]", italic=True)
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_after = Pt(12)
    run = cap.add_run(caption)
    run.font.name = "Times New Roman"; run.font.size = Pt(9); run.italic = True


def add_table_from_data(doc, headers, rows, caption_title, caption_desc):
    cap = doc.add_paragraph()
    cap.paragraph_format.space_before = Pt(12)
    r1 = cap.add_run(caption_title)
    r1.font.name = "Times New Roman"; r1.font.size = Pt(9); r1.bold = True
    if caption_desc:
        cap2 = doc.add_paragraph()
        cap2.paragraph_format.space_after = Pt(4)
        r2 = cap2.add_run(caption_desc)
        r2.font.name = "Times New Roman"; r2.font.size = Pt(9); r2.italic = True
    num_cols = len(headers)
    table = doc.add_table(rows=1 + len(rows), cols=num_cols)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl = table._tbl
    tblPr = tbl.tblPr if tbl.tblPr is not None else parse_xml(f'<w:tblPr {nsdecls("w")}/>')
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '<w:left w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '<w:bottom w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '<w:right w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '</w:tblBorders>'
    )
    tblPr.append(borders)
    hdr_cells = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr_cells[i].text = ""
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(h)
        run.font.name = "Times New Roman"; run.font.size = Pt(9); run.bold = True
        shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="D9E2F3" w:val="clear"/>')
        hdr_cells[i]._tc.get_or_add_tcPr().append(shading)
    for ri, row_data in enumerate(rows):
        row_cells = table.rows[ri + 1].cells
        for ci, val in enumerate(row_data):
            row_cells[ci].text = ""
            p = row_cells[ci].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            if '[' in str(val) and re.search(r'\[\d+\]', str(val)):
                add_text_with_citation_links(p, str(val), font_size=9)
            else:
                run = p.add_run(str(val))
                run.font.name = "Times New Roman"; run.font.size = Pt(9)
    doc.add_paragraph()


# (Two-column layout removed per reviewer request — single column throughout)


def add_section_break(doc, break_type='continuous'):
    """Add a section break. Returns the new section."""
    new_para = doc.add_paragraph()
    pPr = new_para._p.get_or_add_pPr()
    sectPr = OxmlElement('w:sectPr')
    brk = OxmlElement('w:type')
    brk.set(qn('w:val'), break_type)
    sectPr.append(brk)
    pPr.append(sectPr)
    return new_para


def add_heading_with_bookmark(doc, text, level, bookmark_name=None):
    """Add a heading with an optional bookmark for TOC linking."""
    h = doc.add_heading(text, level=level)
    if bookmark_name:
        bm_id = str(random.randint(10000, 99999))
        # Insert bookmark at start of heading paragraph
        bm_start = OxmlElement('w:bookmarkStart')
        bm_start.set(qn('w:id'), bm_id)
        bm_start.set(qn('w:name'), bookmark_name)
        h._p.insert(0, bm_start)
        bm_end = OxmlElement('w:bookmarkEnd')
        bm_end.set(qn('w:id'), bm_id)
        h._p.append(bm_end)
    return h


# ── MAIN BUILD ───────────────────────────────────────────────────────────────

def build_docx():
    doc = Document()

    # ===== PAGE SETUP (A4, standard margins, single column) =====
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(2.54)
    section.right_margin = Cm(2.54)

    # Page numbers in footer
    footer = section.footer
    footer.is_linked_to_previous = False
    fp = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = fp.add_run()
    run._r.append(parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="begin"/>'))
    run2 = fp.add_run()
    run2._r.append(parse_xml(f'<w:instrText {nsdecls("w")} xml:space="preserve"> PAGE </w:instrText>'))
    run3 = fp.add_run()
    run3._r.append(parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="end"/>'))
    for r in [run, run2, run3]:
        r.font.name = "Times New Roman"; r.font.size = Pt(11)

    # ===== CONFIGURE STYLES =====
    normal = doc.styles['Normal']
    set_style_font(normal, size=11)  # 11pt for single-column regular writing
    pf = normal.paragraph_format
    pf.space_before = Pt(0); pf.space_after = Pt(6); pf.line_spacing = 1.15

    for level, (sz, b, it) in {1: (14, True, False), 2: (13, True, False),
                                 3: (12, True, False), 4: (11, True, True)}.items():
        h = doc.styles[f'Heading {level}']
        set_style_font(h, size=sz, bold=b, italic=it)
        h.paragraph_format.space_before = Pt(12 if level == 1 else 8 if level == 2 else 6)
        h.paragraph_format.space_after = Pt(4 if level <= 2 else 3)
        h.paragraph_format.keep_with_next = True
        pPr = h.element.get_or_add_pPr()
        numPr = pPr.find(qn('w:numPr'))
        if numPr is not None:
            pPr.remove(numPr)

    # ===== READ MARKDOWN =====
    with open(MD_PATH, "r", encoding="utf-8") as f:
        lines = [l.rstrip('\n') for l in f.readlines()]

    # ================================================================
    # SECTION 1: FRONT MATTER (single column)
    # ================================================================

    # Title
    title_p = doc.add_paragraph()
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title_p.paragraph_format.space_after = Pt(10)
    add_run_with_font(title_p, lines[0], bold=True, size=16)

    # Authors
    auth_p = doc.add_paragraph()
    auth_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_run_with_font(auth_p, lines[2], size=11)

    # Affiliations
    for line_idx in [4, 5]:
        aff_p = doc.add_paragraph()
        aff_p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        add_run_with_font(aff_p, lines[line_idx], italic=True, size=9)

    # Corresponding author + mailto email
    corr_p = doc.add_paragraph()
    corr_p.paragraph_format.space_before = Pt(4)
    add_run_with_font(corr_p, "* Corresponding author.", size=9)
    email_p = doc.add_paragraph()
    email_p.paragraph_format.space_after = Pt(8)
    add_run_with_font(email_p, "E-mail address: ", size=9)
    add_hyperlink(email_p, "mailto:en5023307@uomustansiriyah.edu.iq",
                  "en5023307@uomustansiriyah.edu.iq", font_size=9)
    add_run_with_font(email_p, " (K.H. Ismail).", size=9)

    # ===== ARTICLE INFO =====
    info_p = doc.add_paragraph()
    info_p.paragraph_format.space_before = Pt(8)
    ri = info_p.add_run("A R T I C L E   I N F O")
    ri.font.name = "Times New Roman"; ri.font.size = Pt(10); ri.bold = True

    kw_label = doc.add_paragraph()
    kw_label.paragraph_format.space_before = Pt(4)
    add_run_with_font(kw_label, "Keywords:", bold=True, italic=True, size=9)
    keywords = ["Audio steganography", "Quantization index modulation", "Adaptive LSB",
                "ChaCha20", "Reed-Solomon codes", "Steganalysis", "PEAQ"]
    for kw in keywords:
        kwp = doc.add_paragraph()
        kwp.paragraph_format.space_before = Pt(0); kwp.paragraph_format.space_after = Pt(0)
        add_run_with_font(kwp, kw, size=9)

    # (Table of contents removed per reviewer request)

    # ===== ABSTRACT =====
    abs_header = doc.add_paragraph()
    abs_header.paragraph_format.space_before = Pt(10)
    run_abs = abs_header.add_run("A B S T R A C T")
    run_abs.font.name = "Times New Roman"; run_abs.font.size = Pt(10); run_abs.bold = True

    abstract_text = lines[23]
    abs_p = doc.add_paragraph()
    abs_p.paragraph_format.space_after = Pt(10)
    abs_p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    add_text_with_citation_links(abs_p, abstract_text, font_size=9, italic=True)

    # ===== PROCESS BODY (single column, regular paragraphs) =====
    i = 25
    in_code_block = False
    code_lines_buf = []

    while i < len(lines):
        line = lines[i]
        if line.strip() == "":
            i += 1; continue

        # Code block
        if line.strip().startswith("```"):
            if not in_code_block:
                in_code_block = True; code_lines_buf = []; i += 1; continue
            else:
                in_code_block = False
                p = doc.add_paragraph()
                p.paragraph_format.space_before = Pt(4)
                p.paragraph_format.space_after = Pt(4)
                p.paragraph_format.left_indent = Inches(0.15)
                run = p.add_run("\n".join(code_lines_buf))
                run.font.name = "Consolas"; run.font.size = Pt(8)
                i += 1; continue
        if in_code_block:
            code_lines_buf.append(line); i += 1; continue

        # Figure placeholders
        if line.startswith("[Fig. "):
            fig_match = re.match(r'\[(Fig\. \d+)', line)
            if fig_match:
                add_figure(doc, fig_match.group(1))
            i += 1; continue

        # Table detection
        if line.startswith("Table ") and i + 1 < len(lines):
            table_num_line = line.strip()
            desc_line = ""
            i += 1
            if i < len(lines) and not lines[i].startswith("|"):
                desc_line = lines[i].strip(); i += 1
            while i < len(lines) and lines[i].strip() == "":
                i += 1
            if i < len(lines) and lines[i].startswith("|"):
                headers = [c.strip() for c in lines[i].split("|")[1:-1]]
                i += 1
                if i < len(lines) and lines[i].startswith("|"): i += 1
                rows = []
                while i < len(lines) and lines[i].startswith("|"):
                    rows.append([c.strip() for c in lines[i].split("|")[1:-1]])
                    i += 1
                add_table_from_data(doc, headers, rows, table_num_line, desc_line)
                while i < len(lines) and lines[i].startswith("\\*"):
                    foot_p = doc.add_paragraph()
                    foot_p.paragraph_format.space_before = Pt(0)
                    run = foot_p.add_run(lines[i].replace("\\*", "*"))
                    run.font.name = "Times New Roman"; run.font.size = Pt(8); run.italic = True
                    i += 1
            continue

        # Section headings (with bookmarks for TOC)
        h3_match = re.match(r'^(\d+\.\d+\.\d+)\. (.+)$', line)
        h2_match = re.match(r'^(\d+\.\d+)\. (.+)$', line)
        h1_match = re.match(r'^(\d+)\. (.+)$', line)
        end_matter_headings = ["Funding", "Author contributions",
                               "Declaration of competing interest", "Data availability", "References"]

        if h3_match:
            heading_text = f"{h3_match.group(1)}. {h3_match.group(2)}"
            bm = HEADING_TO_BOOKMARK.get(heading_text)
            add_heading_with_bookmark(doc, heading_text, level=3, bookmark_name=bm)
            i += 1; continue
        elif h2_match:
            heading_text = f"{h2_match.group(1)}. {h2_match.group(2)}"
            bm = HEADING_TO_BOOKMARK.get(heading_text)
            add_heading_with_bookmark(doc, heading_text, level=2, bookmark_name=bm)
            i += 1; continue
        elif h1_match:
            heading_text = f"{h1_match.group(1)}. {h1_match.group(2)}"
            bm = HEADING_TO_BOOKMARK.get(heading_text)
            add_heading_with_bookmark(doc, heading_text, level=1, bookmark_name=bm)
            i += 1; continue
        elif line.strip() in end_matter_headings:
            bm = HEADING_TO_BOOKMARK.get(line.strip())
            add_heading_with_bookmark(doc, line.strip(), level=1, bookmark_name=bm)
            i += 1; continue

        # Equations
        eq_match = re.match(r'^(.+?)\s+\((\d+)\)\s*$', line)
        if eq_match and not line.startswith("|") and not line.startswith("\u2022"):
            add_equation(doc, f"{eq_match.group(1)}    ({eq_match.group(2)})")
            i += 1; continue
        if line.startswith("Tier ") and re.search(r'\(\d+\)\s*$', line):
            add_equation(doc, line.strip()); i += 1; continue
        if line.startswith("ODG = "):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.2)
            run = p.add_run(line)
            run.font.name = "Times New Roman"; run.font.size = Pt(10)
            i += 1; continue

        # Bullet points
        if line.startswith("\u2022 "):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.2)
            p.paragraph_format.first_line_indent = Inches(-0.15)
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            bullet_text = line[2:]
            bold_match = re.match(r'^(.+?:)\s*(.+)$', bullet_text)
            if bold_match:
                add_run_with_font(p, "\u2022 ", size=10)
                add_run_with_font(p, bold_match.group(1) + " ", bold=True, size=10)
                add_text_with_citation_links(p, bold_match.group(2), font_size=10)
            else:
                add_run_with_font(p, "\u2022 ", size=10)
                add_text_with_citation_links(p, bullet_text, font_size=10)
            i += 1; continue

        # Numbered limitations
        lim_match = re.match(r'^\((\d+)\)\s+(.+)$', line)
        if lim_match:
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.15)
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            add_run_with_font(p, f"({lim_match.group(1)}) ", size=10)
            add_text_with_citation_links(p, lim_match.group(2), font_size=10)
            i += 1; continue

        # Bold inline headers
        if line.startswith("**") and "**" in line[2:]:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            add_text_with_citation_links(p, line, font_size=10)
            i += 1; continue

        # Reference lines with bookmark + DOI
        ref_match = re.match(r'^\[(\d+)\]\s+(.+)$', line)
        if ref_match:
            ref_num = int(ref_match.group(1))
            ref_text = ref_match.group(2)
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.2)
            p.paragraph_format.first_line_indent = Inches(-0.2)
            p.paragraph_format.space_after = Pt(2)
            add_bookmark(p, f"ref_{ref_num}", f"[{ref_num}] ", font_size=9)
            run = p.add_run(ref_text)
            run.font.name = "Times New Roman"; run.font.size = Pt(9)
            url = REF_URLS.get(ref_num)
            if url:
                p.add_run(" ").font.size = Pt(9)
                add_hyperlink(p, url, url, font_size=8)
            i += 1; continue

        # Default paragraph with citation links
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        add_text_with_citation_links(p, line, font_size=10)
        i += 1

    # Save
    doc.save(DOCX_PATH)
    print(f"DOCX saved to: {DOCX_PATH}")
    print(f"File size: {os.path.getsize(DOCX_PATH):,} bytes")


if __name__ == "__main__":
    build_docx()
