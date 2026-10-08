"""
Generate Scopus-formatted DOCX from v41_formatted.md
Uses python-docx with Times New Roman, A4, proper heading styles,
embedded figures, bordered tables, centered equations, and page numbers.
"""

import os
import re
from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml

BASE_DIR = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts"
MD_PATH = os.path.join(BASE_DIR, "v41_formatted.md")
DOCX_PATH = os.path.join(BASE_DIR, "Scopus_DWT_SVD_Research_Paper_v41_final.docx")

# Figure files mapping
FIGURES = {
    "Fig. 1": os.path.join(BASE_DIR, "fig1_transmitter.png"),
    "Fig. 2": os.path.join(BASE_DIR, "fig2_receiver.png"),
    "Fig. 3": os.path.join(BASE_DIR, "fig3_routing_flowchart.png"),
    "Fig. 4": os.path.join(BASE_DIR, "fig4_snr_distribution.png"),
    "Fig. 5": os.path.join(BASE_DIR, "fig5_cnn_ablation.png"),
}

# Figure captions from markdown (order matches placeholder positions)
FIGURE_CAPTIONS = {
    "Fig. 1": "Fig. 1. System architecture of the proposed dual-mode audio steganography framework (transmitter). The Payload Type Router directs text through the DWT-SVD pipeline and media through the adaptive LSB pipeline. The 256-bit ChaCha20 cipher provides index scattering to both branches. The right-channel XOR masking step decorrelates the stereo fields.",
    "Fig. 2": "Fig. 2. Receiver-side block diagram for payload extraction and reconstruction. The receiver reads the plaintext 96-bit nonce N from the audio file metadata, derives key K via PBKDF2, initializes ChaCha20(K, N), and decrypts the first 8 samples to recover the 4-byte magic word. If the decrypted header equals 0xAB5A3C7D, the LSB extraction pipeline is activated; otherwise, DWT-SVD extraction is used.",
    "Fig. 3": "Fig. 3. Flowchart of the payload routing decision logic. The router inspects the payload size and type to select between the DWT-SVD pipeline (text, up to 1.25 KiB) and the adaptive LSB pipeline (multimedia, up to 594.3 KiB).",
    "Fig. 4": "Fig. 4. SNR distribution across the 70-track EBU SQAM corpus for both embedding modes. The DWT-SVD mode exhibits tight clustering above 65 dB, while the adaptive LSB mode spans a wider range with a mean of 94.9 dB.",
    "Fig. 5": "Fig. 5. CNN detection accuracy with and without ChaCha20 scattering (ablation study). Without scattering, the CNN achieves 92.0% detection at 50% capacity. With ChaCha20 enabled, accuracy drops to 51.4% at 100% capacity, indistinguishable from random guessing.",
}


def set_style_font(style, name="Times New Roman", size=12, bold=False, italic=False, color=None):
    """Configure font properties on a style."""
    font = style.font
    font.name = name
    font.size = Pt(size)
    font.bold = bold
    font.italic = italic
    if color:
        font.color.rgb = RGBColor(*color)
    # Set East Asian font
    rpr = style.element.get_or_add_rPr()
    rFonts = rpr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = parse_xml(f'<w:rFonts {nsdecls("w")} w:eastAsia="{name}"/>')
        rpr.insert(0, rFonts)
    else:
        rFonts.set(qn('w:eastAsia'), name)


def setup_document():
    """Create document with A4 size, margins, and configured styles."""
    doc = Document()

    # A4 page size
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(2.54)
    section.right_margin = Cm(2.54)

    # Add page numbers in footer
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

    # Configure Normal style
    normal = doc.styles['Normal']
    set_style_font(normal, size=12)
    pf = normal.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(6)
    pf.line_spacing = 1.15

    # Heading 1
    h1 = doc.styles['Heading 1']
    set_style_font(h1, size=14, bold=True)
    h1.paragraph_format.space_before = Pt(18)
    h1.paragraph_format.space_after = Pt(6)
    h1.paragraph_format.keep_with_next = True
    # Remove numbering
    pPr = h1.element.get_or_add_pPr()
    numPr = pPr.find(qn('w:numPr'))
    if numPr is not None:
        pPr.remove(numPr)

    # Heading 2
    h2 = doc.styles['Heading 2']
    set_style_font(h2, size=13, bold=True)
    h2.paragraph_format.space_before = Pt(14)
    h2.paragraph_format.space_after = Pt(4)
    h2.paragraph_format.keep_with_next = True
    pPr = h2.element.get_or_add_pPr()
    numPr = pPr.find(qn('w:numPr'))
    if numPr is not None:
        pPr.remove(numPr)

    # Heading 3
    h3 = doc.styles['Heading 3']
    set_style_font(h3, size=12, bold=True)
    h3.paragraph_format.space_before = Pt(12)
    h3.paragraph_format.space_after = Pt(4)
    h3.paragraph_format.keep_with_next = True
    pPr = h3.element.get_or_add_pPr()
    numPr = pPr.find(qn('w:numPr'))
    if numPr is not None:
        pPr.remove(numPr)

    # Heading 4
    h4 = doc.styles['Heading 4']
    set_style_font(h4, size=12, bold=True, italic=True)
    h4.paragraph_format.space_before = Pt(10)
    h4.paragraph_format.space_after = Pt(4)
    h4.paragraph_format.keep_with_next = True
    pPr = h4.element.get_or_add_pPr()
    numPr = pPr.find(qn('w:numPr'))
    if numPr is not None:
        pPr.remove(numPr)

    return doc


def add_run_with_font(paragraph, text, bold=False, italic=False, size=12, font_name="Times New Roman"):
    """Add a run with specific formatting."""
    run = paragraph.add_run(text)
    run.font.name = font_name
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    return run


def add_normal_paragraph(doc, text, bold=False, italic=False, alignment=None, size=12):
    """Add a normal paragraph with optional formatting."""
    p = doc.add_paragraph()
    if alignment:
        p.alignment = alignment
    run = add_run_with_font(p, text, bold=bold, italic=italic, size=size)
    return p


def add_equation(doc, text):
    """Add a centered equation paragraph."""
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
    """Add a figure image and its caption."""
    fig_path = FIGURES.get(fig_key)
    caption = FIGURE_CAPTIONS.get(fig_key, "")
    
    if fig_path and os.path.exists(fig_path):
        # Add image centered
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(12)
        r = p.add_run()
        # Use 6 inches for block diagrams (Fig 1,2,3), 5.5 for charts (Fig 4,5)
        width = Inches(6) if fig_key in ("Fig. 1", "Fig. 2", "Fig. 3") else Inches(5.5)
        r.add_picture(fig_path, width=width)
    else:
        # Placeholder if image not found
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        add_run_with_font(p, f"[{fig_key} image placeholder]", italic=True)

    # Caption below figure
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_after = Pt(12)
    run = cap.add_run(caption)
    run.font.name = "Times New Roman"
    run.font.size = Pt(10)
    run.italic = True


def add_table_from_data(doc, headers, rows, caption_title, caption_desc):
    """Add a table with caption above, borders, and data."""
    # Caption above table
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

    # Create table
    num_cols = len(headers)
    table = doc.add_table(rows=1 + len(rows), cols=num_cols)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    # Set borders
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

    # Header row
    hdr_cells = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr_cells[i].text = ""
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(h)
        run.font.name = "Times New Roman"
        run.font.size = Pt(10)
        run.bold = True
        # Shade header
        shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="D9E2F3" w:val="clear"/>')
        hdr_cells[i]._tc.get_or_add_tcPr().append(shading)

    # Data rows
    for ri, row_data in enumerate(rows):
        row_cells = table.rows[ri + 1].cells
        for ci, val in enumerate(row_data):
            row_cells[ci].text = ""
            p = row_cells[ci].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run(str(val))
            run.font.name = "Times New Roman"
            run.font.size = Pt(10)

    # Spacing after table
    doc.add_paragraph()


def build_docx():
    """Main function: read markdown and build the DOCX."""
    doc = setup_document()

    with open(MD_PATH, "r", encoding="utf-8") as f:
        lines = f.readlines()

    # Strip newlines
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
    email_p = doc.add_paragraph()
    email_p.paragraph_format.space_after = Pt(12)
    add_run_with_font(email_p, "E-mail address: en5023307@uomustansiriyah.edu.iq (K.H. Ismail).", size=10)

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

    # Find abstract text (line 24 in the md)
    abstract_text = lines[23]  # 0-indexed
    abs_p = doc.add_paragraph()
    abs_p.paragraph_format.space_after = Pt(12)
    abs_p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    run = abs_p.add_run(abstract_text)
    run.font.name = "Times New Roman"
    run.font.size = Pt(10)
    run.italic = True

    # ===== PROCESS BODY =====
    # Now process from line 26 onwards (0-indexed: line 25)
    i = 25  # Start after abstract
    in_code_block = False
    code_lines = []

    while i < len(lines):
        line = lines[i]

        # Skip empty lines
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
                # End of code block - add as formatted code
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

        # Figure placeholders: [Fig. N. ...]
        if line.startswith("[Fig. "):
            fig_match = re.match(r'\[(Fig\. \d+)', line)
            if fig_match:
                fig_key = fig_match.group(1)
                add_figure(doc, fig_key)
            i += 1
            continue

        # Table detection
        if line.startswith("Table ") and i + 1 < len(lines):
            # Check if next line is the description, then a markdown table
            table_num_line = line.strip()
            desc_line = ""
            i += 1
            if i < len(lines) and not lines[i].startswith("|"):
                desc_line = lines[i].strip()
                i += 1

            # Skip blank lines
            while i < len(lines) and lines[i].strip() == "":
                i += 1

            # Parse markdown table
            if i < len(lines) and lines[i].startswith("|"):
                headers = [c.strip() for c in lines[i].split("|")[1:-1]]
                i += 1  # skip separator row
                if i < len(lines) and lines[i].startswith("|"):
                    i += 1  # skip the --- row
                
                rows = []
                while i < len(lines) and lines[i].startswith("|"):
                    row = [c.strip() for c in lines[i].split("|")[1:-1]]
                    rows.append(row)
                    i += 1

                add_table_from_data(doc, headers, rows, table_num_line, desc_line)

                # Skip any footnote lines starting with \*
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
        # Level 1: "1. Introduction", "2. Related work", etc.
        h1_match = re.match(r'^(\d+)\. (.+)$', line)
        # Level 2: "2.1. Time-domain..."
        h2_match = re.match(r'^(\d+\.\d+)\. (.+)$', line)
        # Level 3: "3.3.1. Quantization..."
        h3_match = re.match(r'^(\d+\.\d+\.\d+)\. (.+)$', line)
        # End matter headings (no number): Funding, Author contributions, etc.
        end_matter_headings = [
            "Funding", "Author contributions",
            "Declaration of competing interest", "Data availability", "References"
        ]

        if h3_match:
            heading_text = f"{h3_match.group(1)}. {h3_match.group(2)}"
            doc.add_heading(heading_text, level=3)
            i += 1
            continue
        elif h2_match:
            heading_text = f"{h2_match.group(1)}. {h2_match.group(2)}"
            doc.add_heading(heading_text, level=2)
            i += 1
            continue
        elif h1_match:
            heading_text = f"{h1_match.group(1)}. {h1_match.group(2)}"
            doc.add_heading(heading_text, level=1)
            i += 1
            continue
        elif line.strip() in end_matter_headings:
            doc.add_heading(line.strip(), level=1)
            i += 1
            continue

        # Equations: lines with (N) at the end, centered
        eq_match = re.match(r'^(.+?)\s+\((\d+)\)\s*$', line)
        if eq_match and not line.startswith("|") and not line.startswith("•"):
            eq_text = f"{eq_match.group(1)}    ({eq_match.group(2)})"
            add_equation(doc, eq_text)
            i += 1
            continue

        # Tier equations (special format)
        if line.startswith("Tier ") and re.search(r'\(\d+\)\s*$', line):
            add_equation(doc, line.strip())
            i += 1
            continue

        # ODG scale lines
        if line.startswith("ODG = "):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.5)
            run = p.add_run(line)
            run.font.name = "Times New Roman"
            run.font.size = Pt(11)
            i += 1
            continue

        # Bullet points
        if line.startswith("\u2022 "):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.3)
            p.paragraph_format.first_line_indent = Inches(-0.2)
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

            bullet_text = line[2:]  # Remove bullet char
            # Check for bold prefix like "Decoupled dual-mode architecture:"
            bold_match = re.match(r'^(.+?:)\s*(.+)$', bullet_text)
            if bold_match:
                add_run_with_font(p, "\u2022 ", size=12)
                add_run_with_font(p, bold_match.group(1) + " ", bold=True, size=12)
                add_run_with_font(p, bold_match.group(2), size=12)
            else:
                add_run_with_font(p, "\u2022 " + bullet_text, size=12)
            i += 1
            continue

        # Numbered limitation items: (1), (2), etc.
        lim_match = re.match(r'^\((\d+)\)\s+(.+)$', line)
        if lim_match:
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.3)
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            add_run_with_font(p, f"({lim_match.group(1)}) {lim_match.group(2)}", size=12)
            i += 1
            continue

        # Bold inline headers: **Key and nonce management.** etc.
        if line.startswith("**") and "**" in line[2:]:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            # Parse bold sections
            parts = re.split(r'\*\*', line)
            is_bold = False
            for part in parts:
                if part:
                    add_run_with_font(p, part, bold=is_bold, size=12)
                is_bold = not is_bold
            i += 1
            continue

        # Algorithm title line
        if line.startswith("**Algorithm"):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(10)
            clean = line.replace("**", "")
            add_run_with_font(p, clean, bold=True, size=11)
            i += 1
            continue

        # Reference lines: [N] ...
        ref_match = re.match(r'^\[(\d+)\]\s+(.+)$', line)
        if ref_match:
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.3)
            p.paragraph_format.first_line_indent = Inches(-0.3)
            p.paragraph_format.space_after = Pt(2)
            add_run_with_font(p, line, size=10)
            i += 1
            continue

        # Default: normal paragraph
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

        # Handle inline bold
        if "**" in line:
            parts = re.split(r'\*\*', line)
            is_bold = False
            for part in parts:
                if part:
                    add_run_with_font(p, part, bold=is_bold, size=12)
                is_bold = not is_bold
        else:
            add_run_with_font(p, line, size=12)

        i += 1

    # Save
    doc.save(DOCX_PATH)
    print(f"DOCX saved to: {DOCX_PATH}")
    print(f"File size: {os.path.getsize(DOCX_PATH):,} bytes")


if __name__ == "__main__":
    build_docx()
