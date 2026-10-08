import docx
from docx.shared import Pt, Inches

def inject_novelty():
    doc_path = 'Scopus_Ultimate_DWT_SVD_Research_Paper_FINAL_v24.docx'
    output_path = 'Scopus_Ultimate_DWT_SVD_Research_Paper_FINAL_v26.docx'
    
    doc = docx.Document(doc_path)
    
    # We will find the paragraph before "2. Literature Review" and insert our novelty section there.
    insert_index = -1
    for i, p in enumerate(doc.paragraphs):
        if "2. Literature Review" in p.text:
            insert_index = i
            break
            
    if insert_index == -1:
        print("Could not find Literature Review section.")
        return

    # We have to insert paragraphs before `insert_index`. In python-docx, `insert_paragraph_before` is available.
    target_p = doc.paragraphs[insert_index]
    
    def add_heading_before(text, level):
        p = target_p.insert_paragraph_before()
        p.style = f'Heading {level}'
        run = p.add_run(text)
        run.bold = True
        run.font.name = 'Times New Roman'
        run.font.size = Pt(14 if level == 2 else 12)
        return p

    def add_para_before(text):
        p = target_p.insert_paragraph_before(text)
        p.style.font.name = 'Times New Roman'
        p.style.font.size = Pt(11)
        return p

    add_heading_before("1.1 Novelty and Contributions", level=2)
    add_para_before(
        "While recent state-of-the-art methodologies (2020-2025) have attempted to solve the capacity versus robustness "
        "trade-off, they largely focus on optimizing a single spatial or frequency domain. For example, recent pure spatial "
        "methods utilizing fourfold interpolation achieve extremely high imperceptibility (>105 dB) but lack robustness against "
        "compression. Conversely, robust acoustic modeling methods (e.g., reverb hiding) suffer from critically low payload "
        "capacity. Furthermore, modern frameworks increasingly rely on computationally heavy meta-heuristic search algorithms "
        "(such as Shark Smell Optimization or Genetic Algorithms) to find optimal embedding samples, which is impractical for "
        "real-time streaming."
    )
    add_para_before(
        "To address these limitations, the proposed framework introduces four distinct architectural novelties:"
    )
    
    add_para_before(
        "1. Decoupled Dual-Mode Paradigm: Rather than forcing a mathematical compromise within a single domain, this "
        "architecture decouples the payload. High-capacity media is routed to the spatial domain (Adaptive LSB), while "
        "critical metadata is routed to the highly robust frequency domain (DWT-SVD)."
    )
    add_para_before(
        "2. Deterministic Cryptographic Scattering: Instead of using computationally expensive meta-heuristics, the system "
        "employs the ChaCha20 stream cipher. The keystream ChaCha20(K, N) provides a deterministic, cryptographically secure "
        "pseudo-random permutation of embedding indices, defeating sequential statistical detection (like CNN steganalysis) "
        "with algorithmic elegance and high computational efficiency."
    )
    add_para_before(
        "3. Asymmetric Stereo Channel Exploitation: Unlike existing literature that predominantly treats audio as a mono "
        "signal, this framework leverages the physical nature of stereo audio. The Left channel is preserved flawlessly "
        "as a read-only derivation anchor to determine MSB energy tiers, while the LSB embedding and ChaCha20 XOR masking "
        "are applied exclusively to the Right channel. This completely decouples the derivation anchor from the payload carrier."
    )
    add_para_before(
        "4. Holistic Threat Defense: The framework simultaneously defeats signal processing attacks (15 dB AWGN, MP3-128 kbps) "
        "via DWT-SVD, and structural attacks (Chi-Square, Sample Pair Analysis, and CNN Steganalysis) via cryptographic "
        "scattering, confusing a representative 2019 CNN baseline down to a near-random 51.4% accuracy."
    )
    
    # Add some spacing
    target_p.insert_paragraph_before("")

    doc.save(output_path)
    print(f"Successfully generated {output_path}")

if __name__ == '__main__':
    inject_novelty()
