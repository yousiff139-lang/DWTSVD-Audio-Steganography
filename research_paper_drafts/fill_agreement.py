import docx
import sys

def fill_agreement(doc_path, out_path):
    d = docx.Document(doc_path)
    
    corresponding_author = "Karrar H. Ismail"
    title = "A Dual-Mode Audio Steganography Framework Combining DWT-SVD and Adaptive LSB with Cryptographic Permutation"
    other_authors = "Haider I. Shahadi"
    name_institution = "Karrar H. Ismail, Computer Engineering Department, Mustansiriyah University"
    
    # We replace exact known paragraphs based on structure:
    # 5: corresponding author blank
    # 34: Title blank
    # 38: Other authors blank 1
    # 40: Other authors blank 2
    # 90: Name, Institution blank (______)
    
    try:
        d.paragraphs[5].text = corresponding_author
        d.paragraphs[34].text = title
        d.paragraphs[38].text = other_authors
        d.paragraphs[40].text = ""  # clear second line
        
        # for name institution, verify it's the right line
        for i, p in enumerate(d.paragraphs):
            if p.text == "Name, Institution":
                if "___" in d.paragraphs[i-1].text:
                    d.paragraphs[i-1].text = name_institution
                break
    except IndexError as e:
        print("Error with paragraph index:", e)
        sys.exit(1)

    d.save(out_path)
    print("Saved filled agreement to", out_path)

if __name__ == "__main__":
    doc_path = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\J.UCS_Publishing_agreement_jucs_author.doc"
    out_path = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\J.UCS_Publishing_Agreement_Filled.docx"
    fill_agreement(doc_path, out_path)
