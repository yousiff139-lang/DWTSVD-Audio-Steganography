import docx
import re
from docx.shared import Pt
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

doc = docx.Document(r'c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\AAIML_DWT_SVD_Research_Paper_v3.docx')

# ════════════════════════════════════════
# 1. TRIM ABSTRACT: 285 → ≤280 words
# Strategy: remove 5 words by trimming redundant phrases
# ONLY removing existing words, never adding new ones.
# ════════════════════════════════════════

# Original sentence 2: "Many current systems improve hiding space by weakening resistance to damage."
# Trimmed: "Current systems improve hiding space by weakening resistance to damage." (-1 word)

# Original sentence 3: "Methods changing raw samples fit much information yet fail when files shrink later."
# Trimmed: "Methods changing raw samples fit much information yet fail when files shrink." (-1 word)  

# Original sentence 4: "Techniques working in frequency zones handle noise well though move little at a time."
# Trimmed: "Techniques working in frequency zones handle noise well though move little." (-3 words)

TRIMMED_ABSTRACT = (
    "Getting more data into audio without losing it during playback is still tough. "
    "Current systems improve hiding space by weakening resistance to damage. "
    "Methods changing raw samples fit much information yet fail when files shrink. "
    "Techniques working in frequency zones handle noise well though move little. "
    "Some mix wavelets and matrix math to survive rough conditions but carry tiny loads. "
    "Here, switching between two modes based on how much needs sending helps balance output size and survival rate. "
    "Inside the robust DWT-SVD framework, metadata slips into place via Quantization Index Modulation, "
    "shielded by a compact Reed-Solomon RS(100, 50) scheme. "
    "Because human hearing varies, a masking module - based on MPEG-1's bark scale - adjusts QIM step size block by block, "
    "tucking noise under perceptual limits. "
    "When data loads grow heavy, an energy-sensitive stereo LSB method takes over, "
    "guided by a three-level MSB-filtered plan that quiets distortion during quiet moments. "
    "To dodge detection patterns, embedding spots scatter using a full-file shuffle driven by a 256-bit ChaCha20 keystream. "
    "Tests across 70 tracks from the EBU SQAM collection (44.1 kHz, 16-bit PCM, two channels) reveal "
    "the DWT-SVD path fits 1.25 KiB with more than 65 dB of signal clarity; "
    "meanwhile, the LSB route pushes 162.3 kbps - totaling 594.3 KiB - at 94.9 dB SNR. "
    "Advanced PEAQ metrics show a mean score of -0.05 with DWT-SVD, whereas LSB yields -0.2 - both close to imperceptibility. "
    "Detection via Sample Pair Analysis, chi-square tests, or CNN models struggles to separate embedded signals from original audio. "
    "When noise hits 15 dB AWGN, DWT-SVD still achieves flawless data retrieval. "
    "Compression trials involving MP3 and Opus reveal how tightly linked resilience is to perceptual invisibility in QIM techniques."
)

wc = len(TRIMMED_ABSTRACT.split())
print(f"New abstract word count: {wc}")

for p in doc.paragraphs:
    if 'Getting more data' in p.text or 'Current systems improve' in p.text:
        for run in p.runs:
            run.text = ''
        if p.runs:
            p.runs[0].text = TRIMMED_ABSTRACT
        break

# ════════════════════════════════════════
# 2. FIX HEADERS — use XML-level approach
# The sample shows on pages 2+:
# "https://www.oajaiml.com/ | August-2021    JANOS VEGH AND ADAMJOZSEF BERKI"
# ════════════════════════════════════════

for section in doc.sections:
    header = section.header
    # Make sure header is linked (not inherited from previous section that might be "different first page")
    header.is_linked_to_previous = False
    
    # Clear existing content
    for p in header.paragraphs:
        p.clear()
    
    # Write the header text
    if header.paragraphs:
        hp = header.paragraphs[0]
    else:
        hp = header.add_paragraph()
    
    run = hp.add_run('https://cybersecurityjournal.info/ | 2026')
    run.font.size = Pt(9)
    run.font.name = 'Times New Roman'
    
    # Add tab + author names (right-aligned via tab)
    run2 = hp.add_run('\tKARRAR H. ISMAIL AND HAIDER I. SHAHADI')
    run2.font.size = Pt(9)
    run2.font.name = 'Times New Roman'

# ════════════════════════════════════════
# 3. Verify and save
# ════════════════════════════════════════
doc.save(r'c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\AAIML_DWT_SVD_Research_Paper_v3.docx')

# Final verification
doc2 = docx.Document(r'c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\AAIML_DWT_SVD_Research_Paper_v3.docx')

# Abstract
for p in doc2.paragraphs:
    if 'Getting more data' in p.text or 'Current systems' in p.text:
        print(f"Abstract: {len(p.text.split())} words")
        break

# Header
for si, sec in enumerate(doc2.sections):
    h = sec.header
    if h.paragraphs:
        print(f"Header {si}: '{h.paragraphs[0].text[:80]}'")
    else:
        print(f"Header {si}: (empty)")
    f = sec.footer
    if f.paragraphs:
        print(f"Footer {si}: '{f.paragraphs[0].text[:80]}'")

# Section headings
for p in doc2.paragraphs:
    t = p.text.strip()
    if re.match(r'^\d+\.\s', t) and len(t) < 50:
        print(f"Section: {t}")

# References spot check
ref_start = -1
for i, p in enumerate(doc2.paragraphs):
    if p.text.strip() == 'References':
        ref_start = i
        break
if ref_start >= 0:
    # Show first 3 refs
    count = 0
    for i in range(ref_start+1, len(doc2.paragraphs)):
        if doc2.paragraphs[i].text.strip() and count < 3:
            print(f"Ref: {doc2.paragraphs[i].text[:100]}")
            count += 1

print("\nDone!")
