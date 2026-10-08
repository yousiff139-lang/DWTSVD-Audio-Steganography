import re

with open(r'c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\final_v2_full_dump.txt', encoding='utf-8') as f:
    lines = f.readlines()

full = ' '.join(lines)

print("=== 1. REMAINING AUTHOR-YEAR CITATIONS ===")
author_year = re.findall(r'\[(?:Bender|Djebbar|Vivekananda|Al-Haj|Nasr|Hamdi|Baluja|Firdaus|Manjunath|Ozer|Volkhonskiy|Hayes|Kreuk|Westfeld|Dumitrescu|Fridrich|Lin|Nir|Chen|European|ITU|Kirovski)[^\]]*\d{4}\]', full)
print(f"  Found: {len(author_year)}")
for c in author_year:
    print(f"    {c}")

print("\n=== 2. NUMBERED CITATIONS FOUND ===")
num_cites = re.findall(r'\[\d+(?:[,-]\d+)*\]', full)
# Exclude reference list entries
body_cites = [c for c in num_cites if c not in ['[0]', '[3]']]
print(f"  Total: {len(num_cites)}")

print("\n=== 3. LOWERCASE 'Figure X' REMAINING ===")
old_figs = re.findall(r'(?<!\w)Figure \d+', full)
print(f"  Found: {len(old_figs)}")
for f_ in old_figs:
    print(f"    {f_}")

print("\n=== 4. LOWERCASE 'Table X' REMAINING ===")
old_tabs = re.findall(r'(?<!\w)Table \d+', full)
print(f"  Found: {len(old_tabs)}")
for t_ in old_tabs:
    print(f"    {t_}")

print("\n=== 5. UPPERCASE 'FIGURE X' ===")
new_figs = re.findall(r'FIGURE \d+', full)
print(f"  Found: {len(new_figs)}")

print("\n=== 6. UPPERCASE 'TABLE X' ===")
new_tabs = re.findall(r'TABLE \d+', full)
print(f"  Found: {len(new_tabs)}")

print("\n=== 7. KEYWORDS CHECK ===")
for line in lines:
    if 'Keywords:' in line:
        print(f"  {line.strip()}")
        break

print("\n=== 8. GARBLED TEXT CHECK ===")
if 'S[Ref' in full:
    print("  !! GARBLED S[Ref] FOUND")
else:
    print("  OK - No S[Ref] garbling")
if 'S[Kirovski' in full:
    print("  !! GARBLED S[Kirovski] FOUND")
else:
    print("  OK - No S[Kirovski] garbling")

print("\n=== 9. REFERENCE FORMAT CHECK ===")
in_refs = False
ref_nums = []
for line in lines:
    if 'References' in line and '[217]' in line:
        in_refs = True
        continue
    if in_refs:
        m = re.match(r'.*\[(\d+)\]', line.strip())
        if m:
            ref_nums.append(int(m.group(1)))

print(f"  Reference numbers: {ref_nums}")
expected = list(range(1, 24))
if ref_nums == expected:
    print("  OK - References numbered 1-23 in order")
else:
    print(f"  !! MISMATCH - Expected {expected}")

print("\n=== 10. REFERENCE STYLE CHECK (Vancouver vs JUCS) ===")
jucs_style = 0
vanc_style = 0
for line in lines:
    if in_refs and re.search(r'\[\d+\].*AND.*\d{4}\s*:', line):
        jucs_style += 1
    if in_refs and re.search(r'\[\d+\].*\.\s*\d{4};', line):
        vanc_style += 1
print(f"  JUCS-style (AND, Year :): {jucs_style}")
print(f"  Vancouver-style (. Year;Vol): {vanc_style}")

print("\n=== 11. ACKNOWLEDGMENT SECTION ===")
has_ack = any('Acknowledgment' in line for line in lines)
print(f"  Found: {has_ack}")

print("\n=== 12. CITATION TABLE 1 vs Bhat et al. [4] ===")
for line in lines:
    if 'Bhat et al.' in line and '[' in line:
        # Check if the citation is numbered
        m = re.search(r'Bhat et al\. \[(\d+)\]', line)
        if m:
            print(f"  Bhat et al. cited as [{m.group(1)}]")
        else:
            m2 = re.search(r'Bhat et al\. \[([^\]]+)\]', line)
            if m2:
                print(f"  !! Bhat et al. has unconverted: [{m2.group(1)}]")

print("\n=== 13. TABLE CELL CITATIONS ===")
# Check table rows for author-year citations
for line in lines:
    if 'Row' in line and ('et al.' in line):
        m = re.findall(r'\[([^\]]+)\]', line)
        for match in m:
            if re.match(r'\d+$', match):
                pass  # It's a number - good
            elif re.match(r'.*\d{4}$', match):
                print(f"  !! Unconverted in table: [{match}]")

print("\n=== 14. HEADER JOURNAL NAME ===")
for line in lines:
    if 'Advances in' in line:
        # Check if it says the right journal
        if 'Knowledge-Based' in line or 'Cybersecurity' in line:
            print("  OK - Correct journal name")
        elif 'Artificial Intelligence and Machine Learning' in line:
            print("  !! Still has old journal name (AAIML)")
        break

print("\n=== 15. ABSTRACT WORD COUNT ===")
for line in lines:
    if '[9]' in line and 'Getting more data' in line:
        words = line.split(']', 1)[1].strip().split()
        print(f"  Abstract word count: {len(words)} (requirement: 200-280)")
        break

print("\n=== DONE ===")
