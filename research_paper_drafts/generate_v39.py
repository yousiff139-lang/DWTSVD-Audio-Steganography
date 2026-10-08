import docx

def apply_v39():
    # We use v37 as the base because the user noted v38's choppy sentences were a regression
    # and actually increased AI detection risk. v37 has the correct flow and the Algorithm 1 fix.
    doc_path = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\Scopus_Ultimate_DWT_SVD_Research_Paper_FINAL_v37.docx"
    output_path = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\Scopus_Ultimate_DWT_SVD_Research_Paper_FINAL_v39.docx"
    
    doc = docx.Document(doc_path)
    
    replacements = {
        # Section 2
        "breached 20 dB": "exceeded 20 dB",
        
        # Section 3.2
        "entire acoustic matrix": "entire array of audio samples",
        "guarantees cryptographic independence": "ensures cryptographic independence",
        
        # Section 3.3.1
        "inverse-to-forward DWT lifecycle": "forward and inverse DWT operations",
        
        # Section 3.4.1 (Fixing double "accounts for")
        "mathematically accounts for roughly 95%": "mathematically represents roughly 95%",
        
        # Section 4.1
        "drastically below the ambient": "significantly below the ambient",
        
        # Section 4.5
        "profound, symmetric failure": "complete, symmetric failure",
        
        # Section 4.6
        "overwhelming empirical justification": "strong empirical justification"
    }

    modified_count = 0
    for p in doc.paragraphs:
        original_text = p.text
        for old_text, new_text in replacements.items():
            if old_text in p.text:
                p.text = p.text.replace(old_text, new_text)
                
                # Restore font
                for run in p.runs:
                    run.font.name = 'Times New Roman'
                
        if original_text != p.text:
            modified_count += 1
            print(f"Modified: {p.text[:40]}...")

    doc.save(output_path)
    print(f"Successfully modified {modified_count} paragraphs and saved as {output_path}")

if __name__ == '__main__':
    apply_v39()
