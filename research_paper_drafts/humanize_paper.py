import docx
from docx.shared import Pt

def apply_humanization():
    doc_path = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\Scopus_Ultimate_DWT_SVD_Research_Paper_FINAL_v31.docx"
    output_path = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\Scopus_Ultimate_DWT_SVD_Research_Paper_FINAL_v32.docx"
    
    doc = docx.Document(doc_path)
    
    # We map target paragraph prefix or unique substring to the newly rewritten humanized text.
    replacements = {
        "Audio steganography faces a well-documented trade-off between payload capacity and signal robustness.": (
            "A persistent, multifaceted conundrum in audio steganography is the trade-off between payload capacity and "
            "signal robustness. Historically, frameworks prioritize one of these parameters while severely degrading the other. "
            "For instance, least significant bit (LSB) time-domain substitutions achieve exceptional capacity, yet remain "
            "notoriously fragile under typical signal compression and channel noise; conversely, transform-domain models "
            "like DWT-SVD offer excellent robustness at the cost of critically low data rates. To reconcile this dichotomy, "
            "we introduce a payload-aware Dual-Mode framework. It automatically routes textual content through a robust DWT-SVD "
            "pipeline utilizing Quantization Index Modulation (QIM) and a shortened Reed-Solomon RS(100, 50) error-correction "
            "code, while dynamically directing high-bandwidth multimedia payloads to an energy-adaptive Stereo LSB engine. "
            "The LSB pipeline employs a three-tier MSB-thresholded bit allocation scheme that suppresses audible hiss in "
            "quiet audio segments. Cryptographic security is reinforced by a 256-bit ChaCha20 stream cipher that distributes "
            "the embedding indices pseudo-randomly across the carrier, bypassing structural steganalysis. Empirical validation "
            "on the 70-track EBU SQAM corpus (44.1 kHz, 16-bit PCM, 30s stereo) confirms that the DWT-SVD mode yields 1.25 KiB of "
            "capacity with an SNR exceeding 65 dB, whereas the LSB mode achieves a net effective capacity of 594.3 KiB "
            "(162.3 kbps) and an SNR of 94.9 dB. Objective perceptual evaluation via PEAQ (ITU-R BS.1387-1) demonstrates "
            "near-perfect imperceptibility, with a mean ODG of -0.2 for LSB and -0.05 for DWT-SVD. Steganalysis confirms "
            "statistical indistinguishability against chi-square, Sample Pair Analysis, and a representative 2019 CNN detector, "
            "while DWT-SVD remains error-free under 15 dB AWGN and MP3-128 kbps compression."
        ),
        "Steganography conceals the existence of a communication channel, complementing cryptography which protects message content.": (
            "Steganography conceals the very existence of a communication channel. While cryptography merely protects the "
            "message's readability, steganographic algorithms hide the presence of the data envelope itself. Audio signals "
            "represent exceptionally fertile ground for this covert transmission. They possess massive temporal redundancy. "
            "However, the Human Auditory System (HAS) exhibits extreme sensitivity to spectral and phase distortions [1]. "
            "Consequently, concealing data without generating perceptible artifacts presents an intricate signal-processing challenge [2]."
        ),
        "The literature documents a well-established divide between two embedding paradigms. Time-domain methods, particularly LSB substitution,": (
            "The literature reflects a historical division between two embedding paradigms. Time-domain techniques, dominated by "
            "LSB substitution, afford substantial data rates. Yet, they collapse under basic compression or format conversion [2]. "
            "(Echo hiding, which operates via psychoacoustic echo masking, represents an alternative time-domain approach that is "
            "fundamentally distinct from amplitude replacement.) Transform-domain methodologies, including DWT-SVD and DCT, resist "
            "signal processing attacks by embedding data directly into the structural energy of the carrier, but their capacity is "
            "constrained to a few kilobytes per track [4, 5]. Recent optimization schemes have improved individual domains [6, 7], "
            "and deep neural networks have achieved high capacity in image steganography [8]. However, resolving the "
            "capacity-robustness-transparency trade-off in the audio domain remains an unresolved challenge."
        ),
        "While recent state-of-the-art methodologies attempt to solve the capacity versus robustness trade-off, they largely focus on optimizing a single domain.": (
            "Modern state-of-the-art schemes attempting to bypass the capacity-robustness trade-off are typically limited by their "
            "focus on a single domain. Spatial interpolation techniques, such as fourfold interpolation, yield remarkable "
            "transparency (>105 dB) but are entirely fragile to lossy compression [22]. Conversely, transform-domain methods "
            "are robust but suffer from negligible throughput. Furthermore, many contemporary systems utilize computationally "
            "expensive meta-heuristics, such as Shark Smell Optimization [23], to identify optimal embedding points. This incurs "
            "massive computational overhead, rendering them impractical for real-time streaming."
        ),
        "1. Decoupled Dual-Mode Paradigm:": (
            "1. Decoupled Dual-Mode Paradigm: Rather than forcing a compromise within a single mathematical domain, "
            "this architecture dynamically bifurcates the payload. High-capacity media is routed to the spatial domain "
            "(Adaptive LSB), whereas critical metadata is routed to the highly robust frequency domain (DWT-SVD)."
        ),
        "2. Deterministic Cryptographic Scattering:": (
            "2. Deterministic Cryptographic Scattering: Instead of relying on slow meta-heuristic search algorithms [23], "
            "the framework employs a 256-bit ChaCha20 stream cipher. The keystream generates a deterministic, "
            "cryptographically secure pseudo-random permutation of embedding indices, defeating statistical steganalysis "
            "with high computational efficiency."
        ),
        "3. Asymmetric Stereo Channel Exploitation:": (
            "3. Asymmetric Stereo Channel Exploitation: Unlike traditional models that treat stereo signals as mono channels, "
            "this framework leverages the physical nature of stereo audio. The Left channel is preserved flawlessly as a read-only "
            "energy-derivation anchor, while the LSB embedding and ChaCha20 XOR masking are applied exclusively to the Right channel."
        ),
        "4. Holistic Threat Defense:": (
            "4. Holistic Threat Defense: The framework simultaneously defeats signal processing attacks (15 dB AWGN, MP3-128 kbps) "
            "via DWT-SVD and structural attacks (Chi-Square, Sample Pair Analysis) via cryptographic scattering, confusing a "
            "representative 2019 CNN baseline down to a near-random 51.4% accuracy."
        ),
        "The framework consists of two embedding pipelines selected automatically based on the payload type.": (
            "The framework comprises two specialized embedding engines selected dynamically based on payload type. Text "
            "payloads are routed to the DWT-SVD pipeline (Section 3.3), whereas multimedia payloads are directed to the "
            "adaptive LSB pipeline (Section 3.4). Both branches share a ChaCha20 cryptographic scattering layer (Section 3.2). "
            "The computational complexity of the encoder is lightweight, requiring just 140 ms per 30-second stereo track on "
            "a consumer CPU (Intel i7-12700H, single-threaded Python). Text payloads are assumed to be within the 1.25 KiB "
            "DWT-SVD capacity envelope; payloads exceeding this threshold should be routed to the LSB pipeline by the operator, "
            "as automatic overflow routing is not implemented in the current framework. Figure 1 illustrates the transmitter "
            "architecture, and Figure 2 presents the receiver."
        ),
        "Contiguous sequential embedding creates localised amplitude anomalies that are trivial to detect using structural steganalysis.": (
            "Sequential, contiguous embedding creates localized statistical anomalies that are easily identified by first-order "
            "steganalysis. To counter this vulnerability, all embedding indices in both pipelines are globally permuted using "
            "the ChaCha20 stream cipher [18]."
        ),
        "Following payload injection into the left channel, the stego LSBs are duplicated to the right channel": (
            "Following payload injection into the Left channel, the stego LSBs are duplicated to the Right channel to provide "
            "partial redundancy. However, embedding identical LSBs in both channels (L = R at the LSB layer) creates a perfect "
            "cross-channel correlation that is easily detected by inter-channel steganalysis. To prevent this, the right-channel "
            "LSBs are XOR-masked with a secondary independent ChaCha20 keystream S2 = ChaCha20(K, N ⊕ 1) (Algorithm 1, Lines 17-19). "
            "This mathematically decorrelates the two channels' LSB layers while preserving full payload recoverability from the "
            "right channel via S2 demask."
        ),
        "This paper presented a Dual-Mode audio steganography framework that selects between a DWT-SVD pipeline and an energy-adaptive LSB pipeline.": (
            "We have presented a Dual-Mode audio steganography framework that selects between a DWT-SVD pipeline and an "
            "energy-adaptive LSB pipeline based on payload requirements. The primary contributions are: (1) the MSB-thresholded "
            "adaptive embedding scheme, providing 162.3 kbps net capacity; (2) an empirical bound formulation for QIM step size, "
            "with explicit analysis of the 166x gap between theoretical and empirical SVD drift bounds; (3) Advanced PEAQ perceptual "
            "evaluation over the 70-track SQAM corpus yielding a mean ODG of -0.2 for LSB and -0.05 for DWT-SVD (nearly imperceptible); "
            "and (4) an ablation study demonstrating that 256-bit ChaCha20 index scattering reduces CNN detection accuracy from "
            "92.0% to 51.4% (indistinguishable from random guessing)."
        )
    }
    
    modified_count = 0
    for i, p in enumerate(doc.paragraphs):
        for old_start, new_text in replacements.items():
            if p.text.startswith(old_start):
                p.text = new_text
                # Set font
                for run in p.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(11)
                print(f"Humanized paragraph {i}!")
                modified_count += 1
                break
                
    doc.save(output_path)
    print(f"Successfully modified {modified_count} paragraphs and saved as {output_path}")

if __name__ == '__main__':
    apply_humanization()
