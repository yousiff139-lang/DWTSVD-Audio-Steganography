import docx
from docx.shared import Pt

def fix_ref_23():
    doc_path = 'Scopus_Ultimate_DWT_SVD_Research_Paper_FINAL_v28.docx'
    output_path = 'Scopus_Ultimate_DWT_SVD_Research_Paper_FINAL_v29.docx'
    
    doc = docx.Document(doc_path)
    
    for p in doc.paragraphs:
        if "[23] Manjunath, S." in p.text:
            p.text = "[23] Manjunath, K., Ramaiah, G. N., & GiriPrasad, M. N. (2022). Backward movement oriented shark smell optimization-based audio steganography using encryption and compression strategies. Digital Signal Processing, 120, 103265."
            for run in p.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(11)

    doc.save(output_path)
    print(f"Successfully generated {output_path}")

if __name__ == '__main__':
    fix_ref_23()
