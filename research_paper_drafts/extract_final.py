import docx

doc = docx.Document(r'c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\AAIML_DWT_SVD_Research_Paper_Final_v2.docx')

with open(r'c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\final_v2_full_dump.txt', 'w', encoding='utf-8') as f:
    for i, p in enumerate(doc.paragraphs):
        f.write(f'[{i}] {p.text}\n')
    f.write('\n=== TABLES ===\n')
    for ti, t in enumerate(doc.tables):
        f.write(f'\n--- Table {ti} ---\n')
        for ri, row in enumerate(t.rows):
            cells = []
            for cell in row.cells:
                cells.append(cell.text.strip().replace('\n', ' '))
            f.write('Row {}: {}\n'.format(ri, ' | '.join(cells)))

print('Done')
