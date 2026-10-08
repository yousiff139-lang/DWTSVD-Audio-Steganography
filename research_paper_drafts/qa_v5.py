import docx
import re
from collections import Counter

doc = docx.Document(r'c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\AAIML_DWT_SVD_Research_Paper_v5.docx')

print("=== QA REPORT ===")

# 1. Check Font Sizes
print("\n--- FONT SIZES ---")
size_counter = Counter()
for p in doc.paragraphs:
    if p.text.strip() and p.runs:
        sz = p.runs[0].font.size
        pt = sz.pt if sz else "Not Set (Default)"
        size_counter[pt] += 1
print("Paragraph Font Sizes:", size_counter.most_common())

# 2. Check for leftover Author-Year citations like [Smith, 2020]
print("\n--- LEFTOVER AUTHOR-YEAR CITATIONS ---")
leftovers = []
for p in doc.paragraphs:
    # Match [Word(s), Year] or [Word(s) et al., Year]
    matches = re.findall(r'\[[A-Za-z\s]+, \d{4}\]', p.text)
    if matches:
        leftovers.extend(matches)
if leftovers:
    print("Found leftovers:", leftovers)
else:
    print("Clean: No Author-Year citations found.")

# 3. Check Figure/Table Caps
print("\n--- FIGURE/TABLE LABELS ---")
lower_labels = []
for p in doc.paragraphs:
    if re.match(r'^(Figure|Table)\s+\d+', p.text):
        lower_labels.append(p.text[:20])
if lower_labels:
    print("WARNING: Found non-caps labels:", lower_labels)
else:
    print("Clean: All start with FIGURE or TABLE (or none exist at paragraph start).")

# 4. Check References Section Vancouver format
print("\n--- REFERENCES FORMAT ---")
ref_started = False
invalid_refs = []
for p in doc.paragraphs:
    if "References" in p.text:
        ref_started = True
        continue
    if ref_started and p.text.strip().startswith('['):
        # A rough check for Vancouver: [N] Author. Title. Journal. Year;Vol:Pages.
        if not re.search(r'\d{4};\d+:\d+', p.text) and not re.search(r'\d{4}\.', p.text):
            invalid_refs.append(p.text[:50])
if invalid_refs:
    print("WARNING: These refs might not be Vancouver:", invalid_refs)
else:
    print("Clean: All refs look Vancouver-ish.")

# 5. Check orphan [N] tags or missing brackets
print("\n--- CITATION ORPHANS ---")
text_dump = '\n'.join(p.text for p in doc.paragraphs)
orphans = re.findall(r'et al\.(?! \[\d)', text_dump)
print(f"Occurrences of 'et al.' without an immediate space and bracket: {len(orphans)}")
for o in re.findall(r'.{0,15}et al\..{0,15}', text_dump):
    if '[' not in o:
        print(f"  > '{o.strip()}'")

print("\n--- END OF QA ---")
