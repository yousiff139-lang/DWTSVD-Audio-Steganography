import docx
import re

doc = docx.Document(r'c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\AAIML_DWT_SVD_Research_Paper_v3.docx')

citations_to_fix = [
    (r"Bender and colleagues", r"Bender and colleagues [1]"),
    (r"Djebbar's team", r"Djebbar's team [2]"),
    (r"Kirovski and Malvar\.", r"Kirovski and Malvar [19]."),
    (r"Kirovski and Malvar(?! \[)", r"Kirovski and Malvar [19]"),
    (r"Firdaus and team", r"Firdaus and team [8]"),
    (r"Manjunath et al\.", r"Manjunath et al. [9]"),
    (r"Vivekananda Bhat and team", r"Vivekananda Bhat and team [3]"),
    (r"Lin et al\.'s work", r"Lin et al.'s work [17]")
]

punctuation_fixes = [
    "structured like so",
    "analysis through Singular Value Decomposition shortly after",
    "earlier choices in the sequence",
    "selecting the closest match",
    "stays sharply limited",
    "adapts to tighter constraints",
    "blend in unnoticed",
    "defined by the allocation rules",
    "total embedding size",
    "at this level consistently",
    "speed aligns accordingly",
    "behaves across frequencies",
    "reflect auditory sensitivity patterns",
    "via straight-line transformation",
    "energy assessments across segments",
    "mathematical variance alone",
    "this ratio appears as",
    "followed this adaptation",
    "four key elements"
]

for p in doc.paragraphs:
    # 1. Fix missing citations
    for old, new in citations_to_fix:
        # Avoid double-applying by checking if the new string (without regex escape chars) is in the text
        new_literal = new.replace(r'\[', '[').replace(r'\]', ']')
        if re.search(old, p.text) and new_literal not in p.text:
            for run in p.runs:
                if re.search(old, run.text):
                    run.text = re.sub(old, new_literal, run.text)
            if re.search(old, p.text) and new_literal not in p.text:
                p.text = re.sub(old, new_literal, p.text)
    
    # 2. Fix missing punctuation
    stripped = p.text.rstrip()
    for phrase in punctuation_fixes:
        if stripped.endswith(phrase):
            # Append a colon to the last run
            if p.runs:
                p.runs[-1].text += ":"
            else:
                p.text += ":"
            break
            
    # 3. Fix unnumbered equation
    if "S2 = ChaCha20(K, N ⊕ 1)" in p.text and "(12)" not in p.text:
        for run in p.runs:
            if "S2 = ChaCha20(K, N ⊕ 1)" in run.text:
                run.text = run.text.replace("S2 = ChaCha20(K, N ⊕ 1)", "where S2 = ChaCha20(K, N ⊕ 1)")
        if "where S2" not in p.text and "S2 = " in p.text:
            p.text = p.text.replace("S2 = ChaCha20(K, N ⊕ 1)", "where S2 = ChaCha20(K, N ⊕ 1)")

doc.save(r'c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\AAIML_DWT_SVD_Research_Paper_v4.docx')
print("Successfully generated v4 doc.")
