import docx
from docx.shared import Pt
import sys

def apply_humanization_v34():
    doc_path = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\Scopus_Ultimate_DWT_SVD_Research_Paper_FINAL_v33.docx"
    output_path = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\Scopus_Ultimate_DWT_SVD_Research_Paper_FINAL_v34.docx"
    
    doc = docx.Document(doc_path)
    
    alg1_old = " 8: for idx in π:\n 9:     sample = T_left[idx]"
    alg1_new = " 8: for idx in π:\n 8b:    if idx < 16: continue  // exclude header\n 9:     sample = T_left[idx]"

    for i, p in enumerate(doc.paragraphs):
        if alg1_old in p.text:
            p.text = p.text.replace(alg1_old, alg1_new)
            for run in p.runs:
                run.font.name = 'Courier New' # Algorithms are typically monospaced
                run.font.size = Pt(10)
            print(f"Fixed Algorithm 1 in paragraph {i}")

    doc.save(output_path)

if __name__ == '__main__':
    apply_humanization_v34()
