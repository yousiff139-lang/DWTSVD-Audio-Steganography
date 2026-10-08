import fitz

pdf_path = "jucs_sample.pdf"
doc = fitz.open(pdf_path)

out_path = "jucs_sample_text.txt"
with open(out_path, "w", encoding="utf-8") as out:
    for i, page in enumerate(doc):
        out.write(f"\n--- PAGE {i+1} ---\n")
        out.write(page.get_text())

print(f"Extracted all pages to {out_path}")
