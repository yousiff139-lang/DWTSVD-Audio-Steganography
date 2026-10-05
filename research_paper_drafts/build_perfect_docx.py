"""
Build high-fidelity DOCX manuscript for AKSDC Cybersecurity Journal submission.
Matches the official journal layout, typography, margins, figures, and table formatting
from Ismail_Shahadi_Audio_Steganography_FINAL.docx and sample.pdf.
"""
import os
import re
import random
from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml, OxmlElement

BASE_DIR = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts"
MD_PATH = os.path.join(BASE_DIR, "v42_revised.md")
OUT_PATHS = [
    os.path.join(BASE_DIR, "CyberSec_DWT_SVD_Research_Paper_v42_Revised.docx"),
    os.path.join(BASE_DIR, "Ismail_Shahadi_Audio_Steganography_v42_Revised.docx"),
    os.path.join(BASE_DIR, "CyberSec_DWT_SVD_Research_Paper.docx"),
]

FIGURES = {
    "Fig. 1": os.path.join(BASE_DIR, "fig1_transmitter.png"),
    "Fig. 2": os.path.join(BASE_DIR, "fig2_receiver.png"),
    "Fig. 3": os.path.join(BASE_DIR, "fig3_routing_flowchart.png"),
    "Fig. 4": os.path.join(BASE_DIR, "fig6_snr_comparison.png"),
    "Fig. 5": os.path.join(BASE_DIR, "fig4_snr_distribution.png"),
    "Fig. 6": os.path.join(BASE_DIR, "fig7_spectrogram_comparison.png"),
    "Fig. 7": os.path.join(BASE_DIR, "fig5_cnn_ablation.png"),
}

FIGURE_CAPTIONS = {
    "Fig. 1": (
        "FIGURE 1: System architecture of the proposed dual-mode audio steganography framework (transmitter). "
        "The Payload Type Router directs text through the DWT-SVD pipeline and media through the adaptive LSB pipeline. "
        "The 256-bit ChaCha20 cipher provides index scattering to both branches. "
        "The right-channel XOR masking step decorrelates the stereo fields."
    ),
    "Fig. 2": (
        "FIGURE 2: Receiver-side block diagram for payload extraction and reconstruction. "
        "The receiver reads the plaintext 96-bit nonce N from the audio file metadata, derives key K via PBKDF2, "
        "initializes ChaCha20(K, N), and decrypts the first 8 samples to recover the 4-byte magic word. "
        "If the decrypted header equals 0xAB5A3C7D, the LSB extraction pipeline is activated; otherwise, DWT-SVD extraction is used."
    ),
    "Fig. 3": (
        "FIGURE 3: Flowchart of the payload routing decision logic. "
        "The operator selects between the DWT-SVD pipeline (text, up to 1.25 KiB) and the adaptive LSB pipeline "
        "(multimedia, up to 594.3 KiB) based on payload requirements."
    ),
    "Fig. 4": (
        "FIGURE 4: SNR comparison of the proposed DWT-SVD method against published DWT-SVD steganography systems. "
        "The proposed system achieves competitive SNR while maintaining dual-mode capability and psychoacoustic masking adaptation."
    ),
    "Fig. 5": (
        "FIGURE 5: SNR distribution across the 70-track EBU SQAM corpus for both embedding modes. "
        "The DWT-SVD mode exhibits tight clustering above 65 dB, while the adaptive LSB mode spans a wider range with a mean of 94.9 dB."
    ),
    "Fig. 6": (
        "FIGURE 6: Spectrogram comparison of original audio (a), stego audio after DWT-SVD embedding (b), "
        "and the embedding noise amplified 1000x for visibility (c). The spectrograms of original and stego signals "
        "are visually indistinguishable. The noise panel shows embedding artifacts concentrated below 4 kHz, "
        "consistent with level-2 DWT approximation coefficient modification."
    ),
    "Fig. 7": (
        "FIGURE 7: CNN detection accuracy with and without ChaCha20 scattering (ablation study). "
        "Without scattering, the CNN achieves 92.0% detection at 50% capacity. "
        "With ChaCha20 enabled, accuracy drops to 51.4% at 100% capacity, indistinguishable from random guessing."
    ),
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

def set_style_font(style, name="Times New Roman", size=10, bold=False, italic=False, color=None):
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

def add_run_with_font(paragraph, text, bold=False, italic=False, size=10, font_name="Times New Roman", color=None):
    run = paragraph.add_run(text)
    run.font.name = font_name
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if color:
        run.font.color.rgb = color
    return run

def add_hyperlink(paragraph, url, text, font_name="Times New Roman", font_size=9,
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
                           font_size=10, color=RGBColor(0x00, 0x56, 0xB3)):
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

def add_text_with_citation_links(paragraph, text, font_size=10, bold=False, italic=False):
    # Convert Figure X -> FIGURE X and Table X -> TABLE X for consistency with journal style
    # text = re.sub(r'\bFigure\s+(\d+)\b', r'FIGURE \1', text)
    # text = re.sub(r'\bTable\s+([A-Za-z0-9]+)\b', r'TABLE \1', text)
    
    pattern = r'(\[[\d,\s\-]+\])'
    parts = re.split(pattern, text)
    for part in parts:
        cite_match = re.match(r'^\[([\d,\s\-]+)\]$', part)
        if cite_match:
            raw_nums = cite_match.group(1)
            run = paragraph.add_run('[')
            run.font.name = "Times New Roman"; run.font.size = Pt(font_size)
            run.bold = bold; run.italic = italic
            
            # Parse commas and hyphens
            tokens = [t.strip() for t in raw_nums.split(',')]
            for ti, tok in enumerate(tokens):
                if '-' in tok:
                    sub = tok.split('-')
                    if len(sub) == 2 and sub[0].isdigit() and sub[1].isdigit():
                        add_internal_hyperlink(paragraph, f"ref_{sub[0]}", sub[0], font_size=font_size)
                        r = paragraph.add_run('-')
                        r.font.name = "Times New Roman"; r.font.size = Pt(font_size)
                        add_internal_hyperlink(paragraph, f"ref_{sub[1]}", sub[1], font_size=font_size)
                    else:
                        r = paragraph.add_run(tok)
                        r.font.name = "Times New Roman"; r.font.size = Pt(font_size)
                elif tok.isdigit():
                    add_internal_hyperlink(paragraph, f"ref_{tok}", tok, font_size=font_size)
                else:
                    r = paragraph.add_run(tok)
                    r.font.name = "Times New Roman"; r.font.size = Pt(font_size)
                if ti < len(tokens) - 1:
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

def add_equation(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run(text)
    run.font.name = "Times New Roman"; run.font.size = Pt(10); run.italic = True
    return p

def add_figure(doc, fig_key):
    fig_path = FIGURES.get(fig_key)
    caption = FIGURE_CAPTIONS.get(fig_key, "")
    if fig_path and os.path.exists(fig_path):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run()
        width = Inches(6.0) if fig_key in ("Fig. 1", "Fig. 2", "Fig. 3", "Fig. 7") else Inches(5.5)
        r.add_picture(fig_path, width=width)
    
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_after = Pt(12)
    # Match "FIGURE N: Description"
    m = re.match(r'^(FIGURE\s+\d+):\s*(.*)$', caption)
    if m:
        r1 = cap.add_run(m.group(1) + ': ')
        r1.font.name = "Times New Roman"; r1.font.size = Pt(9); r1.bold = True
        r2 = cap.add_run(m.group(2))
        r2.font.name = "Times New Roman"; r2.font.size = Pt(9); r2.italic = True
    else:
        run = cap.add_run(caption)
        run.font.name = "Times New Roman"; run.font.size = Pt(9); run.italic = True

def add_table_from_data(doc, headers, rows, caption_title):
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_before = Pt(12)
    cap.paragraph_format.space_after = Pt(4)
    
    # Standardize Table X -> TABLE X:
    m = re.match(r'^(Table\s+[A-Za-z0-9]+)\.?\s*(.*)$', caption_title, re.IGNORECASE)
    if m:
        r1 = cap.add_run(m.group(1).upper() + ': ')
        r1.font.name = "Times New Roman"; r1.font.size = Pt(9); r1.bold = True
        r2 = cap.add_run(m.group(2))
        r2.font.name = "Times New Roman"; r2.font.size = Pt(9)
    else:
        r1 = cap.add_run(caption_title)
        r1.font.name = "Times New Roman"; r1.font.size = Pt(9); r1.bold = True
        
    num_cols = len(headers)
    table = doc.add_table(rows=1 + len(rows), cols=num_cols)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = 'Table Grid'
    
    # Custom XML borders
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
    
    # Header row
    hdr_cells = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr_cells[i].text = ""
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after = Pt(3)
        run = p.add_run(h)
        run.font.name = "Times New Roman"; run.font.size = Pt(9); run.bold = True
        shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="D9E2F3" w:val="clear"/>')
        hdr_cells[i]._tc.get_or_add_tcPr().append(shading)
        
    # Data rows
    for ri, row_data in enumerate(rows):
        row_cells = table.rows[ri + 1].cells
        for ci, val in enumerate(row_data):
            row_cells[ci].text = ""
            p = row_cells[ci].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            if '[' in str(val) and re.search(r'\[\d+\]', str(val)):
                add_text_with_citation_links(p, str(val), font_size=9)
            else:
                run = p.add_run(str(val))
                run.font.name = "Times New Roman"; run.font.size = Pt(9)
                
    doc.add_paragraph()

def build_manuscript():
    doc = Document()
    
    # ── Page setup (A4, matching AKSDC template: 3.7 top, 6.6 bottom, 4.6 left, 4.2 right) ──
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(3.7)
    section.bottom_margin = Cm(6.6)
    section.left_margin = Cm(4.6)
    section.right_margin = Cm(4.2)
    section.different_first_page_header_footer = True
    
    # ── Header / Footer configuration ──
    # First page header
    first_header = section.first_page_header
    hp1 = first_header.paragraphs[0] if first_header.paragraphs else first_header.add_paragraph()
    hp1.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = hp1.add_run('Advances in Knowledge-Based Systems, Data Science, and Cybersecurity; Research')
    r.font.name = 'Times New Roman'; r.font.size = Pt(9); r.font.italic = True
    
    # First page footer (Citation)
    first_footer = section.first_page_footer
    fp1 = first_footer.paragraphs[0] if first_footer.paragraphs else first_footer.add_paragraph()
    fp1.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r = fp1.add_run(
        'Citation: Karrar H. Ismail and Haider I. Shahadi. '
        'A Dual-Mode Audio Steganography Framework Combining DWT-SVD and Adaptive Stereo LSB for '
        'Secure High-Capacity Multimedia Transmission. '
        'Advances in Knowledge-Based Systems, Data Science, and Cybersecurity. 2026.'
    )
    r.font.name = 'Times New Roman'; r.font.size = Pt(8)
    
    # Running header (pages 2+)
    header = section.header
    hp = header.paragraphs[0] if header.paragraphs else header.add_paragraph()
    hp.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r_head = hp.add_run('https://cybersecurityjournal.info/ | 2026\tKARRAR H. ISMAIL AND HAIDER I. SHAHADI')
    r_head.font.name = 'Times New Roman'; r_head.font.size = Pt(9); r_head.font.italic = True
    
    # Footer (pages 2+) - Page number
    footer = section.footer
    fp = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = fp.add_run()
    run._r.append(parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="begin"/>'))
    run2 = fp.add_run()
    run2._r.append(parse_xml(f'<w:instrText {nsdecls("w")} xml:space="preserve"> PAGE </w:instrText>'))
    run3 = fp.add_run()
    run3._r.append(parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="end"/>'))
    for r in [run, run2, run3]:
        r.font.name = "Times New Roman"; r.font.size = Pt(10)
        
    # ── Style setup ──
    normal = doc.styles['Normal']
    set_style_font(normal, size=10)
    pf = normal.paragraph_format
    pf.space_before = Pt(0); pf.space_after = Pt(6); pf.line_spacing = 1.15
    
    for level, (sz, b, it) in {1: (12, True, False), 2: (11, True, False),
                                 3: (10, True, False), 4: (10, True, True)}.items():
        h = doc.styles[f'Heading {level}']
        set_style_font(h, size=sz, bold=b, italic=it)
        h.paragraph_format.space_before = Pt(12 if level == 1 else 8 if level == 2 else 6)
        h.paragraph_format.space_after = Pt(4 if level <= 2 else 3)
        h.paragraph_format.keep_with_next = True
        pPr = h.element.get_or_add_pPr()
        numPr = pPr.find(qn('w:numPr'))
        if numPr is not None:
            pPr.remove(numPr)
            
    # ── Read Markdown ──
    with open(MD_PATH, "r", encoding="utf-8") as f:
        lines = [l.rstrip('\n') for l in f.readlines()]
        
    # ══════════════════════════════════════════════════════════════════
    # FRONT MATTER
    # ══════════════════════════════════════════════════════════════════
    # Title
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(24)
    p.paragraph_format.space_after = Pt(24)
    r = p.add_run('A DUAL-MODE AUDIO STEGANOGRAPHY FRAMEWORK COMBINING DWT-SVD AND ADAPTIVE STEREO LSB FOR SECURE HIGH-CAPACITY MULTIMEDIA TRANSMISSION')
    r.font.name = 'Times New Roman'; r.font.size = Pt(14); r.font.bold = True
    
    # Author 1
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r1 = p.add_run('Karrar H. Ismail\t\t\t\t')
    r1.font.name = 'Times New Roman'; r1.font.size = Pt(11); r1.font.bold = True
    r2 = p.add_run('en5023307@uomustansiriyah.edu.iq')
    r2.font.name = 'Times New Roman'; r2.font.size = Pt(9); r2.font.color.rgb = RGBColor(0x00, 0x56, 0xB3)
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run('Computer Engineering Department, College of Engineering, Mustansiriyah University, 10052, Baghdad, Iraq.')
    r.font.name = 'Times New Roman'; r.font.size = Pt(10); r.font.italic = True
    
    # Author 2
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(6)
    r1 = p.add_run('Haider I. Shahadi\t\t\t\t')
    r1.font.name = 'Times New Roman'; r1.font.size = Pt(11); r1.font.bold = True
    r2 = p.add_run('haider_almayaly@uokerbala.edu.iq')
    r2.font.name = 'Times New Roman'; r2.font.size = Pt(9); r2.font.color.rgb = RGBColor(0x00, 0x56, 0xB3)
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_after = Pt(8)
    r = p.add_run('Department of Electrical and Electronic Engineering, College of Engineering, University of Kerbala, 56001, Karbala, Iraq.')
    r.font.name = 'Times New Roman'; r.font.size = Pt(10); r.font.italic = True
    
    # Corresponding author
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(4)
    r1 = p.add_run('Corresponding Author: ')
    r1.font.name = 'Times New Roman'; r1.font.size = Pt(10); r1.font.bold = True
    r2 = p.add_run('Karrar H. Ismail.')
    r2.font.name = 'Times New Roman'; r2.font.size = Pt(10)
    
    # Copyright
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(16)
    r = p.add_run(
        'Copyright © 2026 Karrar H. Ismail and Haider I. Shahadi. This is an open access article distributed under the '
        'Creative Commons Attribution License, which permits unrestricted use, distribution, and reproduction in any medium, '
        'provided the original work is properly cited.'
    )
    r.font.name = 'Times New Roman'; r.font.size = Pt(10)
    
    # Abstract Header
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run('Abstract')
    r.font.name = 'Times New Roman'; r.font.size = Pt(12); r.font.bold = True
    
    # Abstract Text
    abstract_text = lines[23] if len(lines) > 23 and "trade-off" in lines[23] else lines[24]
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.left_indent = Cm(1.0)
    p.paragraph_format.right_indent = Cm(1.0)
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run(abstract_text)
    r.font.name = 'Times New Roman'; r.font.size = Pt(10)
    
    # Keywords
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.left_indent = Cm(1.0)
    p.paragraph_format.right_indent = Cm(1.0)
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(24)
    r1 = p.add_run('Keywords: ')
    r1.font.name = 'Times New Roman'; r1.font.size = Pt(10); r1.font.bold = True
    r2 = p.add_run('ADAPTIVE LSB, AUDIO STEGANOGRAPHY, CHACHA20, DWT-SVD, QUANTIZATION INDEX MODULATION.')
    r2.font.name = 'Times New Roman'; r2.font.size = Pt(10)
    
    # ══════════════════════════════════════════════════════════════════
    # BODY TEXT PROCESSING
    # ══════════════════════════════════════════════════════════════════
    i = 25
    in_code_block = False
    code_lines_buf = []
    
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
            
        # Code block
        if line.startswith("```"):
            if not in_code_block:
                in_code_block = True; code_lines_buf = []; i += 1; continue
            else:
                in_code_block = False
                p = doc.add_paragraph()
                p.paragraph_format.space_before = Pt(4); p.paragraph_format.space_after = Pt(4)
                p.paragraph_format.left_indent = Inches(0.15)
                run = p.add_run("\n".join(code_lines_buf))
                run.font.name = "Consolas"; run.font.size = Pt(8)
                i += 1; continue
        if in_code_block:
            code_lines_buf.append(lines[i]); i += 1; continue
            
        # Figure placeholders
        if line.startswith("[Fig. "):
            fig_match = re.match(r'\[(Fig\. \d+)', line)
            if fig_match:
                add_figure(doc, fig_match.group(1))
            i += 1; continue
            
        # Table detection
        if line.startswith("Table ") and i + 1 < len(lines):
            caption_line = line
            i += 1
            while i < len(lines) and lines[i].strip() == "":
                i += 1
            if i < len(lines) and lines[i].startswith("|"):
                headers = [c.strip() for c in lines[i].split("|")[1:-1]]
                i += 1
                if i < len(lines) and lines[i].startswith("|"):
                    i += 1 # separator
                rows = []
                while i < len(lines) and lines[i].startswith("|"):
                    rows.append([c.strip() for c in lines[i].split("|")[1:-1]])
                    i += 1
                add_table_from_data(doc, headers, rows, caption_line)
                
                # Footnotes below table if any
                while i < len(lines) and (lines[i].startswith("\\*") or lines[i].startswith("*") or lines[i].startswith("Confidence intervals")):
                    foot_p = doc.add_paragraph()
                    foot_p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                    foot_p.paragraph_format.space_before = Pt(0)
                    foot_p.paragraph_format.space_after = Pt(4)
                    run = foot_p.add_run(lines[i].replace("\\*", "*"))
                    run.font.name = "Times New Roman"; run.font.size = Pt(8); run.italic = True
                    i += 1
            continue
            
        # Section Headings
        h3_match = re.match(r'^(\d+\.\d+\.\d+)\.\s+(.+)$', line)
        h2_match = re.match(r'^(\d+\.\d+)\.\s+(.+)$', line)
        h1_match = re.match(r'^(\d+)\.\s+(.+)$', line)
        end_matter_headings = ["Funding", "Author contributions", "Declaration of competing interest", "Data availability", "References"]
        
        if h3_match:
            heading_text = f"{h3_match.group(1)}. {h3_match.group(2)}"
            h = doc.add_heading(heading_text, level=3)
            i += 1; continue
        elif h2_match:
            heading_text = f"{h2_match.group(1)}. {h2_match.group(2)}"
            h = doc.add_heading(heading_text, level=2)
            i += 1; continue
        elif h1_match:
            # Main section headings ALL CAPS (e.g. 1. INTRODUCTION)
            heading_text = f"{h1_match.group(1)}. {h1_match.group(2).upper()}"
            h = doc.add_heading(heading_text, level=1)
            i += 1; continue
        elif line in end_matter_headings:
            if line == "References":
                h = doc.add_heading("REFERENCES", level=1)
                i += 1
                # Process all reference entries
                while i < len(lines):
                    ref_line = lines[i].strip()
                    if not ref_line:
                        i += 1; continue
                    ref_m = re.match(r'^\[(\d+)\]\s+(.+)$', ref_line)
                    if ref_m:
                        ref_num = int(ref_m.group(1))
                        ref_text = ref_m.group(2)
                        p = doc.add_paragraph()
                        p.paragraph_format.left_indent = Inches(0.4)
                        p.paragraph_format.first_line_indent = Inches(-0.4)
                        p.paragraph_format.space_after = Pt(4)
                        p.paragraph_format.line_spacing = 1.05
                        add_bookmark(p, f"ref_{ref_num}", f"[{ref_num}] ", font_size=9)
                        run = p.add_run(ref_text)
                        run.font.name = "Times New Roman"; run.font.size = Pt(9)
                        url = REF_URLS.get(ref_num)
                        if url:
                            p.add_run(" ").font.size = Pt(9)
                            add_hyperlink(p, url, url, font_size=8)
                    i += 1
                break
            else:
                h = doc.add_heading(line if line != "Declaration of competing interest" else "Conflict of Interest", level=1)
                i += 1; continue
                
        # Equations
        eq_match = re.match(r'^(.+?)\s+\((\d+)\)\s*$', line)
        if eq_match and not line.startswith("|") and not line.startswith("\u2022") and not line.startswith("1."):
            add_equation(doc, f"{eq_match.group(1)}    ({eq_match.group(2)})")
            i += 1; continue
        if line.startswith("Tier ") and re.search(r'\(\d+\)\s*$', line):
            add_equation(doc, line)
            i += 1; continue
            
        # Numbered list items (e.g., 1. **...**, (1) ..., 1. ...)
        num_list_match = re.match(r'^(\d+)\.\s+(.+)$', line)
        paren_lim_match = re.match(r'^\((\d+)\)\s+(.+)$', line)
        if num_list_match and len(line) > 50:
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.5)
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            add_run_with_font(p, f"{num_list_match.group(1)}. ", bold=True, size=10)
            add_text_with_citation_links(p, num_list_match.group(2), font_size=10)
            i += 1; continue
        elif paren_lim_match:
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.5)
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            add_run_with_font(p, f"({paren_lim_match.group(1)}) ", bold=True, size=10)
            add_text_with_citation_links(p, paren_lim_match.group(2), font_size=10)
            i += 1; continue
            
        # Bullet points
        if line.startswith("\u2022 ") or line.startswith("* "):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.5)
            p.paragraph_format.first_line_indent = Cm(-0.3)
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            bullet_text = line[2:]
            add_run_with_font(p, "\u2022 ", size=10)
            add_text_with_citation_links(p, bullet_text, font_size=10)
            i += 1; continue
            
        # Regular paragraph
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        add_text_with_citation_links(p, line, font_size=10)
        i += 1
        
    # Save to target output files
    for path in OUT_PATHS:
        try:
            doc.save(path)
            print(f"Saved: {path} ({os.path.getsize(path):,} bytes)")
        except PermissionError:
            print(f"Warning: {path} is currently locked by another program (e.g. Word). Skipped.")
        except Exception as e:
            print(f"Error saving {path}: {e}")

if __name__ == '__main__':
    build_manuscript()
