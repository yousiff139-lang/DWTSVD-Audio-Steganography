import win32com.client
import os
import sys

# Paths
base_dir = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts"
doc_in = os.path.join(base_dir, "J.UCS_Publishing_agreement_jucs_author.doc")
docx_out = os.path.join(base_dir, "J.UCS_Publishing_agreement_jucs_author.docx")

print("Step 1: Converting DOC to DOCX using Word COM...")
word = None
try:
    word = win32com.client.Dispatch("Word.Application")
    word.Visible = False
    doc = word.Documents.Open(os.path.abspath(doc_in))
    # FileFormat=16 is for wdFormatXMLDocument (.docx)
    doc.SaveAs2(os.path.abspath(docx_out), FileFormat=16)
    doc.Close()
    print("Conversion successful!")
except Exception as e:
    print(f"Error during conversion: {e}")
    if word:
        word.Quit()
    sys.exit(1)
finally:
    if word:
        word.Quit()

# Read and print paragraphs to find placeholders
print("\nStep 2: Inspecting paragraphs in the DOCX...")
from docx import Document
doc_obj = Document(docx_out)

for i, p in enumerate(doc_obj.paragraphs):
    text = p.text.strip()
    if text:
        print(f"P{i}: {text}")

# Also check tables (sometimes placeholders are inside tables!)
print("\nStep 3: Inspecting tables in the DOCX...")
for ti, table in enumerate(doc_obj.tables):
    print(f"Table {ti} (rows={len(table.rows)}, cols={len(table.columns)}):")
    for ri, row in enumerate(table.rows):
        row_text = [cell.text.strip() for cell in row.cells]
        print(f"  R{ri}: {row_text}")
