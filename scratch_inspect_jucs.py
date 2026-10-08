import re

file_path = "jucs_sample_text.txt"
with open(file_path, "r", encoding="utf-8") as f:
    text = f.read()

print("--- CITATION ANALYSIS ---")
# Find some instances of brackets with text inside, like [Author, Year] or [1]
bracket_contents = re.findall(r'\[([^\]]+)\]', text)
author_year_count = 0
numeric_count = 0
other_count = 0

for item in bracket_contents[:30]:
    # Check if numeric
    if re.match(r'^\d+$', item.strip()):
        numeric_count += 1
    elif re.search(r'\d{4}', item):
        author_year_count += 1
    else:
        other_count += 1
    print(f"Bracket item: {item!r}")

print(f"\nCounts in first 30 brackets: Author-Year: {author_year_count}, Numeric: {numeric_count}, Other: {other_count}")

print("\n--- HEADING ANALYSIS (FIRST 10 HEADINGS) ---")
# Headings typically start at the beginning of a line with a number
lines = text.split("\n")
headings = []
for line in lines:
    line_s = line.strip()
    if re.match(r'^\d+(\.\d+)*\s+[A-Z]', line_s):
        headings.append(line_s)
    elif line_s in ["References", "Abstract", "Keywords", "Categories", "DOI"]:
        headings.append(line_s)

for h in headings[:15]:
    print(f"Heading: {h}")

print("\n--- FIGURE AND TABLE CAPTIONS ---")
fig_captions = [line.strip() for line in lines if line.strip().startswith("Figure ") or line.strip().startswith("Fig. ") or line.strip().startswith("Table ")]
for c in fig_captions[:10]:
    print(f"Caption: {c}")

print("\n--- BIBLIOGRAPHY SECTION ---")
# Find References section and show first 30 lines of it
ref_pos = text.find("\nReferences\n")
if ref_pos == -1:
    ref_pos = text.find("\nReferences \n")
if ref_pos == -1:
    # Try case insensitive
    ref_match = re.search(r'\nreferences\n', text, re.IGNORECASE)
    if ref_match:
        ref_pos = ref_match.start()

if ref_pos != -1:
    print(text[ref_pos:ref_pos+1000])
else:
    print("References section not found by exact match.")
