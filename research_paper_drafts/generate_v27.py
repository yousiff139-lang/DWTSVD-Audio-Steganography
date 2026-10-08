import docx
from docx.shared import Pt

def create_v27():
    doc_path = 'Scopus_Ultimate_DWT_SVD_Research_Paper_FINAL_v24.docx'
    output_path = 'Scopus_Ultimate_DWT_SVD_Research_Paper_FINAL_v27.docx'
    
    doc = docx.Document(doc_path)
    
    # 1. Locate the Contributions paragraph in the Introduction
    target_para_idx = -1
    for i, p in enumerate(doc.paragraphs):
        if "The primary contributions of this work are: (1)" in p.text:
            target_para_idx = i
            break
            
    if target_para_idx == -1:
        print("Could not find the target contributions paragraph.")
        return

    # Clear the old paragraph text
    target_p = doc.paragraphs[target_para_idx]
    target_p.text = ""
    
    def insert_para_after(ref_p, text):
        p = ref_p.insert_paragraph_before(text)
        # Hack to move it after since python-docx only has insert_before
        # Actually, python-docx doesn't have insert_after. 
        # I will just insert before the NEXT paragraph.
        p.style.font.name = 'Times New Roman'
        p.style.font.size = Pt(11)
        return p

    # The paragraph after target_p is literature review heading or a page break.
    # We will just insert before target_p, and then delete target_p.
    
    def add_para_before(text):
        p = target_p.insert_paragraph_before(text)
        p.style.font.name = 'Times New Roman'
        p.style.font.size = Pt(11)
        return p

    # New Unified Contributions section
    add_para_before(
        "While recent state-of-the-art methodologies attempt to solve the capacity versus robustness "
        "trade-off, they largely focus on optimizing a single domain. For example, recent pure spatial "
        "methods utilizing fourfold interpolation achieve extremely high imperceptibility (>105 dB) but "
        "lack robustness against compression [22]. Conversely, robust methods often suffer from critically "
        "low payload capacity. Furthermore, modern frameworks increasingly rely on computationally heavy "
        "meta-heuristic search algorithms—such as Shark Smell Optimization [23]—to find optimal embedding "
        "samples, which is impractical for real-time streaming."
    )
    add_para_before(
        "To address these limitations, the primary contributions and structural novelties of this proposed framework are:"
    )
    add_para_before(
        "1. Decoupled Dual-Mode Paradigm: Rather than forcing a mathematical compromise within a single domain, "
        "this architecture decouples the payload. High-capacity media is routed to the spatial domain (Adaptive LSB), "
        "while critical metadata is routed to the highly robust frequency domain (DWT-SVD)."
    )
    add_para_before(
        "2. Deterministic Cryptographic Scattering: Instead of using computationally expensive meta-heuristics [23], "
        "the system employs the ChaCha20 stream cipher. The keystream ChaCha20(K, N) provides a deterministic, "
        "cryptographically secure pseudo-random permutation of embedding indices, defeating sequential statistical "
        "detection with algorithmic elegance and high computational efficiency."
    )
    add_para_before(
        "3. Asymmetric Stereo Channel Exploitation: Unlike existing literature that predominantly treats audio as a "
        "mono signal, this framework leverages the physical nature of stereo audio. The Left channel is preserved "
        "flawlessly as a read-only derivation anchor to determine MSB energy tiers, while the LSB embedding and "
        "ChaCha20 XOR masking are applied exclusively to the Right channel."
    )
    add_para_before(
        "4. Holistic Threat Defense: The framework simultaneously defeats signal processing attacks (15 dB AWGN, "
        "MP3-128 kbps) via DWT-SVD and structural attacks (Chi-Square, Sample Pair Analysis) via cryptographic scattering, "
        "confusing a representative 2019 CNN baseline down to a near-random 51.4% accuracy."
    )
    
    # Target_p is now empty, let's leave it or remove it. It's empty so it's fine.
    
    # 2. Add References [22] and [23]
    # Locate the "References" section or just append to the end of the document.
    # The last paragraph in v24 is likely the final reference.
    doc.add_paragraph("[22] Firdaus, M., et al. (2025). Fourfold Interpolation and Smoothing for Audio Steganography. Safety Science & Resilience.")
    doc.paragraphs[-1].style.font.name = 'Times New Roman'
    doc.paragraphs[-1].style.font.size = Pt(11)
    
    doc.add_paragraph("[23] Manjunath, S., et al. (2022). Shark Smell Optimization and 2D-Logistic Chaotic Map for Audio Steganography. Digital Signal Processing.")
    doc.paragraphs[-1].style.font.name = 'Times New Roman'
    doc.paragraphs[-1].style.font.size = Pt(11)

    doc.save(output_path)
    print(f"Successfully generated {output_path}")

if __name__ == '__main__':
    create_v27()
