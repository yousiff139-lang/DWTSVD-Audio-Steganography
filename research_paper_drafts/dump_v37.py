import docx
import sys

def dump_v37():
    doc_path = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\Scopus_Ultimate_DWT_SVD_Research_Paper_FINAL_v37.docx"
    output_path = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\v37_text.txt"
    
    doc = docx.Document(doc_path)
    with open(output_path, "w", encoding="utf-8") as f:
        for i, p in enumerate(doc.paragraphs):
            f.write(f"[{i}] {p.text}\n")

if __name__ == '__main__':
    dump_v37()
