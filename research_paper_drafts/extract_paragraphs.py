import docx

doc_path = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\Scopus_Ultimate_DWT_SVD_Research_Paper_FINAL_v31.docx"
doc = docx.Document(doc_path)

output_path = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\paper_text.md"
with open(output_path, "w", encoding="utf-8") as f:
    for i, p in enumerate(doc.paragraphs):
        f.write(f"### Paragraph {i} ({p.style.name})\n")
        f.write(p.text + "\n\n")

print(f"Extracted {len(doc.paragraphs)} paragraphs to {output_path}")
