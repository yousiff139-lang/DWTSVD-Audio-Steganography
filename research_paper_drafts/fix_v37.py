import docx

def fix_v37():
    doc_path = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\Scopus_Ultimate_DWT_SVD_Research_Paper_FINAL_v36.docx"
    output_path = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\Scopus_Ultimate_DWT_SVD_Research_Paper_FINAL_v37.docx"
    
    doc = docx.Document(doc_path)
    
    for p in doc.paragraphs:
        if "4: enc_header = header ⊕ S[0:7]" in p.text:
            p.text = p.text.replace("4: enc_header = header ⊕ S[0:7]", "4: enc_header = header ⊕ S[0:8]")
            # Ensure the font formatting is preserved if it's algorithm pseudo-code (typically courier or times)
            for run in p.runs:
                run.font.name = 'Courier New'

    doc.save(output_path)
    print(f"Successfully generated {output_path}")

if __name__ == '__main__':
    fix_v37()
