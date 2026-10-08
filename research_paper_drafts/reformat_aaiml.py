import re
import os
import shutil
import docx
from docx.shared import Pt, Inches, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH

def set_font(run, name='Times New Roman', size=10, bold=False, italic=False, color=None):
    run.font.name = name
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    if color:
        run.font.color.rgb = color

def add_header_block(insert_before_p):
    # Header
    p = insert_before_p.insert_paragraph_before()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run('Advances in Artificial Intelligence and Machine Learning; Research 1 (2) 136-154')
    set_font(r, size=9)
    r2 = p.add_run('\t\tReceived 20-07-21; Accepted 05-08-21; Published 20-08-21')
    set_font(r2, size=9)

    p = insert_before_p.insert_paragraph_before()
    # empty line

    # Title
    p = insert_before_p.insert_paragraph_before()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(24)
    p.paragraph_format.space_after = Pt(24)
    r = p.add_run('A DUAL-MODE AUDIO STEGANOGRAPHY FRAMEWORK COMBINING DWT-SVD AND ADAPTIVE STEREO LSB FOR SECURE HIGH-CAPACITY MULTIMEDIA TRANSMISSION')
    set_font(r, size=14, bold=True)

    # Author 1
    p = insert_before_p.insert_paragraph_before()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run('Karrar H. Ismail\t\t\t\ten5023307@uomustansiriyah.edu.iq')
    set_font(r, size=11, bold=True)
    p = insert_before_p.insert_paragraph_before()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run('Computer Engineering Department, College of Engineering, Mustansiriyah University, 10052, Baghdad, Iraq.')
    set_font(r, size=10, italic=True)
    
    # Author 2
    p = insert_before_p.insert_paragraph_before()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(6)
    r = p.add_run('Haider I. Shahadi')
    set_font(r, size=11, bold=True)
    p = insert_before_p.insert_paragraph_before()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run('Department of Electrical and Electronic Engineering, College of Engineering, University of Kerbala, 56001, Karbala, Iraq.')
    set_font(r, size=10, italic=True)

    # Corresponding Author
    p = insert_before_p.insert_paragraph_before()
    p.paragraph_format.space_before = Pt(12)
    r = p.add_run('Corresponding Author: ')
    set_font(r, size=10, bold=True)
    r2 = p.add_run('Karrar H. Ismail.')
    set_font(r2, size=10)

    # Copyright
    p = insert_before_p.insert_paragraph_before()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(12)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r = p.add_run('Copyright © 2026 Karrar H. Ismail and Haider I. Shahadi. This is an open access article distributed under the Creative Commons Attribution License, which permits unrestricted use, distribution, and reproduction in any medium, provided the original work is properly cited.')
    set_font(r, size=10)

    # Abstract Header
    p = insert_before_p.insert_paragraph_before()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run('Abstract')
    set_font(r, size=12, bold=True)

    # Abstract Text
    p = insert_before_p.insert_paragraph_before()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.left_indent = Cm(1.0)
    p.paragraph_format.right_indent = Cm(1.0)
    abs_text = "Getting more data into audio without losing it during playback is still tough. Many current systems improve hiding space by weakening resistance to damage. Instead of boosting both, they pick just one. Methods changing raw samples fit much information yet fail when files shrink later. Techniques working in frequency zones handle noise well though move little at a time. Some mix wavelets and matrix math to survive rough conditions but carry tiny loads. Here, switching between two modes based on how much needs sending helps balance output size and survival rate. Inside the robust DWT-SVD framework, metadata slips into place via Quantization Index Modulation, shielded by a compact Reed-Solomon RS(100, 50) scheme. Because human hearing varies, a masking module - based on MPEG-1's bark scale - adjusts QIM step size block by block, tucking noise under perceptual limits. When data loads grow heavy, an energy-sensitive stereo LSB method takes over, guided by a three-level MSB-filtered plan that quiets distortion during quiet moments. To dodge detection patterns, embedding spots scatter using a full-file shuffle driven by a 256-bit ChaCha20 keystream. Tests across 70 tracks from the EBU SQAM collection (44.1 kHz, 16-bit PCM, two channels) reveal the DWT-SVD path fits 1.25 KiB with more than 65 dB of signal clarity; meanwhile, the LSB route pushes 162.3 kbps - totaling 594.3 KiB - at 94.9 dB SNR. Despite high clarity shown by advanced PEAQ metrics, subtle shifts appear across methods. A mean score of -0.05 emerges with DWT-SVD, whereas LSB yields -0.2 - both close to imperceptibility. Detection via Sample Pair Analysis, chi-square tests, or even CNN models struggles to separate embedded signals from original audio. When noise hits 15 dB AWGN, DWT-SVD still achieves flawless data retrieval. Compression trials involving MP3 and Opus reveal how tightly linked resilience is to perceptual invisibility in QIM techniques."
    r = p.add_run(abs_text)
    set_font(r, size=10)

    # Keywords
    p = insert_before_p.insert_paragraph_before()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.left_indent = Cm(1.0)
    p.paragraph_format.right_indent = Cm(1.0)
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(24)
    r1 = p.add_run('Keywords: ')
    set_font(r1, size=10, bold=True)
    r2 = p.add_run('Audio steganography, Quantization index modulation, Adaptive LSB, ChaCha20, Reed-Solomon codes, Steganalysis, PEAQ.')
    set_font(r2, size=10)


def modify_document():
    base_dir = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts"
    src = os.path.join(base_dir, "JUCS -DWT-SVD Research Paper.docx")
    dst = os.path.join(base_dir, "AAIML_DWT_SVD_Research_Paper.docx")
    
    shutil.copy2(src, dst)
    
    doc = docx.Document(dst)
    
    # Find Introduction
    intro_idx = -1
    for i, p in enumerate(doc.paragraphs):
        if '1. Introduction' in p.text:
            intro_idx = i
            break
            
    if intro_idx != -1:
        # We clear out the text of all paragraphs before intro_idx
        for i in range(intro_idx):
            doc.paragraphs[i].clear()
            
        # Add the new header block just before Introduction
        add_header_block(doc.paragraphs[intro_idx])
    else:
        print("Could not find Introduction!")

    # Fix Table 1
    # We must convert it to a proper Grid Table
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.enum.table import WD_TABLE_ALIGNMENT

    if doc.tables:
        t = doc.tables[0]
        # Set style to Table Grid so it has borders
        t.style = 'Table Grid'
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        
        # Center align all text
        for i, row in enumerate(t.rows):
            for cell in row.cells:
                for p in cell.paragraphs:
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    # Bold the first row
                    if i == 0:
                        for run in p.runs:
                            run.font.bold = True
    
    doc.save(dst)
    print("Done formatting.")

if __name__ == '__main__':
    modify_document()
