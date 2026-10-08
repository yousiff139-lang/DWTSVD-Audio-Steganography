import docx

def dump_docx(file_path, out_path):
    doc = docx.Document(file_path)
    with open(out_path, 'w', encoding='utf-8') as f:
        for i, p in enumerate(doc.paragraphs):
            f.write(f"[{i}] {p.text}\n")

if __name__ == '__main__':
    dump_docx(r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\Scopus_Ultimate_DWT_SVD_Research_Paper_FINAL_v33.docx", r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\v33_text.md")
