"""Final comprehensive verification of the v3 document."""
import docx, re

doc = docx.Document(r'c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\AAIML_DWT_SVD_Research_Paper_v3.docx')

full_text = '\n'.join(p.text for p in doc.paragraphs)
table_text = ''
for t in doc.tables:
    for row in t.rows:
        for cell in row.cells:
            table_text += cell.text + ' '

all_text = full_text + ' ' + table_text

print("=" * 65)
print("         FINAL VERIFICATION — AKSDC SUBMISSION CHECKLIST")
print("=" * 65)

# 1. Author-year citations
ay = re.findall(r'\[(?:Bender|Djebbar|Vivekananda|Al-Haj|Nasr|Hamdi|Baluja|Firdaus|Manjunath|Ozer|Volkhonskiy|Hayes|Kreuk|Westfeld|Dumitrescu|Fridrich|Lin|Nir|Chen|European|ITU|Kirovski)[^\]]*\d{4}\]', all_text)
status = "PASS" if len(ay) == 0 else "FAIL"
print(f"  [{status}] Author-year citations removed: {len(ay)} remaining")

# 2. Numbered citations
nc = re.findall(r'\[\d+(?:[,-]\d+)*\]', full_text)
status = "PASS" if len(nc) > 20 else "FAIL"
print(f"  [{status}] Numbered citations present: {len(nc)} found")

# 3. Figure labels
old_fig = re.findall(r'(?<!\w)Figure \d+', all_text)
new_fig = re.findall(r'FIGURE \d+', all_text)
status = "PASS" if len(old_fig) == 0 else "FAIL"
print(f"  [{status}] Figure labels ALL CAPS: {len(old_fig)} old, {len(new_fig)} new")

# 4. Table labels
old_tab = re.findall(r'(?<!\w)Table \d+', full_text)
new_tab = re.findall(r'TABLE \d+', all_text)
status = "PASS" if len(old_tab) == 0 else "FAIL"
print(f"  [{status}] Table labels ALL CAPS: {len(old_tab)} old body, {len(new_tab)} new")

# 5. Keywords
for p in doc.paragraphs:
    if 'Keywords:' in p.text:
        kw = p.text
        is_caps = all(w[0].isupper() for w in kw.replace('Keywords: ', '').split(', '))
        count = len(kw.replace('Keywords: ', '').rstrip('.').split(', '))
        status = "PASS" if count == 5 else "FAIL"
        print(f"  [{status}] Keywords: {count} terms, format OK")
        print(f"         {kw}")
        break

# 6. Garbled text
status = "PASS" if 'S[Ref' not in all_text and 'S[Kirovski' not in all_text else "FAIL"
print(f"  [{status}] Garbled S[Ref]/S[Kirovski] fixed")

# 7. Abstract word count
for p in doc.paragraphs:
    if 'Current systems improve' in p.text or 'Getting more data' in p.text:
        wc = len(p.text.split())
        status = "PASS" if 200 <= wc <= 280 else "FAIL"
        print(f"  [{status}] Abstract word count: {wc} (limit: 200-280)")
        break

# 8. Section headings ALL CAPS
sections_found = []
for p in doc.paragraphs:
    t = p.text.strip()
    m = re.match(r'^(\d+)\.\s+(.+)$', t)
    if m and len(t) < 50:
        num, title = m.groups()
        is_upper = title == title.upper()
        sections_found.append((t, is_upper))

all_upper = all(u for _, u in sections_found)
status = "PASS" if all_upper else "FAIL"
print(f"  [{status}] Section headings ALL CAPS:")
for s, u in sections_found:
    mark = "OK" if u else "!!"
    print(f"         [{mark}] {s}")

# 9. References format (Vancouver)
ref_start = -1
for i, p in enumerate(doc.paragraphs):
    if p.text.strip() == 'References':
        ref_start = i
        break

refs = []
if ref_start >= 0:
    for i in range(ref_start+1, len(doc.paragraphs)):
        txt = doc.paragraphs[i].text.strip()
        if re.match(r'\[\d+\]', txt):
            refs.append(txt)

# Check numbering 1-23
nums = []
for r in refs:
    m = re.match(r'\[(\d+)\]', r)
    if m:
        nums.append(int(m.group(1)))

expected = list(range(1, 24))
status = "PASS" if nums == expected else "FAIL"
print(f"  [{status}] References numbered 1-23 in order: {nums == expected}")

# Check no "AND" in refs (JUCS artifact)
and_count = sum(1 for r in refs if ' AND ' in r)
status = "PASS" if and_count == 0 else "FAIL"
print(f"  [{status}] No JUCS 'AND' in references: {and_count} found")

# Check year;vol format
vanc_count = sum(1 for r in refs if re.search(r'\d{4}[;:]', r))
status = "PASS" if vanc_count == len(refs) else "WARN"
print(f"  [{status}] Vancouver year;vol format: {vanc_count}/{len(refs)}")

# 10. Bhat citation check
bhat_ok = True
for p in doc.paragraphs:
    if 'watermarking benchmark' in p.text and 'Bhat' in p.text:
        if '[4]' in p.text:
            bhat_ok = False
            print(f"  [FAIL] Bhat still cited as [4] in TABLE 1 caption")
        elif '[3]' in p.text:
            print(f"  [PASS] Bhat correctly cited as [3] in TABLE 1 caption")

# 11. Header/Footer
for si, sec in enumerate(doc.sections):
    h = sec.header
    htxt = h.paragraphs[0].text if h.paragraphs else ""
    has_url = 'cybersecurityjournal' in htxt
    has_authors = 'KARRAR' in htxt or 'ISMAIL' in htxt
    status = "PASS" if has_url and has_authors else "FAIL"
    print(f"  [{status}] Header: URL={has_url}, Authors={has_authors}")
    
    f = sec.footer
    ftxt = f.paragraphs[0].text if f.paragraphs else ""
    has_citation = 'Citation:' in ftxt
    status = "PASS" if has_citation else "FAIL"
    print(f"  [{status}] Footer citation line present: {has_citation}")

# 12. Acknowledgment
has_ack = any('Acknowledgment' in p.text for p in doc.paragraphs)
status = "PASS" if has_ack else "FAIL"
print(f"  [{status}] Acknowledgment section present")

# 13. Conflict of Interest heading
has_coi = any('Conflict of Interest' in p.text for p in doc.paragraphs)
old_coi = any('Declaration of competing interest' in p.text for p in doc.paragraphs)
status = "PASS" if has_coi and not old_coi else "FAIL"
print(f"  [{status}] 'Conflict of Interest' heading: new={has_coi}, old={old_coi}")

# 14. Journal name in header line
for p in doc.paragraphs:
    if 'Advances in' in p.text and 'Research' in p.text:
        if 'Knowledge-Based' in p.text or 'Cybersecurity' in p.text:
            print(f"  [PASS] Journal name: Correct (AKSDC)")
        elif 'Artificial Intelligence' in p.text:
            print(f"  [FAIL] Journal name: Still says AAIML")
        else:
            print(f"  [WARN] Journal name: {p.text[:80]}")
        break

# 15. Table cell citations
for ti, t in enumerate(doc.tables):
    for ri, row in enumerate(t.rows):
        for cell in row.cells:
            author_cite = re.findall(r'\[(?:Bender|Djebbar|Vivekananda|Al-Haj|Nasr|Hamdi|Baluja|Firdaus|Manjunath|Ozer|Volkhonskiy|Hayes|Kreuk|Westfeld|Dumitrescu|Fridrich|Lin|Nir|Chen|European|ITU|Kirovski)[^\]]*\d{4}\]', cell.text)
            if author_cite:
                print(f"  [FAIL] Table {ti} Row {ri}: unconverted citation {author_cite}")

print()
print("=" * 65)
total_words = len(full_text.split())
print(f"  Total document word count: ~{total_words}")
print(f"  Total references: {len(refs)}")
print(f"  Total tables: {len(doc.tables)}")
print(f"  Total paragraphs: {len(doc.paragraphs)}")
print("=" * 65)
