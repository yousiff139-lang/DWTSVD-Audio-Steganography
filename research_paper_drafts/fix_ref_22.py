import docx

def fix_ref_22():
    doc_path = 'Scopus_Ultimate_DWT_SVD_Research_Paper_FINAL_v27.docx'
    output_path = 'Scopus_Ultimate_DWT_SVD_Research_Paper_FINAL_v28.docx'
    
    doc = docx.Document(doc_path)
    
    for p in doc.paragraphs:
        if "[22] Firdaus, M." in p.text:
            p.text = "[22] Firdaus, D. T., Croix, N. J. D. L., Ahmad, T., Mukanyiligira, D., & Sibomana, L. (2025). Steganographic model to conceal the secret data in audio files utilizing a fourfold paradigm: Interpolation, multi-layering, optimized sample space, and smoothing. Journal of Safety Science and Resilience, 6(2), 138–149."
            
            # Maintain the font
            for run in p.runs:
                run.font.name = 'Times New Roman'
                from docx.shared import Pt
                run.font.size = Pt(11)
            # If the text replacement destroyed the runs, recreate them
            if not p.runs:
                run = p.add_run(p.text)
                run.font.name = 'Times New Roman'
                from docx.shared import Pt
                run.font.size = Pt(11)
                p.text = "" # Actually wait, p.text = ... already creates a single run. Let's just fix the font of the runs.
                
            # A safer way to replace text and keep font:
            p.text = "[22] Firdaus, D. T., Croix, N. J. D. L., Ahmad, T., Mukanyiligira, D., & Sibomana, L. (2025). Steganographic model to conceal the secret data in audio files utilizing a fourfold paradigm: Interpolation, multi-layering, optimized sample space, and smoothing. Journal of Safety Science and Resilience, 6(2), 138–149."
            for run in p.runs:
                run.font.name = 'Times New Roman'
                from docx.shared import Pt
                run.font.size = Pt(11)

    doc.save(output_path)
    print(f"Successfully generated {output_path}")

if __name__ == '__main__':
    fix_ref_22()
