"""
Generate:
1. Rebuttal_Letter.docx - Formatted Word document of the point-by-point rebuttal letter
2. Ismail_Shahadi_Audio_Steganography_v42_Highlighted.docx - Revised manuscript with all changes highlighted in yellow as requested by the editor
"""
import os
import re
from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_COLOR_INDEX
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml, OxmlElement

BASE_DIR = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts"

# ═════════════════════════════════════════════════════════════════════════════
# 1. BUILD REBUTTAL LETTER DOCX
# ═════════════════════════════════════════════════════════════════════════════
def build_rebuttal_docx():
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(2.54)
    sec.bottom_margin = Cm(2.54)
    sec.left_margin = Cm(2.54)
    sec.right_margin = Cm(2.54)
    
    # Title
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(12)
    r = p.add_run("POINT-BY-POINT RESPONSE TO REVIEWER AND EDITOR COMMENTS")
    r.font.name = "Times New Roman"; r.font.size = Pt(14); r.font.bold = True
    
    # Metadata table
    meta = [
        ("Journal:", "Advances in Knowledge-Based Systems, Data Science, and Cybersecurity"),
        ("Manuscript Title:", "A Dual-Mode Audio Steganography Framework Combining DWT-SVD and Adaptive LSB With Cryptographic Permutation"),
        ("Authors:", "Karrar H. Ismail, Haider I. Shahadi"),
        ("Decision:", "MAJOR REVISION"),
        ("Date of Submission:", "August 2026"),
    ]
    t = doc.add_table(rows=len(meta), cols=2)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, (k, v) in enumerate(meta):
        c0, c1 = t.rows[i].cells[0], t.rows[i].cells[1]
        c0.width = Inches(1.8); c1.width = Inches(4.7)
        c0.paragraphs[0].paragraph_format.space_after = Pt(2)
        c1.paragraphs[0].paragraph_format.space_after = Pt(2)
        r0 = c0.paragraphs[0].add_run(k)
        r0.font.name = "Times New Roman"; r0.font.size = Pt(10); r0.font.bold = True
        r1 = c1.paragraphs[0].add_run(v)
        r1.font.name = "Times New Roman"; r1.font.size = Pt(10)
        
    doc.add_paragraph()
    
    # Read markdown
    with open(os.path.join(BASE_DIR, "Rebuttal_Letter.md"), "r", encoding="utf-8") as f:
        raw = f.read()
        
    # Process sections
    lines = raw.split("\n")
    i = 0
    # Skip until Dear Editor
    while i < len(lines) and not lines[i].startswith("Dear Editor"):
        i += 1
        
    in_editorial = False
    
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1; continue
            
        if line.startswith("════"):
            i += 1; continue
            
        # Headers
        if line.startswith("EDITORIAL DECISION"):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(14)
            p.paragraph_format.space_after = Pt(4)
            r = p.add_run(line)
            r.font.name = "Times New Roman"; r.font.size = Pt(11); r.font.bold = True
            r.font.color.rgb = RGBColor(0x8B, 0x00, 0x00)
            i += 1; continue
            
        if line.startswith("RESPONSE TO REVIEWER"):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(16)
            p.paragraph_format.space_after = Pt(6)
            r = p.add_run(line)
            r.font.name = "Times New Roman"; r.font.size = Pt(12); r.font.bold = True
            r.font.color.rgb = RGBColor(0x00, 0x33, 0x66)
            i += 1; continue
            
        if line.startswith("POINT ") or line.startswith("SUMMARY OF CHANGES"):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(12)
            p.paragraph_format.space_after = Pt(4)
            r = p.add_run(line)
            r.font.name = "Times New Roman"; r.font.size = Pt(11); r.font.bold = True
            i += 1; continue
            
        if line.startswith("-----------------"):
            i += 1; continue
            
        # Editorial decision block
        if line.startswith('"MAJOR REVISION'):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.4)
            p.paragraph_format.right_indent = Inches(0.4)
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(8)
            # Add box shading
            shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="FFF2CC" w:val="clear"/>')
            p._p.get_or_add_pPr().append(shd)
            
            # Read until closing quote
            ed_lines = [line]
            while i + 1 < len(lines) and not lines[i].endswith(')"'):
                i += 1
                ed_lines.append(lines[i].strip())
            r = p.add_run("\n".join(ed_lines))
            r.font.name = "Times New Roman"; r.font.size = Pt(9.5); r.font.italic = True; r.font.bold = True
            i += 1; continue
            
        # Reviewer comment block
        if line.startswith("COMMENT:"):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.3)
            p.paragraph_format.right_indent = Inches(0.3)
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(4)
            shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F2F2F2" w:val="clear"/>')
            p._p.get_or_add_pPr().append(shd)
            r1 = p.add_run("Reviewer Comment: ")
            r1.font.name = "Times New Roman"; r1.font.size = Pt(10); r1.font.bold = True
            r2 = p.add_run(line[8:].strip())
            r2.font.name = "Times New Roman"; r2.font.size = Pt(10); r2.font.italic = True
            i += 1; continue
            
        # Author response block
        if line.startswith("RESPONSE:"):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(4)
            r1 = p.add_run("Author Response: ")
            r1.font.name = "Times New Roman"; r1.font.size = Pt(10); r1.font.bold = True
            r1.font.color.rgb = RGBColor(0x00, 0x56, 0xB3)
            r2 = p.add_run(line[9:].strip())
            r2.font.name = "Times New Roman"; r2.font.size = Pt(10)
            i += 1; continue
            
        # Location line
        if line.startswith("LOCATION:"):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(8)
            r1 = p.add_run("Manuscript Location: ")
            r1.font.name = "Times New Roman"; r1.font.size = Pt(9.5); r1.font.bold = True
            r2 = p.add_run(line[9:].strip())
            r2.font.name = "Times New Roman"; r2.font.size = Pt(9.5); r2.font.color.rgb = RGBColor(0x2E, 0x6B, 0x30)
            i += 1; continue
            
        # Table of changes
        if line.startswith("| Change | Location |"):
            headers = ["Change / Action", "Location in Revised Manuscript"]
            i += 2 # Skip separator
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                parts = [c.strip() for c in lines[i].split("|")[1:-1]]
                if len(parts) >= 2:
                    rows.append(parts[:2])
                i += 1
            tbl = doc.add_table(rows=1 + len(rows), cols=2)
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            tbl.style = 'Table Grid'
            tbl.rows[0].cells[0].paragraphs[0].add_run(headers[0]).font.bold = True
            tbl.rows[0].cells[1].paragraphs[0].add_run(headers[1]).font.bold = True
            for ci in range(2):
                tbl.rows[0].cells[ci].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
                shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="D9E2F3" w:val="clear"/>')
                tbl.rows[0].cells[ci]._tc.get_or_add_tcPr().append(shd)
            for ri, rdata in enumerate(rows):
                tbl.rows[ri+1].cells[0].paragraphs[0].add_run(rdata[0]).font.size = Pt(9)
                tbl.rows[ri+1].cells[1].paragraphs[0].add_run(rdata[1]).font.size = Pt(9)
            doc.add_paragraph()
            continue
            
        # Regular text
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run(line)
        r.font.name = "Times New Roman"; r.font.size = Pt(10)
        i += 1
        
    out_path = os.path.join(BASE_DIR, "Rebuttal_Letter.docx")
    doc.save(out_path)
    print(f"Rebuttal Letter DOCX saved: {out_path} ({os.path.getsize(out_path):,} bytes)")

# ═════════════════════════════════════════════════════════════════════════════
# 2. BUILD HIGHLIGHTED MANUSCRIPT DOCX
# ═════════════════════════════════════════════════════════════════════════════
def build_highlighted_manuscript():
    from build_perfect_docx import build_manuscript
    # First make sure base is fresh
    # Now let's create a highlighted copy
    src = os.path.join(BASE_DIR, "Ismail_Shahadi_Audio_Steganography_v42_Revised.docx")
    dst = os.path.join(BASE_DIR, "Ismail_Shahadi_Audio_Steganography_v42_Highlighted.docx")
    
    doc = Document(src)
    
    # Highlights definitions (substrings to highlight in yellow)
    HIGHLIGHT_PHRASES = [
        "1.1. Contributions",
        "Dual-mode routing architecture.",
        "ChaCha20-based cryptographic index scattering.",
        "Asymmetric stereo XOR masking.",
        "Psychoacoustic QIM step-size adaptation.",
        "Empirical QIM drift characterization.",
        "Table 1. Summary comparison of related methods",
        "Mode selection is performed by the operator",
        "designed for lossless PCM and FLAC distribution channels",
        "Both pipelines are fragile under lossy compression (MP3, Opus), a structural constraint shared with comparable transform-domain systems and consistent with the framework's design scope of lossless transmission channels.",
        "The framework targets lossless PCM transmission scenarios — including direct file transfer, FLAC streaming, and forensic evidence chains — where channel integrity is preserved.",
        "Table 2. Implementation parameters.",
        "Table 3. Imperceptibility summary across the 70-track SQAM corpus.",
        "Confidence intervals were computed using bootstrap resampling with 10,000 iterations.",
        "BER 0% (AWGN only)",
        "Fragile",
        "Stratified splits (56 training, 14 testing per fold)",
        "The architecture was selected as a reproducible baseline with published audio steganalysis results, not as a claim of state-of-the-art detection resistance.",
        "Post-2022 attention-based and transformer-driven steganalysis models may achieve higher detection rates",
        "4.7. Integrity considerations",
        "Active tampering adversaries",
        "ChaCha20-Poly1305 AEAD",
        "Source code, configuration files, evaluation scripts, and derived test outputs are publicly available at https://github.com/DWTSVD-Steganography/Dual-Mode-Audio-Stego",
    ]
    
    # Search and highlight paragraphs or runs
    for p in doc.paragraphs:
        t = p.text
        # If paragraph starts with whole new section or key sentence:
        if (p.text.startswith("1.1.") or 
            p.text.startswith("1. **Dual-mode") or 
            p.text.startswith("2. **ChaCha20") or 
            p.text.startswith("3. **Asymmetric") or 
            p.text.startswith("4. **Psychoacoustic") or 
            p.text.startswith("5. **Empirical") or
            p.text.startswith("4.7. Integrity considerations") or
            "Active tampering" in p.text or
            "Integrating ChaCha20-Poly1305" in p.text or
            "Post-2022 attention-based" in p.text or
            "Mode selection is performed by the operator" in p.text or
            "designed for lossless PCM/FLAC distribution channels" in p.text or
            "Confidence intervals were computed using bootstrap" in p.text or
            "Source code, configuration files" in p.text):
            
            for r in p.runs:
                r.font.highlight_color = WD_COLOR_INDEX.YELLOW
        else:
            for phrase in HIGHLIGHT_PHRASES:
                if phrase in t:
                    for r in p.runs:
                        if phrase in r.text or any(w in r.text for w in phrase.split()[:3]):
                            r.font.highlight_color = WD_COLOR_INDEX.YELLOW
                            
    # Also highlight in Table 1 (Component comparison), Table 2, Table 3, Table 4
    if len(doc.tables) >= 4:
        # Table 0 is Table 1 in paper: highlight all cells in Table 0
        for row in doc.tables[0].rows:
            for cell in row.cells:
                for p in cell.paragraphs:
                    for r in p.runs:
                        r.font.highlight_color = WD_COLOR_INDEX.YELLOW
                        
        # Table 1 is Table 2 (Parameters): highlight
        for row in doc.tables[1].rows:
            for cell in row.cells:
                for p in cell.paragraphs:
                    for r in p.runs:
                        r.font.highlight_color = WD_COLOR_INDEX.YELLOW
                        
        # Table 2 is Table 3 (Imperceptibility): highlight
        for row in doc.tables[2].rows:
            for cell in row.cells:
                for p in cell.paragraphs:
                    for r in p.runs:
                        r.font.highlight_color = WD_COLOR_INDEX.YELLOW
                        
        # Table 3 is Table 4 (SOTA): highlight robustness column
        t4 = doc.tables[3]
        for row in t4.rows:
            if len(row.cells) >= 5:
                for p in row.cells[4].paragraphs:
                    for r in p.runs:
                        r.font.highlight_color = WD_COLOR_INDEX.YELLOW

    doc.save(dst)
    print(f"Highlighted Manuscript DOCX saved: {dst} ({os.path.getsize(dst):,} bytes)")

if __name__ == '__main__':
    build_rebuttal_docx()
    build_highlighted_manuscript()
