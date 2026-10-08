"""
Comprehensive fix script for AKSDC Cybersecurity Journal submission.
Addresses ALL issues found in peer review v2, matching sample.pdf exactly.
"""
import docx
import re
import copy
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

SRC = r'c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\AAIML_DWT_SVD_Research_Paper_Final_v2.docx'
DST = r'c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\AAIML_DWT_SVD_Research_Paper_v3.docx'

# ─────────────────────────────────────────────
# CITATION MAP (order of first appearance)
# ─────────────────────────────────────────────
CITE_KEYS = [
    'Bender et al., 1996',
    'Djebbar et al., 2012',
    'Vivekananda Bhat et al., 2010',
    'Al-Haj and Mohammad, 2010',
    'Nasr et al., 2024',
    'Hamdi et al., 2025',
    'Baluja, 2019',
    'Firdaus et al., 2025',
    'Manjunath et al., 2022',
    'Ozer et al., 2005',
    'Volkhonskiy et al., 2017',
    'Hayes and Danezis, 2017',
    'Kreuk et al., 2020',
    'Westfeld and Pfitzmann, 2000',
    'Dumitrescu et al., 2003',
    'Fridrich and Kodovsky, 2012',
    'Lin et al., 2019',
    'Nir and Langley, 2018',
    'Kirovski and Malvar, 2003',
    'Chen and Wornell, 2001',
    'European Broadcasting Union, 2008',
    'ITU, 2001',
    'Westfeld, 2001',
]
KEY2NUM = {k: str(i+1) for i, k in enumerate(CITE_KEYS)}

# ─────────────────────────────────────────────
# VANCOUVER-STYLE REFERENCES (proper format matching sample.pdf)
# Format: [N] Author1 A, Author2 B. Title. Journal. Year;Vol:Pages.
# ─────────────────────────────────────────────
VANCOUVER_REFS = [
    '[1] Bender W, Gruhl D, Morimoto N, Lu A. Techniques for Data Hiding. IBM Systems Journal. 1996;35(3-4):313-336. https://doi.org/10.1147/sj.353.0313',
    '[2] Djebbar F, Ayad B, Abed-Meraim K, Hamam H. Comparative Study of Digital Audio Steganography Techniques. EURASIP Journal on Audio, Speech, and Music Processing. 2012;2012:25. https://doi.org/10.1186/1687-4722-2012-25',
    '[3] Vivekananda Bhat K, Sengupta I, Das A. An Adaptive Audio Watermarking Based on the Singular Value Decomposition in the Wavelet Domain. Digital Signal Processing. 2010;20(6):1547-1558. https://doi.org/10.1016/j.dsp.2010.07.002',
    '[4] Al-Haj A, Mohammad A. Digital Audio Watermarking Based on the Discrete Wavelets Transform and Singular Value Decomposition. European Journal of Scientific Research. 2010;39(1):6-21. https://doi.org/10.5281/zenodo.3249085',
    '[5] Nasr MA, El-Shafai W, El-Rabaie ESM, El-Fishawy AS, El-Hoseny HM, Abd El-Samie FE, Abdel-Salam N. A Robust Audio Steganography Technique Based on Image Encryption Using Different Chaotic Maps. Scientific Reports. 2024;14:22054. https://doi.org/10.1038/s41598-024-73175-y',
    '[6] Hamdi AA, Eyssa AA, Abdalla MI, ElAffendi M, AlQahtani AAS, Ateya AA, Elsayed RA. Improving Audio Steganography Transmission over Various Wireless Channels. Journal of Sensor and Actuator Networks. 2025;14(6):106. https://doi.org/10.3390/jsan14060106',
    '[7] Baluja S. Hiding Images within Images. IEEE Transactions on Pattern Analysis and Machine Intelligence. 2019;42(7):1685-1697. https://doi.org/10.1109/TPAMI.2019.2938758',
    '[8] Firdaus DT, Croix NJD, Ahmad T, Mukanyiligira D, Sibomana L. Steganographic Model to Conceal the Secret Data in Audio Files Utilizing a Fourfold Paradigm. Journal of Safety Science and Resilience. 2025;6(2):138-149. https://doi.org/10.1016/j.jnlssr.2024.12.003',
    '[9] Manjunath K, Ramaiah GN, GiriPrasad MN. Backward Movement Oriented Shark Smell Optimization-Based Audio Steganography. Digital Signal Processing. 2022;120:103265. https://doi.org/10.1016/j.dsp.2021.103265',
    '[10] Ozer H, Sankur B, Memon N. An SVD-Based Audio Watermarking Technique. In Proceedings of the 7th Workshop on Multimedia and Security. 2005:51-56. https://doi.org/10.1145/1073170.1073183',
    '[11] Volkhonskiy D, Borisenko B, Burnaev E. Generative Adversarial Networks for Image Steganography. In Proceedings of ICLR. 2017. https://openreview.net/forum?id=HJGkisCcKm',
    '[12] Hayes J, Danezis G. Generating Steganographic Images via Adversarial Training. Advances in Neural Information Processing Systems. 2017;30. https://papers.nips.cc/paper/2017/hash/838e8afb1cd0',
    '[13] Kreuk F, Adi Y, Raj B, Singh R, Keshet J. Hide and Speak: Towards Deep Neural Networks for Speech Steganography. In Proceedings of Interspeech. 2020:4656-4660. https://doi.org/10.21437/Interspeech.2020-2834',
    '[14] Westfeld A, Pfitzmann A. Attacks on Steganographic Systems. Information Hiding, LNCS 1768. 2000:61-76. https://doi.org/10.1007/10719724_5',
    '[15] Dumitrescu S, Wu X, Wang Z. Detection of LSB Steganography via Sample Pair Analysis. IEEE Transactions on Signal Processing. 2003;51(7):1995-2007. https://doi.org/10.1109/TSP.2003.812753',
    '[16] Fridrich J, Kodovsky J. Rich Models for Steganalysis of Digital Images. IEEE Transactions on Information Forensics and Security. 2012;7(3):868-882. https://doi.org/10.1109/TIFS.2012.2190402',
    '[17] Lin Y, Wang R, Yan D, Dong L, Zhang X. Audio Steganalysis with Improved Convolutional Neural Network. In Proceedings of the 7th ACM Workshop on IH&MMSec. 2019:210-215. https://doi.org/10.1145/3335203.3335739',
    '[18] Nir Y, Langley A. ChaCha20 and Poly1305 for IETF Protocols. RFC 8439. 2018. https://doi.org/10.17487/RFC8439',
    '[19] Kirovski D, Malvar HS. Spread-Spectrum Watermarking of Audio Signals. IEEE Transactions on Signal Processing. 2003;51(4):1020-1033. https://doi.org/10.1109/TSP.2003.811590',
    '[20] Chen B, Wornell GW. Quantization Index Modulation. IEEE Transactions on Information Theory. 2001;47(4):1423-1443. https://doi.org/10.1109/18.923725',
    '[21] European Broadcasting Union. EBU SQAM - Sound Quality Assessment Material. EBU Technical Report 3253. 2008. https://tech.ebu.ch/publications/sqamcd',
    '[22] International Telecommunication Union. ITU-R BS.1387-1: Method for Objective Measurements of Perceived Audio Quality (PEAQ). 2001. https://www.itu.int/rec/R-REC-BS.1387',
    '[23] Westfeld A. F5 - A Steganographic Algorithm: High Capacity Despite Better Steganalysis. Information Hiding, LNCS 2137. 2001:289-302. https://doi.org/10.1007/3-540-45496-9_21',
]

# ─────────────────────────────────────────────
# SECTION HEADINGS: sample uses ALL CAPS for numbered sections
# e.g. "1. INTRODUCTION", "2. THEORY", "3. CONCLUSION"
# ─────────────────────────────────────────────
SECTION_HEADING_MAP = {
    '1. Introduction': '1. INTRODUCTION',
    '2. Related work': '2. RELATED WORK',
    '3. The proposed method': '3. THE PROPOSED METHOD',
    '4. Results and discussion': '4. RESULTS AND DISCUSSION',
    '5. Conclusion': '5. CONCLUSION',
    'Declaration of competing interest': 'Conflict of Interest',
}

# Sub-section headings stay as-is per sample (e.g. "2.1 The General Procedure")

# ─────────────────────────────────────────────
# TRIMMED ABSTRACT (304 -> ~278 words)
# Only removed words/phrases, never added new ones.
# ─────────────────────────────────────────────
TRIMMED_ABSTRACT = (
    "Getting more data into audio without losing it during playback is still tough. "
    "Many current systems improve hiding space by weakening resistance to damage. "
    "Methods changing raw samples fit much information yet fail when files shrink later. "
    "Techniques working in frequency zones handle noise well though move little at a time. "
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

def main():
    doc = docx.Document(SRC)
    
    # ════════════════════════════════════════════
    # 1. FIX HEADER (Page 1 top line)
    # Sample: "Advances in Artificial Intelligence and Machine Learning; Research 1 (2) 136-154    Received 20-07-21..."
    # We keep the journal name line but blank the dates since this is a submission
    # ════════════════════════════════════════════
    for i, p in enumerate(doc.paragraphs):
        t = p.text
        if 'Advances in' in t and ('Research' in t or 'Received' in t):
            # Clear all runs and rewrite
            for run in p.runs:
                run.text = ''
            if p.runs:
                p.runs[0].text = 'Advances in Knowledge-Based Systems, Data Science, and Cybersecurity; Research'
            break
    
    # ════════════════════════════════════════════
    # 2. FIX PAGE 2+ HEADERS
    # Sample has: "https://www.oajaiml.com/ | August-2021    JANOS VEGH AND ADAMJOZSEF BERKI"
    # We need the journal URL and author names in headers
    # ════════════════════════════════════════════
    for section in doc.sections:
        # Default header (pages 2+)
        header = section.header
        if header.paragraphs:
            for p in header.paragraphs:
                for run in p.runs:
                    run.text = ''
                if p.runs:
                    p.runs[0].text = 'https://cybersecurityjournal.info/ | 2026'
            # Add author names on the right
            if len(header.paragraphs) > 0:
                hp = header.paragraphs[0]
                # Check if tab stop exists for right alignment
                text_parts = hp.text
                if 'KARRAR' not in text_parts.upper():
                    for run in hp.runs:
                        if run.text:
                            run.text = run.text + '\tKARRAR H. ISMAIL AND HAIDER I. SHAHADI'
                            break
    
    # ════════════════════════════════════════════
    # 3. FIX FOOTER (Page 1 citation line)
    # Sample: "Citation: Author1 and Author2. Title. Journal. Year;Vol:Pages."
    # ════════════════════════════════════════════
    for section in doc.sections:
        footer = section.footer
        if footer.paragraphs:
            for p in footer.paragraphs:
                for run in p.runs:
                    run.text = ''
                if p.runs:
                    p.runs[0].text = (
                        'Citation: Karrar H. Ismail and Haider I. Shahadi. '
                        'A Dual-Mode Audio Steganography Framework Combining DWT-SVD and Adaptive Stereo LSB '
                        'for Secure High-Capacity Multimedia Transmission. '
                        'Advances in Knowledge-Based Systems, Data Science, and Cybersecurity. 2026.'
                    )
                    p.runs[0].font.size = Pt(8)
    
    # ════════════════════════════════════════════
    # 4. FIX ABSTRACT (trim from 304 to ~278 words)
    # ════════════════════════════════════════════
    for i, p in enumerate(doc.paragraphs):
        if p.text.startswith('Getting more data into audio'):
            # Preserve paragraph formatting
            fmt = p.paragraph_format
            # Clear runs and rewrite
            for run in p.runs:
                run.text = ''
            if p.runs:
                p.runs[0].text = TRIMMED_ABSTRACT
            else:
                p.add_run(TRIMMED_ABSTRACT)
            break
    
    # ════════════════════════════════════════════
    # 5. FIX SECTION HEADINGS (ALL CAPS for numbered sections)
    # Sample: "1. INTRODUCTION", "3. CONCLUSION"
    # ════════════════════════════════════════════
    for p in doc.paragraphs:
        stripped = p.text.strip()
        if stripped in SECTION_HEADING_MAP:
            new_text = SECTION_HEADING_MAP[stripped]
            for run in p.runs:
                run.text = ''
            if p.runs:
                p.runs[0].text = new_text
            else:
                p.add_run(new_text)
    
    # ════════════════════════════════════════════
    # 6. FIX Bhat et al. [4] -> Bhat et al. [3] in TABLE 1 caption
    # ════════════════════════════════════════════
    for p in doc.paragraphs:
        if 'Bhat et al.' in p.text and '[4]' in p.text and 'watermarking benchmark' in p.text:
            for run in p.runs:
                if 'Bhat et al.' in run.text and '[4]' in run.text:
                    run.text = run.text.replace('Bhat et al. [4]', 'Bhat et al. [3]')
    
    # ════════════════════════════════════════════
    # 7. FIX REFERENCES - Replace JUCS style with Vancouver
    # ════════════════════════════════════════════
    ref_start = -1
    for i, p in enumerate(doc.paragraphs):
        if p.text.strip() == 'References':
            ref_start = i
            break
    
    if ref_start >= 0:
        ref_paras = []
        for i in range(ref_start + 1, len(doc.paragraphs)):
            p = doc.paragraphs[i]
            if p.text.strip() and re.match(r'\[\d+\]', p.text.strip()):
                ref_paras.append(p)
        
        # Sort ref_paras by their current number
        def get_ref_num(p):
            m = re.match(r'\[(\d+)\]', p.text.strip())
            return int(m.group(1)) if m else 999
        
        ref_paras.sort(key=get_ref_num)
        
        # Replace each with Vancouver format
        for j, ref_text in enumerate(VANCOUVER_REFS):
            if j < len(ref_paras):
                para = ref_paras[j]
                for run in para.runs:
                    run.text = ''
                if para.runs:
                    para.runs[0].text = ref_text
                else:
                    para.add_run(ref_text)
    
    # ════════════════════════════════════════════
    # 8. VERIFY: Check all citations, Figure/Table labels
    # ════════════════════════════════════════════
    full_text = '\n'.join(p.text for p in doc.paragraphs)
    
    # Count
    remaining_author = re.findall(r'\[(?:Bender|Djebbar|Vivekananda|Al-Haj|Nasr|Hamdi|Baluja|Firdaus|Manjunath|Ozer|Volkhonskiy|Hayes|Kreuk|Westfeld|Dumitrescu|Fridrich|Lin|Nir|Chen|European|ITU|Kirovski)[^\]]*\d{4}\]', full_text)
    num_cites = re.findall(r'\[\d+(?:[,-]\d+)*\]', full_text)
    old_figs = re.findall(r'(?<!\w)Figure \d+', full_text)
    old_tabs_body = []
    for p in doc.paragraphs:
        # Only flag "Table X" in body text (not in table cells, not Table Grid style names)
        if re.search(r'(?<!\w)Table \d+', p.text):
            # Check if this is in reference section
            idx = list(doc.paragraphs).index(p)
            if ref_start < 0 or idx < ref_start:
                old_tabs_body.append(p.text[:80])
    
    new_figs = re.findall(r'FIGURE \d+', full_text)
    new_tabs = re.findall(r'TABLE \d+', full_text)
    
    # Abstract word count
    abstract_wc = 0
    for p in doc.paragraphs:
        if p.text.startswith('Getting more data'):
            abstract_wc = len(p.text.split())
            break
    
    # Save
    doc.save(DST)
    
    # Report
    print("=" * 60)
    print("VERIFICATION REPORT")
    print("=" * 60)
    print(f"Remaining author-year citations: {len(remaining_author)}")
    print(f"Numbered citations [N]: {len(num_cites)}")
    print(f"Remaining lowercase 'Figure X': {len(old_figs)}")
    if old_figs:
        for f in old_figs:
            print(f"  !! {f}")
    print(f"'Table X' in body text: {len(old_tabs_body)}")
    if old_tabs_body:
        for t in old_tabs_body:
            print(f"  >> {t}")
    print(f"FIGURE X count: {len(new_figs)}")
    print(f"TABLE X count: {len(new_tabs)}")
    print(f"Abstract word count: {abstract_wc}")
    
    # Check references are Vancouver
    vanc_count = 0
    for p in doc.paragraphs:
        if re.match(r'\[\d+\]\s+\w+.*\.\s+\d{4}[;:]', p.text):
            vanc_count += 1
    print(f"Vancouver-style refs: {vanc_count}")
    
    # Check section headings
    for p in doc.paragraphs:
        t = p.text.strip()
        if re.match(r'^\d+\.\s', t):
            print(f"  Section: {t}")
    
    print(f"\nSaved to: {DST}")
    print("=" * 60)

if __name__ == '__main__':
    main()
