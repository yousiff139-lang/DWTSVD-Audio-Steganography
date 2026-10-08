"""
Generate Scopus-formatted DOCX from v41_formatted.md
Version 2: With clickable hyperlinks (DOI links, internal citation cross-refs, mailto email)
"""

import os
import re
from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml, OxmlElement

BASE_DIR = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts"
MD_PATH = os.path.join(BASE_DIR, "v41_formatted.md")
DOCX_PATH = os.path.join(BASE_DIR, "Scopus_DWT_SVD_Research_Paper_v41_linked.docx")

# Figure files mapping
FIGURES = {
    "Fig. 1": os.path.join(BASE_DIR, "fig1_transmitter.png"),
    "Fig. 2": os.path.join(BASE_DIR, "fig2_receiver.png"),
    "Fig. 3": os.path.join(BASE_DIR, "fig3_routing_flowchart.png"),
    "Fig. 4": os.path.join(BASE_DIR, "fig4_snr_distribution.png"),
    "Fig. 5": os.path.join(BASE_DIR, "fig5_cnn_ablation.png"),
}

FIGURE_CAPTIONS = {
    "Fig. 1": "Fig. 1. System architecture of the proposed dual-mode audio steganography framework (transmitter). The Payload Type Router directs text through the DWT-SVD pipeline and media through the adaptive LSB pipeline. The 256-bit ChaCha20 cipher provides index scattering to both branches. The right-channel XOR masking step decorrelates the stereo fields.",
    "Fig. 2": "Fig. 2. Receiver-side block diagram for payload extraction and reconstruction. The receiver reads the plaintext 96-bit nonce N from the audio file metadata, derives key K via PBKDF2, initializes ChaCha20(K, N), and decrypts the first 8 samples to recover the 4-byte magic word. If the decrypted header equals 0xAB5A3C7D, the LSB extraction pipeline is activated; otherwise, DWT-SVD extraction is used.",
    "Fig. 3": "Fig. 3. Flowchart of the payload routing decision logic. The router inspects the payload size and type to select between the DWT-SVD pipeline (text, up to 1.25 KiB) and the adaptive LSB pipeline (multimedia, up to 594.3 KiB).",
    "Fig. 4": "Fig. 4. SNR distribution across the 70-track EBU SQAM corpus for both embedding modes. The DWT-SVD mode exhibits tight clustering above 65 dB, while the adaptive LSB mode spans a wider range with a mean of 94.9 dB.",
    "Fig. 5": "Fig. 5. CNN detection accuracy with and without ChaCha20 scattering (ablation study). Without scattering, the CNN achieves 92.0% detection at 50% capacity. With ChaCha20 enabled, accuracy drops to 51.4% at 100% capacity, indistinguishable from random guessing.",
}

# DOI / URL mapping for each reference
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


# ── HYPERLINK UTILITIES ──────────────────────────────────────────────────────

def add_hyperlink(paragraph, url, text, font_name="Times New Roman", font_size=10,
                  color=RGBColor(0x00, 0x56, 0xB3), bold=False, underline=True):
    """Add a clickable external hyperlink to a paragraph."""
    part = paragraph.part
    r_id = part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)

    hyperlink = OxmlElement('w:hyperlink')
    hyperlink.set(qn('r:id'), r_id)

    new_run = OxmlElement('w:r')
    rPr = OxmlElement('w:rPr')

    # Font name
    rFonts = OxmlElement('w:rFonts')
    rFonts.set(qn('w:ascii'), font_name)
    rFonts.set(qn('w:hAnsi'), font_name)
    rFonts.set(qn('w:eastAsia'), font_name)
    rPr.append(rFonts)

    # Font size
    sz = OxmlElement('w:sz')
    sz.set(qn('w:val'), str(font_size * 2))  # half-points
    rPr.append(sz)
    szCs = OxmlElement('w:szCs')
    szCs.set(qn('w:val'), str(font_size * 2))
    rPr.append(szCs)

    # Color
    c = OxmlElement('w:color')
    c.set(qn('w:val'), f'{color[0]:02X}{color[1]:02X}{color[2]:02X}')
    rPr.append(c)

    # Underline
    if underline:
        u = OxmlElement('w:u')
        u.set(qn('w:val'), 'single')
        rPr.append(u)

    # Bold
    if bold:
        b = OxmlElement('w:b')
        rPr.append(b)

    new_run.append(rPr)

    # Text element
    t = OxmlElement('w:t')
    t.set(qn('xml:space'), 'preserve')
    t.text = text
    new_run.append(t)

    hyperlink.append(new_run)
    paragraph._p.append(hyperlink)
    return hyperlink


def add_bookmark(paragraph, bookmark_name, text, font_name="Times New Roman", font_size=10):
    """Add a bookmark anchor at the current position in a paragraph."""
    import random
    bm_id = str(random.randint(1000, 99999))

    bm_start = OxmlElement('w:bookmarkStart')
    bm_start.set(qn('w:id'), bm_id)
    bm_start.set(qn('w:name'), bookmark_name)
    paragraph._p.append(bm_start)

    run = paragraph.add_run(text)
    run.font.name = font_name
    run.font.size = Pt(font_size)

    bm_end = OxmlElement('w:bookmarkEnd')
    bm_end.set(qn('w:id'), bm_id)
    paragraph._p.append(bm_end)

    return run


def add_internal_hyperlink(paragraph, bookmark_name, text, font_name="Times New Roman",
                           font_size=12, color=RGBColor(0x00, 0x56, 0xB3)):
    """Add a clickable internal link that jumps to a bookmark within the document."""
    hyperlink = OxmlElement('w:hyperlink')
    hyperlink.set(qn('w:anchor'), bookmark_name)

    new_run = OxmlElement('w:r')
    rPr = OxmlElement('w:rPr')

    rFonts = OxmlElement('w:rFonts')
    rFonts.set(qn('w:ascii'), font_name)
    rFonts.set(qn('w:hAnsi'), font_name)
    rFonts.set(qn('w:eastAsia'), font_name)
    rPr.append(rFonts)

    sz = OxmlElement('w:sz')
    sz.set(qn('w:val'), str(font_size * 2))
    rPr.append(sz)
    szCs = OxmlElement('w:szCs')
    szCs.set(qn('w:val'), str(font_size * 2))
    rPr.append(szCs)

    c = OxmlElement('w:color')
    c.set(qn('w:val'), f'{color[0]:02X}{color[1]:02X}{color[2]:02X}')
    rPr.append(c)

    u = OxmlElement('w:u')
    u.set(qn('w:val'), 'single')
    rPr.append(u)

    new_run.append(rPr)

    t = OxmlElement('w:t')
    t.set(qn('xml:space'), 'preserve')
    t.text = text
    new_run.append(t)

    hyperlink.append(new_run)
    paragraph._p.append(hyperlink)
    return hyperlink


def add_text_with_citation_links(paragraph, text, font_size=12, bold=False, italic=False):
    """Add text to a paragraph, converting [N] citations to clickable internal links.
    Also handles **bold** inline markers."""
    # Split text by citation patterns like [1], [2,3], [1,2], [4,5]
    # We handle individual [N] within comma-separated groups
    pattern = r'(\[[\d,\s]+\])'
    parts = re.split(pattern, text)

    for part in parts:
        # Check if this part is a citation group like [1], [2,3], [14]
        cite_match = re.match(r'^\[([\d,\s]+)\]$', part)
        if cite_match:
            nums_str = cite_match.group(1)
            nums = [n.strip() for n in nums_str.split(',')]

            # Add opening bracket as plain text
            run = paragraph.add_run('[')
            run.font.name = "Times New Roman"
            run.font.size = Pt(font_size)
            run.bold = bold
            run.italic = italic

            for idx, num in enumerate(nums):
                if num.isdigit():
                    bookmark_name = f"ref_{num}"
                    add_internal_hyperlink(paragraph, bookmark_name, num, font_size=font_size)
                else:
                    run = paragraph.add_run(num)
                    run.font.name = "Times New Roman"
                    run.font.size = Pt(font_size)

                if idx < len(nums) - 1:
                    run = paragraph.add_run(',')
                    run.font.name = "Times New Roman"
                    run.font.size = Pt(font_size)

            # Add closing bracket
            run = paragraph.add_run(']')
            run.font.name = "Times New Roman"
            run.font.size = Pt(font_size)
            run.bold = bold
            run.italic = italic
        else:
            # Handle **bold** markers within the text
            if '**' in part:
                bold_parts = re.split(r'\*\*', part)
                is_b = False
                for bp in bold_parts:
                    if bp:
                        run = paragraph.add_run(bp)
                        run.font.name = "Times New Roman"
                        run.font.size = Pt(font_size)
                        run.bold = is_b or bold
                        run.italic = italic
                    is_b = not is_b
            else:
                if part:
                    run = paragraph.add_run(part)
                    run.font.name = "Times New Roman"
                    run.font.size = Pt(font_size)
                    run.bold = bold
                    run.italic = italic


# ── BASIC HELPERS ────────────────────────────────────────────────────────────

def set_style_font(style, name="Times New Roman", size=12, bold=False, italic=False, color=None):
    font = style.font
    font.name = name
    font.size = Pt(size)
    font.bold = bold
    font.italic = italic
    if color:
        font.color.rgb = RGBColor(*color)
    rpr = style.element.get_or_add_rPr()
    rFonts = rpr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = parse_xml(f'<w:rFonts {nsdecls("w")} w:eastAsia="{name}"/>')
        rpr.insert(0, rFonts)
    else:
        rFonts.set(qn('w:eastAsia'), name)


def setup_document():
    doc = Document()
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
    fldChar1 = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="begin"/>')
    run._r.append(fldChar1)
    run2 = fp.add_run()
    instrText = parse_xml(f'<w:instrText {nsdecls("w")} xml:space="preserve"> PAGE </w:instrText>')
    run2._r.append(instrText)
    run3 = fp.add_run()
    fldChar2 = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="end"/>')
    run3._r.append(fldChar2)
    for r in [run, run2, run3]:
        r.font.name = "Times New Roman"
        r.font.size = Pt(10)

    # Styles
    normal = doc.styles['Normal']
    set_style_font(normal, size=12)
    pf = normal.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(6)
    pf.line_spacing = 1.15

    for level, (sz, b, it) in {1: (14, True, False), 2: (13, True, False),
                                 3: (12, True, False), 4: (12, True, True)}.items():
        h = doc.styles[f'Heading {level}']
        set_style_font(h, size=sz, bold=b, italic=it)
        h.paragraph_format.space_before = Pt(18 if level == 1 else 14 if level == 2 else 12 if level == 3 else 10)
        h.paragraph_format.space_after = Pt(6 if level == 1 else 4)
        h.paragraph_format.keep_with_next = True
        pPr = h.element.get_or_add_pPr()
        numPr = pPr.find(qn('w:numPr'))
        if numPr is not None:
            pPr.remove(numPr)

    return doc


def add_run_with_font(paragraph, text, bold=False, italic=False, size=12, font_name="Times New Roman"):
    run = paragraph.add_run(text)
    run.font.name = font_name
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    return run


def add_equation(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run(text)
    run.font.name = "Times New Roman"
    run.font.size = Pt(12)
    run.italic = True
    return p


def add_figure(doc, fig_key):
    fig_path = FIGURES.get(fig_key)
    caption = FIGURE_CAPTIONS.get(fig_key, "")

    if fig_path and os.path.exists(fig_path):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(12)
        r = p.add_run()
        width = Inches(6) if fig_key in ("Fig. 1", "Fig. 2", "Fig. 3") else Inches(5.5)
        r.add_picture(fig_path, width=width)
    else:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        add_run_with_font(p, f"[{fig_key} image placeholder]", italic=True)

    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_after = Pt(12)
    run = cap.add_run(caption)
    run.font.name = "Times New Roman"
    run.font.size = Pt(10)
    run.italic = True


def add_table_from_data(doc, headers, rows, caption_title, caption_desc):
    cap = doc.add_paragraph()
    cap.paragraph_format.space_before = Pt(12)
    r1 = cap.add_run(caption_title)
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(10)
    r1.bold = True

    if caption_desc:
        cap2 = doc.add_paragraph()
        cap2.paragraph_format.space_after = Pt(4)
        r2 = cap2.add_run(caption_desc)
        r2.font.name = "Times New Roman"
        r2.font.size = Pt(10)
        r2.italic = True

    num_cols = len(headers)
    table = doc.add_table(rows=1 + len(rows), cols=num_cols)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    tbl = table._tbl
    tblPr = tbl.tblPr if tbl.tblPr is not None else parse_xml(f'<w:tblPr {nsdecls("w")}/>')
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '  <w:top w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '  <w:left w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '  <w:bottom w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '  <w:right w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '  <w:insideH w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '  <w:insideV w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '</w:tblBorders>'
    )
    tblPr.append(borders)

    hdr_cells = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr_cells[i].text = ""
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(h)
        run.font.name = "Times New Roman"
        run.font.size = Pt(10)
        run.bold = True
        shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="D9E2F3" w:val="clear"/>')
        hdr_cells[i]._tc.get_or_add_tcPr().append(shading)

    for ri, row_data in enumerate(rows):
        row_cells = table.rows[ri + 1].cells
        for ci, val in enumerate(row_data):
            row_cells[ci].text = ""
            p = row_cells[ci].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            # Handle citations in table cells too
            if '[' in str(val) and re.search(r'\[\d+\]', str(val)):
                add_text_with_citation_links(p, str(val), font_size=10)
            else:
                run = p.add_run(str(val))
                run.font.name = "Times New Roman"
                run.font.size = Pt(10)

    doc.add_paragraph()


# ── MAIN BUILD ───────────────────────────────────────────────────────────────

def build_docx():
    doc = setup_document()

    with open(MD_PATH, "r", encoding="utf-8") as f:
        lines = f.readlines()
    lines = [l.rstrip('\n') for l in lines]

    # ===== TITLE =====
    title_p = doc.add_paragraph()
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title_p.paragraph_format.space_after = Pt(12)
    add_run_with_font(title_p, lines[0], bold=True, size=14)

    # ===== AUTHORS =====
    auth_p = doc.add_paragraph()
    auth_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_run_with_font(auth_p, lines[2], size=12)

    # ===== AFFILIATIONS =====
    for line_idx in [4, 5]:
        aff_p = doc.add_paragraph()
        aff_p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        add_run_with_font(aff_p, lines[line_idx], italic=True, size=10)

    # ===== CORRESPONDING AUTHOR =====
    corr_p = doc.add_paragraph()
    corr_p.paragraph_format.space_before = Pt(6)
    add_run_with_font(corr_p, "* Corresponding author.", size=10)

    # Email as mailto: hyperlink
    email_p = doc.add_paragraph()
    email_p.paragraph_format.space_after = Pt(12)
    add_run_with_font(email_p, "E-mail address: ", size=10)
    add_hyperlink(email_p, "mailto:en5023307@uomustansiriyah.edu.iq",
                  "en5023307@uomustansiriyah.edu.iq", font_size=10)
    add_run_with_font(email_p, " (K.H. Ismail).", size=10)

    # ===== ARTICLE INFO =====
    info_p = doc.add_paragraph()
    info_p.paragraph_format.space_before = Pt(12)
    run_info = info_p.add_run("A R T I C L E   I N F O")
    run_info.font.name = "Times New Roman"
    run_info.font.size = Pt(11)
    run_info.bold = True

    kw_label = doc.add_paragraph()
    kw_label.paragraph_format.space_before = Pt(6)
    add_run_with_font(kw_label, "Keywords:", bold=True, italic=True, size=10)

    keywords = [
        "Audio steganography", "Quantization index modulation", "Adaptive LSB",
        "ChaCha20", "Reed-Solomon codes", "Steganalysis", "PEAQ"
    ]
    for kw in keywords:
        kwp = doc.add_paragraph()
        kwp.paragraph_format.space_before = Pt(0)
        kwp.paragraph_format.space_after = Pt(0)
        add_run_with_font(kwp, kw, size=10)

    # ===== ABSTRACT =====
    abs_header = doc.add_paragraph()
    abs_header.paragraph_format.space_before = Pt(14)
    run_abs = abs_header.add_run("A B S T R A C T")
    run_abs.font.name = "Times New Roman"
    run_abs.font.size = Pt(11)
    run_abs.bold = True

    abstract_text = lines[23]
    abs_p = doc.add_paragraph()
    abs_p.paragraph_format.space_after = Pt(12)
    abs_p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    # Abstract also has citations, use the citation link handler
    add_text_with_citation_links(abs_p, abstract_text, font_size=10, italic=True)

    # ===== PROCESS BODY =====
    i = 25
    in_code_block = False
    code_lines = []

    while i < len(lines):
        line = lines[i]

        if line.strip() == "":
            i += 1
            continue

        # Code block handling
        if line.strip().startswith("```"):
            if not in_code_block:
                in_code_block = True
                code_lines = []
                i += 1
                continue
            else:
                in_code_block = False
                code_text = "\n".join(code_lines)
                p = doc.add_paragraph()
                p.paragraph_format.space_before = Pt(6)
                p.paragraph_format.space_after = Pt(6)
                p.paragraph_format.left_indent = Inches(0.3)
                run = p.add_run(code_text)
                run.font.name = "Consolas"
                run.font.size = Pt(9)
                i += 1
                continue

        if in_code_block:
            code_lines.append(line)
            i += 1
            continue

        # Figure placeholders
        if line.startswith("[Fig. "):
            fig_match = re.match(r'\[(Fig\. \d+)', line)
            if fig_match:
                fig_key = fig_match.group(1)
                add_figure(doc, fig_key)
            i += 1
            continue

        # Table detection
        if line.startswith("Table ") and i + 1 < len(lines):
            table_num_line = line.strip()
            desc_line = ""
            i += 1
            if i < len(lines) and not lines[i].startswith("|"):
                desc_line = lines[i].strip()
                i += 1
            while i < len(lines) and lines[i].strip() == "":
                i += 1
            if i < len(lines) and lines[i].startswith("|"):
                headers = [c.strip() for c in lines[i].split("|")[1:-1]]
                i += 1
                if i < len(lines) and lines[i].startswith("|"):
                    i += 1
                rows = []
                while i < len(lines) and lines[i].startswith("|"):
                    row = [c.strip() for c in lines[i].split("|")[1:-1]]
                    rows.append(row)
                    i += 1
                add_table_from_data(doc, headers, rows, table_num_line, desc_line)
                while i < len(lines) and lines[i].startswith("\\*"):
                    foot_p = doc.add_paragraph()
                    foot_p.paragraph_format.space_before = Pt(0)
                    run = foot_p.add_run(lines[i].replace("\\*", "*"))
                    run.font.name = "Times New Roman"
                    run.font.size = Pt(9)
                    run.italic = True
                    i += 1
            continue

        # Section headings
        h3_match = re.match(r'^(\d+\.\d+\.\d+)\. (.+)$', line)
        h2_match = re.match(r'^(\d+\.\d+)\. (.+)$', line)
        h1_match = re.match(r'^(\d+)\. (.+)$', line)
        end_matter_headings = [
            "Funding", "Author contributions",
            "Declaration of competing interest", "Data availability", "References"
        ]

        if h3_match:
            doc.add_heading(f"{h3_match.group(1)}. {h3_match.group(2)}", level=3)
            i += 1
            continue
        elif h2_match:
            doc.add_heading(f"{h2_match.group(1)}. {h2_match.group(2)}", level=2)
            i += 1
            continue
        elif h1_match:
            doc.add_heading(f"{h1_match.group(1)}. {h1_match.group(2)}", level=1)
            i += 1
            continue
        elif line.strip() in end_matter_headings:
            doc.add_heading(line.strip(), level=1)
            i += 1
            continue

        # Equations
        eq_match = re.match(r'^(.+?)\s+\((\d+)\)\s*$', line)
        if eq_match and not line.startswith("|") and not line.startswith("\u2022"):
            eq_text = f"{eq_match.group(1)}    ({eq_match.group(2)})"
            add_equation(doc, eq_text)
            i += 1
            continue

        if line.startswith("Tier ") and re.search(r'\(\d+\)\s*$', line):
            add_equation(doc, line.strip())
            i += 1
            continue

        if line.startswith("ODG = "):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.5)
            run = p.add_run(line)
            run.font.name = "Times New Roman"
            run.font.size = Pt(11)
            i += 1
            continue

        # Bullet points with citation links
        if line.startswith("\u2022 "):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.3)
            p.paragraph_format.first_line_indent = Inches(-0.2)
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

            bullet_text = line[2:]
            bold_match = re.match(r'^(.+?:)\s*(.+)$', bullet_text)
            if bold_match:
                add_run_with_font(p, "\u2022 ", size=12)
                add_run_with_font(p, bold_match.group(1) + " ", bold=True, size=12)
                add_text_with_citation_links(p, bold_match.group(2), font_size=12)
            else:
                add_run_with_font(p, "\u2022 ", size=12)
                add_text_with_citation_links(p, bullet_text, font_size=12)
            i += 1
            continue

        # Numbered limitation items
        lim_match = re.match(r'^\((\d+)\)\s+(.+)$', line)
        if lim_match:
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.3)
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            add_run_with_font(p, f"({lim_match.group(1)}) ", size=12)
            add_text_with_citation_links(p, lim_match.group(2), font_size=12)
            i += 1
            continue

        # Bold inline headers
        if line.startswith("**") and "**" in line[2:]:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            add_text_with_citation_links(p, line, font_size=12)
            i += 1
            continue

        # ===== REFERENCE LINES: [N] with bookmark + DOI link =====
        ref_match = re.match(r'^\[(\d+)\]\s+(.+)$', line)
        if ref_match:
            ref_num = int(ref_match.group(1))
            ref_text = ref_match.group(2)

            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.3)
            p.paragraph_format.first_line_indent = Inches(-0.3)
            p.paragraph_format.space_after = Pt(2)

            # Add bookmark anchor for this reference
            bookmark_name = f"ref_{ref_num}"
            add_bookmark(p, bookmark_name, f"[{ref_num}] ", font_size=10)

            # Add reference text
            run = p.add_run(ref_text)
            run.font.name = "Times New Roman"
            run.font.size = Pt(10)

            # Add DOI/URL as clickable link if available
            url = REF_URLS.get(ref_num)
            if url:
                run2 = p.add_run(" ")
                run2.font.size = Pt(10)
                add_hyperlink(p, url, url, font_size=9)

            i += 1
            continue

        # ===== DEFAULT: Normal paragraph with citation links =====
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

        # Use citation-aware text handler
        add_text_with_citation_links(p, line, font_size=12)

        i += 1

    # Save
    doc.save(DOCX_PATH)
    print(f"DOCX saved to: {DOCX_PATH}")
    print(f"File size: {os.path.getsize(DOCX_PATH):,} bytes")


if __name__ == "__main__":
    build_docx()
