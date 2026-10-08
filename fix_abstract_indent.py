import docx
from docx.shared import Pt, Inches

doc_path = r'c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\Ismail_Shahadi_Audio_Steganography_Manuscript.docx'
out_path = r'c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\Ismail_Shahadi_Audio_Steganography_FINAL.docx'
doc = docx.Document(doc_path)

abstract_found = False
for p in doc.paragraphs:
    if p.text.strip() == 'Abstract':
        abstract_found = True
        continue
    
    if abstract_found:
        if p.text.strip().startswith('1. INTRODUCTION'):
            break
        
        # Apply indentation to Abstract text and Keywords
        p.paragraph_format.left_indent = Pt(15)
        p.paragraph_format.right_indent = Pt(15)
        
        # Ensure keywords are justified if they aren't already
        p.alignment = docx.enum.text.WD_ALIGN_PARAGRAPH.JUSTIFY

doc.save(out_path)
print("Applied indentation to abstract and keywords. Saved as FINAL.")
