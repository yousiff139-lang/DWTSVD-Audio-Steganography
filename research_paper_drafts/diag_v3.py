import docx, re
doc = docx.Document(r'c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\AAIML_DWT_SVD_Research_Paper_v3.docx')

# Check abstract word count precisely
for p in doc.paragraphs:
    if p.text.startswith('Getting more data'):
        words = p.text.split()
        print(f'Abstract words: {len(words)}')
        # Show sentences
        sentences = re.split(r'(?<=[.!?])\s+', p.text)
        for j, s in enumerate(sentences):
            wc = len(s.split())
            print(f'  S{j+1} ({wc}w): {s[:100]}')
        break

print()

# Check which refs failed Vancouver regex
ref_start = -1
for i, p in enumerate(doc.paragraphs):
    if p.text.strip() == 'References':
        ref_start = i
        break

print("=== REFERENCES CHECK ===")
for i in range(ref_start+1, len(doc.paragraphs)):
    p = doc.paragraphs[i]
    txt = p.text.strip()
    if re.match(r'\[\d+\]', txt):
        if not re.match(r'\[\d+\]\s+\w+.*\.\s+\d{4}[;:]', txt):
            print(f'NON-VANC: {txt[:150]}')
        else:
            m = re.match(r'\[(\d+)\]', txt)
            print(f'  OK [{m.group(1)}]')

print()
print("=== HEADERS/FOOTERS ===")
for si, section in enumerate(doc.sections):
    h = section.header
    htxt = h.paragraphs[0].text[:120] if h.paragraphs else "(empty)"
    print(f'Header {si}: {htxt}')
    f = section.footer  
    ftxt = f.paragraphs[0].text[:120] if f.paragraphs else "(empty)"
    print(f'Footer {si}: {ftxt}')
