import docx
from docx.shared import Pt
import re

doc = docx.Document(r'c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\AAIML_DWT_SVD_Research_Paper_v4.docx')

def set_font_size(p, size_pt):
    for run in p.runs:
        run.font.size = Pt(size_pt)
        run.font.name = 'Times New Roman'

def set_bold(p):
    for run in p.runs:
        run.font.bold = True

for i, p in enumerate(doc.paragraphs):
    text = p.text.strip()
    if not text:
        continue
    
    # 1. Identify affiliations
    is_affiliation = ("Department" in text and "University" in text and "Iraq" in text)
    
    # 2. Identify Titles / Section Headings
    is_main_title = ("DUAL-MODE AUDIO STEGANOGRAPHY FRAMEWORK" in text and i < 5)
    is_section_heading = False
    
    # Match numbering like "1. INTRODUCTION", "2.1. Time-domain...", "4.5.1. Chi-square..."
    if re.match(r'^\d+(\.\d+)*\.\s+[A-Z]', text, re.IGNORECASE) and len(text) < 150:
        is_section_heading = True
    elif text in ["Abstract", "References", "Acknowledgment", "Funding", "Author contributions", "Data availability", "Conflict of Interest"]:
        is_section_heading = True

    # Apply formatting
    if is_main_title or is_section_heading:
        set_font_size(p, 13)
        set_bold(p)
    elif is_affiliation:
        set_font_size(p, 9)
    else:
        # Default for Authors, Copyright, Body text, Keywords, Captions, Equations, etc.
        set_font_size(p, 11)

# Apply size 11 to all tables
for t in doc.tables:
    for row in t.rows:
        for cell in row.cells:
            for p in cell.paragraphs:
                set_font_size(p, 11)

doc.save(r'c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\AAIML_DWT_SVD_Research_Paper_v5.docx')
print("Saved v5 with new font sizes.")
