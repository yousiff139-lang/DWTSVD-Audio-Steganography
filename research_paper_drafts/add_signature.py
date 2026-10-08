import docx
from docx.shared import Pt, RGBColor
from docx.oxml.ns import qn

def add_signature_and_date(doc_path, out_path):
    d = docx.Document(doc_path)
    
    # Date at index 83
    # Original text: 'Date \t____________________'
    if 'Date' in d.paragraphs[83].text:
        d.paragraphs[83].text = 'Date \t June 20, 2026'
    
    # Signature line at index 86
    # Original text: '_____________________________________'
    if '___' in d.paragraphs[86].text:
        # Clear paragraph
        p = d.paragraphs[86]
        p.text = ""
        
        # Add new run with signature
        run = p.add_run("Karrar H. Ismail")
        
        # Style as handwriting
        font = run.font
        font.name = 'Lucida Handwriting'
        # Fallback to Segoe Script if Lucida isn't there, but word handles missing fonts by falling back
        # Let's set the complex script font too just in case
        run._element.rPr.rFonts.set(qn('w:eastAsia'), 'Lucida Handwriting')
        
        font.size = Pt(18)
        # Blue pen color
        font.color.rgb = RGBColor(0x00, 0x00, 0x8B) # Dark Blue

    d.save(out_path)
    print("Added signature and date successfully to", out_path)

if __name__ == "__main__":
    doc_path = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\J.UCS_Publishing_Agreement_Filled.docx"
    out_path = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\J.UCS_Publishing_Agreement_Signed.docx"
    add_signature_and_date(doc_path, out_path)
