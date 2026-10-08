import subprocess
import sys

# Try pdfplumber first, then PyPDF2
try:
    import pdfplumber
    with pdfplumber.open(r'c:\Users\global-pc\Downloads\DWTSVD.Proj\sample.pdf') as pdf:
        with open(r'c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\sample_extracted.txt', 'w', encoding='utf-8') as f:
            for i, page in enumerate(pdf.pages):
                f.write(f'\n=== PAGE {i+1} ===\n')
                text = page.extract_text()
                if text:
                    f.write(text)
                f.write('\n')
    print('Extracted with pdfplumber')
except ImportError:
    try:
        from PyPDF2 import PdfReader
        reader = PdfReader(r'c:\Users\global-pc\Downloads\DWTSVD.Proj\sample.pdf')
        with open(r'c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\sample_extracted.txt', 'w', encoding='utf-8') as f:
            for i, page in enumerate(reader.pages):
                f.write(f'\n=== PAGE {i+1} ===\n')
                text = page.extract_text()
                if text:
                    f.write(text)
                f.write('\n')
        print('Extracted with PyPDF2')
    except ImportError:
        print('Neither pdfplumber nor PyPDF2 found. Trying pymupdf...')
        import fitz
        doc = fitz.open(r'c:\Users\global-pc\Downloads\DWTSVD.Proj\sample.pdf')
        with open(r'c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\sample_extracted.txt', 'w', encoding='utf-8') as f:
            for i, page in enumerate(doc):
                f.write(f'\n=== PAGE {i+1} ===\n')
                f.write(page.get_text())
                f.write('\n')
        print('Extracted with pymupdf')
