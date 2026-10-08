import fitz
doc = fitz.open(r'c:\Users\global-pc\Downloads\DWTSVD.Proj\sample.pdf')
page = doc[0]
blocks = page.get_text('dict')['blocks']
for b in blocks[:20]:
    if 'lines' in b:
        for l in b['lines']:
            text = "".join([s['text'] for s in l['spans']])
            print(f"x0: {l['bbox'][0]:.2f}, x1: {l['bbox'][2]:.2f} | {text.encode('ascii', 'replace').decode()}")
