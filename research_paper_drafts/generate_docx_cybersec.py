"""
Generate CyberSec_DWT_SVD_Research_Paper.docx
Formatted for: Advances in Knowledge-Based Systems, Data Science, and Cybersecurity
Template: AAIML sample.pdf style
"""
import re
import os
from docx import Document
from docx.shared import Pt, Inches, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn

BASE = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts"

# ── Citation mapping: Author-Year → numbered (order of first appearance) ──
CITE_ORDER = [
    "Bender 1996",    # [1]
    "Djebbar 2012",   # [2]
    "Kirovski 2003",  # [3]
    "Bhat 2010",      # [4]
    "Al-Haj 2010",    # [5]
    "Nasr 2024",      # [6]
    "Hamdi 2025",     # [7]
    "Baluja 2019",    # [8]
    "Firdaus 2025",   # [9]
    "Manjunath 2022", # [10]
    "Nir 2018",       # [11]
    "Chen 2001",      # [12]
    "EBU 2008",       # [13]
    "Ozer 2005",      # [14]
    "Volkhonskiy 2017", # [15]
    "Hayes 2017",     # [16]
    "Kreuk 2020",     # [17]
    "Westfeld 2000",  # [18]
    "Dumitrescu 2003",# [19]
    "Fridrich 2012",  # [20]
    "Lin 2019",       # [21]
    "ITU 2001",       # [22]
    "Westfeld 2001",  # [23]
]

CITE_MAP = {name: str(i+1) for i, name in enumerate(CITE_ORDER)}

# ── Vancouver-style references ──
REFERENCES = [
    '[1] Bender W, Gruhl D, Morimoto N, Lu A. Techniques for Data Hiding. IBM Systems Journal. 1996;35(3.4):313-336.',
    '[2] Djebbar F, Ayad B, Abed-Meraim K, Hamam H. Comparative Study of Digital Audio Steganography Techniques. EURASIP Journal on Audio, Speech, and Music Processing. 2012;2012:25.',
    '[3] Kirovski D, Malvar HS. Spread-Spectrum Watermarking of Audio Signals. IEEE Transactions on Signal Processing. 2003;51(4):1020-1033.',
    '[4] Vivekananda Bhat K, Sengupta I, Das A. An Adaptive Audio Watermarking Based on the Singular Value Decomposition in the Wavelet Domain. Digital Signal Processing. 2010;20(6):1547-1558.',
    '[5] Al-Haj A, Mohammad A. Digital Audio Watermarking Based on the Discrete Wavelets Transform and Singular Value Decomposition. European Journal of Scientific Research. 2010;39(1):6-21.',
    '[6] Nasr MA, El-Shafai W, El-Rabaie ESM, El-Fishawy AS, El-Hoseny HM, Abd El-Samie FE, Abdel-Salam N. A Robust Audio Steganography Technique Based on Image Encryption Using Different Chaotic Maps. Scientific Reports. 2024;14:22054.',
    '[7] Hamdi AA, Eyssa AA, Abdalla MI, ElAffendi M, AlQahtani AAS, Ateya AA, Elsayed RA. Improving Audio Steganography Transmission over Various Wireless Channels. Journal of Sensor and Actuator Networks. 2025;14(6):106.',
    '[8] Baluja S. Hiding Images within Images. IEEE Transactions on Pattern Analysis and Machine Intelligence. 2019;42(7):1685-1697.',
    '[9] Firdaus DT, Croix NJD, Ahmad T, Mukanyiligira D, Sibomana L. Steganographic Model to Conceal the Secret Data in Audio Files Utilizing a Fourfold Paradigm: Interpolation, Multi-Layering, Optimized Sample Space, and Smoothing. Journal of Safety Science and Resilience. 2025;6(2):138-149.',
    '[10] Manjunath K, Ramaiah GN, GiriPrasad MN. Backward Movement Oriented Shark Smell Optimization-Based Audio Steganography Using Encryption and Compression Strategies. Digital Signal Processing. 2022;120:103265.',
    '[11] Nir Y, Langley A. ChaCha20 and Poly1305 for IETF Protocols. RFC 8439. 2018.',
    '[12] Chen B, Wornell GW. Quantization Index Modulation. IEEE Transactions on Information Theory. 2001;47(4):1423-1443.',
    '[13] European Broadcasting Union. EBU SQAM -- Sound Quality Assessment Material. EBU Technical Report 3253. 2008.',
    '[14] Ozer H, Sankur B, Memon N. An SVD-Based Audio Watermarking Technique. Proceedings of the 7th Workshop on Multimedia and Security. 2005:51-56.',
    '[15] Volkhonskiy D, Borisenko B, Burnaev E. Generative Adversarial Networks for Image Steganography. ICLR 2017. 2017.',
    '[16] Hayes J, Danezis G. Generating Steganographic Images via Adversarial Training. Advances in Neural Information Processing Systems. 2017;30.',
    '[17] Kreuk F, Adi Y, Raj B, Singh R, Keshet J. Hide and Speak: Towards Deep Neural Networks for Speech Steganography. Interspeech 2020. 2020:4656-4660.',
    '[18] Westfeld A, Pfitzmann A. Attacks on Steganographic Systems. Information Hiding, IH\'99, LNCS 1768. 2000:61-76.',
    '[19] Dumitrescu S, Wu X, Wang Z. Detection of LSB Steganography via Sample Pair Analysis. IEEE Transactions on Signal Processing. 2003;51(7):1995-2007.',
    '[20] Fridrich J, Kodovsky J. Rich Models for Steganalysis of Digital Images. IEEE Transactions on Information Forensics and Security. 2012;7(3):868-882.',
    '[21] Lin Y, Wang R, Yan D, Dong L, Zhang X. Audio Steganalysis with Improved Convolutional Neural Network. Proceedings of the 7th ACM Workshop on Information Hiding and Multimedia Security. 2019:210-215.',
    '[22] International Telecommunication Union. ITU-R BS.1387-1: Method for Objective Measurements of Perceived Audio Quality (PEAQ). 2001.',
    '[23] Westfeld A. F5 -- A Steganographic Algorithm: High Capacity Despite Better Steganalysis. Information Hiding, LNCS 2137. 2001:289-302.',
]

def convert_citations(text):
    """Convert [Author Year] and [Author Year, Author Year] to [N] and [N,N]."""
    # First handle multi-citation brackets like [Bender 1996, Djebbar 2012]
    def multi_replacer(m):
        inner = m.group(1)
        parts = [p.strip() for p in inner.split(',')]
        # Check if all parts are known citations
        # Handle cases like "Volkhonskiy 2017, Hayes 2017" or "Bhat 2010, Al-Haj 2010"
        nums = []
        i = 0
        while i < len(parts):
            # Try combining current with next (for names like "Al-Haj 2010")
            found = False
            if i + 1 < len(parts):
                combo = parts[i] + ', ' + parts[i+1]
                # Not needed since we split by ', ' inside brackets
                pass
            # Check direct match
            if parts[i] in CITE_MAP:
                nums.append(int(CITE_MAP[parts[i]]))
                found = True
            else:
                # Try to see if this part combined with a year from next makes a citation
                # e.g. if split went wrong
                return m.group(0)  # bail out, not a citation
            i += 1
        if nums:
            nums.sort()
            return '[' + format_citation_range(nums) + ']'
        return m.group(0)

    # Replace known single citations first
    for name, num in sorted(CITE_MAP.items(), key=lambda x: -len(x[0])):
        # Handle [Name Year] standalone
        text = text.replace(f'[{name}]', f'[{num}]')

    # Handle multi-citations in brackets like [Bender 1996, Djebbar 2012]
    # Find patterns like [... , ...] where contents match citation keys
    def bracket_replacer(m):
        inner = m.group(1)
        parts = [p.strip() for p in inner.split(', ')]
        nums = []
        for p in parts:
            if p in CITE_MAP:
                nums.append(int(CITE_MAP[p]))
            else:
                return m.group(0)
        nums.sort()
        return '[' + format_citation_range(nums) + ']'

    text = re.sub(r'\[([^\[\]]+)\]', bracket_replacer, text)

    # Also handle inline mentions like "Bender et al. [1]" - keep as is since already numbered
    # Handle "Author et al. [Name Year]" patterns
    for name, num in CITE_MAP.items():
        # Patterns like "Nasr et al. (2024) [6]" -> already handled
        pass

    return text

def format_citation_range(nums):
    """Format [1,2,3,5] as '1-3,5'."""
    if not nums:
        return ''
    nums = sorted(set(nums))
    ranges = []
    start = nums[0]
    prev = nums[0]
    for n in nums[1:]:
        if n == prev + 1:
            prev = n
        else:
            if start == prev:
                ranges.append(str(start))
            elif prev == start + 1:
                ranges.append(f'{start},{prev}')
            else:
                ranges.append(f'{start}-{prev}')
            start = n
            prev = n
    if start == prev:
        ranges.append(str(start))
    elif prev == start + 1:
        ranges.append(f'{start},{prev}')
    else:
        ranges.append(f'{start}-{prev}')
    return ','.join(ranges)

def convert_figure_table(text):
    """Convert Figure X -> FIGURE X and Table X -> TABLE X."""
    text = re.sub(r'\bFigure\s+(\d+)', r'FIGURE \1', text)
    text = re.sub(r'\bTable\s+(\d+)', r'TABLE \1', text)
    return text

def set_font(run, name='Times New Roman', size=10, bold=False, italic=False, color=None):
    run.font.name = name
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    if color:
        run.font.color.rgb = color

def add_para(doc, text, size=10, bold=False, italic=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY,
             space_before=0, space_after=6, first_indent=None, color=None):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    if first_indent:
        p.paragraph_format.first_line_indent = Cm(first_indent)
    run = p.add_run(text)
    set_font(run, size=size, bold=bold, italic=italic, color=color)
    return p

def add_heading_styled(doc, text, level=1):
    """Add a section heading matching AAIML style."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run(text)
    set_font(run, size=11 if level == 1 else 10, bold=True)
    return p

def add_figure(doc, img_path, caption_text, width=Inches(5.5)):
    """Add a centered figure with AAIML-style caption."""
    if os.path.exists(img_path):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        run.add_picture(img_path, width=width)

    # Caption below, bold label, TNR 10, center
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_after = Pt(8)
    # Parse "FIGURE N:" from caption
    m = re.match(r'(FIGURE\s+\d+):\s*(.*)', caption_text, re.DOTALL)
    if m:
        r1 = cap.add_run(m.group(1) + ': ')
        set_font(r1, size=10, bold=True)
        r2 = cap.add_run(m.group(2))
        set_font(r2, size=10)
    else:
        r = cap.add_run(caption_text)
        set_font(r, size=10)

def build_document():
    doc = Document()

    # ── Page setup ──
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(2.54)
    section.right_margin = Cm(2.54)

    # Set default font
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(10)

    # ── Header line ──
    add_para(doc, 'Advances in Knowledge-Based Systems, Data Science, and Cybersecurity; Research',
             size=9, italic=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=2)

    # ── Title ──
    add_para(doc, 'A Dual-Mode Audio Steganography Framework Combining DWT-SVD and Adaptive LSB with Cryptographic Permutation',
             size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=12, space_after=8)

    # ── Authors ──
    add_para(doc, 'Karrar H. Ismail', size=11, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=0)
    add_para(doc, 'KARRAR.H.ISMAIL@UOMUSTANSIRIYAH.EDU.IQ', size=9,
             align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2,
             color=RGBColor(0x00, 0x00, 0x8B))
    add_para(doc, 'Computer Engineering Department, College of Engineering,\nMustansiriyah University, Baghdad, Iraq.',
             size=9, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=6)

    add_para(doc, 'Haider I. Shahadi', size=11, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=0)
    add_para(doc, 'HAIDER.SHAHADI@UOMUSTANSIRIYAH.EDU.IQ', size=9,
             align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2,
             color=RGBColor(0x00, 0x00, 0x8B))
    add_para(doc, 'Computer Engineering Department, College of Engineering,\nMustansiriyah University, Baghdad, Iraq.',
             size=9, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=8)

    # ── Corresponding author ──
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run('Corresponding Author: Karrar H. Ismail.')
    set_font(r, size=9, bold=True)

    # ── Copyright ──
    add_para(doc,
        'Copyright © 2026 Karrar H. Ismail and Haider I. Shahadi. This is an open access article distributed under the Creative Commons Attribution License, which permits unrestricted use, distribution, and reproduction in any medium, provided the original work is properly cited.',
        size=8, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=10)

    # ══════════════════════════════════════════════════════════
    # ── ABSTRACT ──
    # ══════════════════════════════════════════════════════════
    add_heading_styled(doc, 'Abstract')
    abstract = (
        "Balancing payload capacity and signal resilience remains a core problem in audio steganography. "
        "Most existing frameworks optimize one metric while sacrificing the other. Time-domain approaches such as "
        "least significant bit (LSB) substitution offer large embedding capacity but break under lossy compression. "
        "Frequency-domain methods, in particular those combining Discrete Wavelet Transform with Singular Value "
        "Decomposition (DWT-SVD), tolerate severe acoustic degradation but are limited to small payloads. We present "
        "a payload-adaptive Dual-Mode architecture that routes data according to bandwidth requirements. The system "
        "embeds metadata in the resilient DWT-SVD pipeline through Quantization Index Modulation (QIM), protected by "
        "a shortened Reed-Solomon RS(100, 50) code. Large multimedia payloads go to an energy-adaptive Stereo LSB engine "
        "that uses a three-tier MSB-thresholded allocation strategy to suppress quantization noise in silent regions. "
        "A 256-bit ChaCha20 stream cipher globally permutes embedding coordinates to resist structural steganalysis. "
        "Evaluation on the 70-track EBU SQAM corpus (44.1 kHz, 16-bit PCM, stereo) shows DWT-SVD mode embedding "
        "1.25 KiB at a signal-to-noise ratio (SNR) above 65 dB, while the LSB engine delivers 162.3 kbps (594.3 KiB "
        "capacity) at 94.9 dB SNR. Advanced PEAQ analysis indicates near-perfect transparency. Mean Objective "
        "Difference Grades were -0.05 (DWT-SVD) and -0.2 (LSB). Steganalysis using Sample Pair Analysis, chi-square "
        "testing, and a CNN classifier could not reliably distinguish stego-audio from clean covers. Under MP3-128 kbps "
        "compression and 15 dB Additive White Gaussian Noise (AWGN), the DWT-SVD pipeline maintained a 0% Bit Error Rate."
    )
    add_para(doc, abstract, size=10)

    # ── Keywords ──
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(10)
    r1 = p.add_run('Keywords: ')
    set_font(r1, size=10, bold=True)
    r2 = p.add_run('ADAPTIVE LSB, AUDIO STEGANOGRAPHY, CHACHA20, DWT-SVD, QUANTIZATION INDEX MODULATION.')
    set_font(r2, size=10)

    # ══════════════════════════════════════════════════════════
    # ── BODY TEXT ──
    # ══════════════════════════════════════════════════════════
    # Read the full paper text from the markdown
    with open(os.path.join(BASE, 'v42_revised.md'), 'r', encoding='utf-8') as f:
        raw = f.read()

    # Extract body sections (skip title, abstract, keywords, and references)
    # Body starts at "1. Introduction" and ends before "References"
    body_match = re.search(r'^(1\. Introduction.*?)(?=^References)', raw, re.MULTILINE | re.DOTALL)
    if not body_match:
        print("ERROR: Could not extract body text!")
        return
    body = body_match.group(1)

    # Apply conversions
    body = convert_citations(body)
    body = convert_figure_table(body)

    # ── Figures to embed ──
    FIGURES = {
        'FIGURE 1': os.path.join(BASE, 'fig1_transmitter.png'),
        'FIGURE 2': os.path.join(BASE, 'fig2_receiver.png'),
        'FIGURE 3': os.path.join(BASE, 'fig3_routing_flowchart.png'),
        'FIGURE 4': os.path.join(BASE, 'fig4_snr_distribution.png'),
        'FIGURE 5': os.path.join(BASE, 'fig5_cnn_ablation.png'),
        'FIGURE 6': os.path.join(BASE, 'fig6_snr_comparison.png'),
        'FIGURE 7': os.path.join(BASE, 'fig7_spectrogram_comparison.png'),
    }

    # Split body into paragraphs and process
    paragraphs = body.split('\n')
    i = 0
    while i < len(paragraphs):
        line = paragraphs[i].strip()
        if not line:
            i += 1
            continue

        # Section headings
        if re.match(r'^\d+\.\s+\w', line) and not re.match(r'^\d+\.\d+', line):
            # Main section heading: "1. Introduction" -> "1. INTRODUCTION"
            parts = line.split(' ', 1)
            if len(parts) == 2:
                heading_text = parts[0] + ' ' + parts[1].upper()
            else:
                heading_text = line.upper()
            add_heading_styled(doc, heading_text, level=1)
            i += 1
            continue

        if re.match(r'^\d+\.\d+\.?\d*\s+\w', line):
            # Subsection heading
            add_heading_styled(doc, line, level=2)
            i += 1
            continue

        # Figure captions (lines starting with "FIGURE N:")
        if re.match(r'^FIGURE\s+\d+:', line):
            fig_num = re.match(r'(FIGURE\s+\d+)', line).group(1)
            caption = line
            if fig_num in FIGURES:
                add_figure(doc, FIGURES[fig_num], caption)
            else:
                add_figure(doc, '', caption)
            i += 1
            continue

        # Table captions (lines starting with "TABLE N:")
        if re.match(r'^TABLE\s+\d+:', line):
            # Table caption above table, bold, center
            cap = doc.add_paragraph()
            cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            cap.paragraph_format.space_before = Pt(8)
            cap.paragraph_format.space_after = Pt(4)
            m = re.match(r'(TABLE\s+\d+):\s*(.*)', line)
            if m:
                r1 = cap.add_run(m.group(1) + ': ')
                set_font(r1, size=10, bold=True)
                r2 = cap.add_run(m.group(2))
                set_font(r2, size=10)
            i += 1
            continue

        # Algorithm block
        if line.startswith('Algorithm ') or line.startswith('------'):
            # Render as code-style block
            if line.startswith('Algorithm'):
                add_para(doc, line, size=10, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=8)
            i += 1
            continue

        # Numbered list items (contributions)
        if re.match(r'^\d+\.\s+[A-Z]', line) and len(line) > 50:
            add_para(doc, line, size=10, first_indent=0.5)
            i += 1
            continue

        # Parenthesized limitation items
        if re.match(r'^\(\d+\)\s', line):
            add_para(doc, line, size=10, first_indent=0.5)
            i += 1
            continue

        # Code/pseudo-code lines (from Algorithm 1)
        if re.match(r'^\s*\d+:', line) or line.startswith('Input:') or line.startswith('Output:') or line.startswith('//'):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.left_indent = Cm(1.0)
            p.paragraph_format.space_after = Pt(1)
            r = p.add_run(line)
            set_font(r, name='Courier New', size=8)
            i += 1
            continue

        # Regular paragraph
        add_para(doc, line, size=10)
        i += 1

    # ══════════════════════════════════════════════════════════
    # ── CONFLICT OF INTEREST ──
    # ══════════════════════════════════════════════════════════
    add_heading_styled(doc, 'CONFLICT OF INTEREST', level=1)
    add_para(doc, 'The authors declare no conflict of interest.')

    # ══════════════════════════════════════════════════════════
    # ── ACKNOWLEDGMENT ──
    # ══════════════════════════════════════════════════════════
    add_heading_styled(doc, 'ACKNOWLEDGMENT', level=1)
    add_para(doc,
        'The authors would like to thank the Computer Engineering Department, College of Engineering, '
        'Mustansiriyah University (www.uomustansiriyah.edu.iq), Baghdad, Iraq, for supporting this work.')

    # ══════════════════════════════════════════════════════════
    # ── REFERENCES ──
    # ══════════════════════════════════════════════════════════
    add_heading_styled(doc, 'REFERENCES', level=1)
    for ref in REFERENCES:
        add_para(doc, ref, size=9, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=3)

    # ── Save ──
    out_path = os.path.join(BASE, 'CyberSec_DWT_SVD_Research_Paper.docx')
    doc.save(out_path)
    print(f"Saved to {out_path}")

    # ── Quick stats ──
    word_count = 0
    d2 = Document(out_path)
    for p in d2.paragraphs:
        word_count += len(p.text.split())
    print(f"Approximate word count: {word_count}")

if __name__ == '__main__':
    build_document()
