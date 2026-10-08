import docx

doc = docx.Document(r'c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\AAIML_DWT_SVD_Research_Paper_v4.docx')
text = '\n'.join(p.text for p in doc.paragraphs)

print("--- CITATIONS ---")
for name in ["Bender and colleagues", "Djebbar's team", "Kirovski and Malvar", "Firdaus and team", "Manjunath et al", "Vivekananda Bhat and team", "Lin et al.'s work"]:
    import re
    matches = re.findall(name + r'[^.]*.{0,10}', text)
    print(f"{name}: {matches}")

print("--- PUNCTUATION ---")
import re
for phrase in ["four key elements:", "structured like so:", "shortly after:", "in the sequence:", "closest match:", "sharply limited:", "tighter constraints:", "blend in unnoticed:", "allocation rules:", "embedding size:", "consistently:", "accordingly:", "across frequencies:", "sensitivity patterns:", "straight-line transformation:", "across segments:", "variance alone:", "appears as:", "adaptation:"]:
    matches = re.findall(r'.{0,20}' + phrase, text)
    print(f"{phrase}: {len(matches)} found")

print("--- UNNUMBERED EQ ---")
matches = re.findall(r'.{0,20}where S2 = ChaCha20', text)
print(f"where S2: {matches}")

