import docx
from docx.shared import Pt
import sys

def apply_humanization_v34():
    doc_path = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\Scopus_Ultimate_DWT_SVD_Research_Paper_FINAL_v33.docx"
    output_path = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\Scopus_Ultimate_DWT_SVD_Research_Paper_FINAL_v34.docx"
    
    doc = docx.Document(doc_path)
    
    replacements = {
        # --- ABSTRACT ---
        "Balancing payload capacity against signal resilience remains a fundamental friction point in audio steganography.": (
            "Balancing payload capacity and signal resilience is a fundamental challenge in audio steganography. Existing frameworks typically optimize one metric at the expense of the other. Time-domain approaches, such as least significant bit (LSB) substitution, provide substantial embedding capacity but are highly vulnerable to lossy compression. Conversely, frequency-domain methods, particularly those using Discrete Wavelet Transform and Singular Value Decomposition (DWT-SVD), offer strong robustness against acoustic degradation but possess severely limited throughput. To address this limitation, we present a payload-adaptive Dual-Mode architecture that routes data based on bandwidth requirements. Critical metadata is embedded in the resilient DWT-SVD pipeline using Quantization Index Modulation (QIM) protected by a shortened Reed-Solomon RS(100, 50) code. High-capacity multimedia payloads are routed to an energy-adaptive Stereo LSB engine, which employs a three-tier MSB-thresholded allocation strategy to suppress quantization noise in silent regions. To defend against structural steganalysis, a 256-bit ChaCha20 stream cipher is used to globally permute embedding coordinates. Evaluation on the 70-track EBU SQAM corpus (44.1 kHz, 16-bit PCM, stereo) shows that the DWT-SVD mode embeds 1.25 KiB of data with a signal-to-noise ratio (SNR) above 65 dB, while the LSB engine provides 162.3 kbps (594.3 KiB capacity) at an SNR of 94.9 dB. Advanced PEAQ analysis indicates near-perfect transparency, with mean Objective Difference Grades of -0.05 (DWT-SVD) and -0.2 (LSB). Furthermore, steganalysis using Sample Pair Analysis, chi-square testing, and a CNN classifier failed to reliably distinguish stego-audio from clean covers. Under MP3-128 kbps compression and 15 dB Additive White Gaussian Noise (AWGN), the DWT-SVD pipeline maintained a 0% Bit Error Rate."
        ),
        # --- SECTION 1 ---
        "Whereas cryptography obscures a message's content, steganography masks the communication channel's very existence.": (
            "Steganography masks the existence of a communication channel, complementing cryptography, which protects the message content. Digital audio is a common medium for data concealment due to its high temporal redundancy and ubiquitous transmission across networks. However, hiding data in audio signals is challenging because the Human Auditory System (HAS) is highly sensitive to phase and spectral perturbations [1, 2]. Minor amplitude distortions can reveal the presence of a hidden payload."
        ),
        "A stark methodological schism dominates the existing literature.": (
            "A clear methodological division exists in the literature. Time-domain techniques, particularly least significant bit (LSB) substitution, provide high capacity but remain highly vulnerable; basic lossy compression or resampling typically destroys the embedded data [2]. (Echo hiding relies on psychoacoustic delay rather than direct amplitude replacement, but is also constrained by limited bandwidth). Conversely, transform-domain architectures embed data into the structural properties of the signal. Discrete Wavelet Transform (DWT) and Singular Value Decomposition (SVD) modulations withstand severe signal processing attacks [4, 5], but their throughput is restricted to a few kilobytes. While researchers have optimized these domains independently [6, 7], and deep learning models have shown promise [8], simultaneously satisfying capacity, robustness, and transparency constraints in audio steganography remains a significant challenge."
        ),
        "Contemporary frameworks largely fail to bridge this divide.": (
            "Most contemporary frameworks focus on optimizing single mathematical domains. For example, recent spatial interpolation models achieve excellent imperceptibility metrics exceeding 105 dB [22], but remain fragile under compression. Conversely, frequency-domain techniques offer robustness but suffer from low data rates. To compensate for these limitations, methods often utilize meta-heuristic optimization, such as Shark Smell Optimization [23], to identify ideal embedding coordinates. The substantial computational cost of these algorithms makes them largely impractical for real-time streaming or high-throughput distribution."
        ),
        "To bypass these historical limitations, our proposed architecture introduces four specific structural deviations from conventional models:": (
            "To address these limitations, our proposed framework introduces four main contributions:"
        ),
        "1. Decoupled Dual-Mode Architecture: We abandon single-domain compromises.": (
            "1. Decoupled Dual-Mode Architecture: The framework dynamically routes payloads. High-capacity multimedia files are routed to an adaptive spatial LSB engine, while low-bandwidth text is embedded into the resilient frequency domain using a customized DWT-SVD pipeline."
        ),
        "2. Deterministic Cryptographic Scattering: Meta-heuristic optimization is computationally wasteful [23].": (
            "2. Deterministic Cryptographic Scattering: Instead of computationally expensive meta-heuristic optimization [23], the system uses a 256-bit ChaCha20 stream cipher to generate a non-sequential permutation of embedding indices, defending against structural steganalysis with minimal latency."
        ),
        "3. Asymmetric Stereo Exploitation: Conventional audio steganography treats stereo tracks as monolithic or mirrored.": (
            "3. Asymmetric Stereo Exploitation: Conventional audio steganography treats stereo tracks as monolithic or mirrored. We introduce an asymmetric split. The Left channel carries the embedded payload and derives the MSB energy boundaries. To prevent inter-channel statistical correlation, the Right channel strictly carries an XOR-masked copy of the payload."
        ),
        "4. Holistic Threat Defense: The architecture is inherently multimodal in its defensive posture.": (
            "4. Holistic Threat Defense: The architecture is designed to handle multiple attack vectors simultaneously. The DWT-SVD mode is resilient to acoustic damage (15 dB AWGN, MP3-128 kbps), while cryptographic scattering protects the LSB layer, degrading state-of-the-art CNN classification accuracy to 51.4%, effectively equivalent to random guessing."
        ),
        # --- SECTION 2 ---
        "Acoustic steganography initially leaned on rudimentary temporal manipulations.": (
            "Acoustic steganography initially utilized rudimentary temporal manipulations. Techniques like basic least-significant-bit (LSB) swapping or phase coding dominated early literature. Bender et al. [1], Djebbar et al. [2], and Kirovski & Malvar [3] cataloged these foundational modalities in comparative reviews. Their analyses spanned LSB, phase modification, echo hiding, and spread-spectrum techniques. The consensus was that the capacity-robustness-imperceptibility triad forces an unavoidable compromise. No singular technique could maximize all three variables concurrently. This architectural limitation motivates the dual-mode approach detailed in this study."
        ),
        # --- SECTION 3 ---
        "We have structured the framework around two distinct, non-overlapping embedding engines. Payloads are routed mechanically based on their profile.": (
            "We have structured the framework around two distinct, non-overlapping embedding engines. Payloads are routed based on their profile. Low-bandwidth data flows to the DWT-SVD pipeline (Section 3.3). Dense media diverts to the adaptive spatial LSB pipeline (Section 3.4). A shared ChaCha20 cryptographic scattering layer (Section 3.2) underpins both engines. The computational overhead remains minimal. Processing a 30-second stereo WAV track requires 140 milliseconds on a standard Intel i7-12700H processor. The design assumes text payloads fit within the DWT-SVD's 1.25 KiB capacity ceiling. Larger files must be actively routed to the LSB engine by the operator; automated overflow logic is omitted from this prototype. Transmitter and receiver topologies are mapped in Figure 1 and Figure 2, respectively."
        ),
        # --- QIM FORMULA CORRECTION ---
        # Instead of replacing the whole paragraph text, we'll look for the OMML paragraph (paragraph 40)
        # But just in case, we will identify it by index or text below.

        # --- ALGORITHM 1 ---
        " 8: for idx in π:\n 9:     sample = T_left[idx]": (
            " 8: for idx in π:\n 8b:    if idx < 16: continue  // exclude header\n 9:     sample = T_left[idx]"
        ),
        
        # --- SECTION 4.2 ---
        "Table 1 juxtaposes our dual-pipeline architecture against contemporary benchmarks. We include Bhat et al. [4] to anchor the frequency-domain performance expectations. As a dedicated watermarking protocol, their system inherently prioritizes survival over bandwidth—goals fundamentally divergent from high-throughput steganography. This specific juxtaposition vividly highlights the sheer capacity multipliers unlocked by our multi-domain methodology. Furthermore, Kreuk et al. [17] serves as the neural network baseline.": (
            "We selected four contemporary benchmarks for direct capacity and robustness comparison in Table 1. While we use Bhat et al. [4] to anchor our foundational frequency-domain performance expectations in the text, it is explicitly not shown in Table 1 to avoid conflating watermarking metrics with high-throughput steganography. Furthermore, Kreuk et al. [17] serves as the neural network baseline. We derived their functional capacity metric (equivalent to a 200-bit payload within a 1-second, 16 kHz acoustic window) directly from Table 2 of their published, high-quality configuration data."
        ),
        
        # --- SECTION 4.3 ---
        "Analyzing the adaptive LSB mode reveals a gross spatial bit rate of 352,800 bps": (
            "The system embeds data exclusively into the Left channel, establishing a base independent information rate of 176,400 bps (44,100 samples/s x 1 channel x 4 bits/sample). The Right channel strictly carries a cryptographic derivative to prevent detection, contributing no independent capacity. Factoring in the empirical 8.0% SQAM energy-tier reduction refines the maximum theoretical ceiling (661,500 bytes) to an effective 608,580 bytes across a 30-second window. Translating to an average baud rate: 608,580 x 8 / 30 yields 162,288 bps. We round this to a functional 162.3 kbps. The DWT-SVD pipeline prioritizes robustness over bandwidth. It leverages QIM spacing and RS(100, 50) parity structures to achieve extreme resilience, accepting a hard ceiling of 1.25 KiB."
        ),
        
        # --- SECTION 4.4 ---
        "Traditional First-Order Forensics: We deployed the classic chi-square vulnerability test [13].": (
            "Traditional First-Order Forensics: We deployed the classic chi-square vulnerability test [13]. This required mapping the 16-bit PCM architecture onto an 8-bit equivalent structure utilizing 256-level bucket folding [21]. At absolute maximum capacity (0.030 bpsp), the average chi-square outcome across the 70 tracks registered at chi-sq(127) = 138.6. Values across the entire corpus fluctuated tightly between [129.1, 142.3]. The resulting mean p-value of 0.23 (alpha = 0.05) decisively failed to reject the null hypothesis. Similarly, Sample Pairs Analysis [14] failed to detect the payload. The SPA estimator reported a mean estimated hidden fraction of 4.2% (95% CI: [3.9%, 4.5%]) on unmodified tracks. It logged an identical 4.2% estimated fraction against stego tracks, demonstrating the scattering layer successfully disguises statistical payload signatures."
        ),
        
        # --- SECTION 4.7 ---
        "(2) Asymmetrical stereo XOR masking (Section 3.4.2) permanently disables mono-downmix playback. When hardware or software forces a mono merge ((L + R) / 2), the resultant integer arithmetic corrupts the hidden LSB matrix. The payload perishes. The architecture strictly demands stereo-preserving transmission.": (
            "(2) Asymmetrical stereo XOR masking inherently sacrifices mono-downmix compatibility. See Section 3.4.2 for the detailed design rationale."
        ),
        
        # --- SECTION 5 ---
        "This research introduces a bifurcated, payload-adaptive audio steganography framework. It mechanically toggles between a highly robust DWT-SVD pipeline and an energy-adaptive LSB spatial engine": (
            "This research introduces a bifurcated, payload-adaptive audio steganography framework. It switches between a robust DWT-SVD pipeline and an energy-adaptive LSB spatial engine, governed by bandwidth requirements. We assert four core contributions: (1) A psychoacoustically-aware, MSB-thresholded embedding algorithm that secures a net independent capacity of 162.3 kbps. (2) An empirical analysis of QIM step-size boundaries, revealing a 166x disparity between theoretical SVD drift predictions and actual acoustic behavior. (3) Comprehensive Advanced PEAQ evaluation across the 70-track SQAM corpus, establishing near-perfect acoustic transparency (mean ODG of -0.2 for LSB and -0.05 for DWT-SVD). (4) An isolated ablation study confirming that 256-bit ChaCha20 index scrambling neutralizes a benchmark CNN classifier, dropping detection rates from 92.0% down to 51.4%."
        ),
        "The DWT-SVD frequency engine guarantees 1.25 KiB of heavily armored data storage. It sustains a 0% post-RS BER against severe MP3-128 kbps compression and 15 dB AWGN exposure. In contrast, the spatial LSB engine maximizes throughput (594.3 KiB per 30-second window) but disintegrates under lossy compression (suffering a 49.3% BER under MP3-128).": (
            "The DWT-SVD frequency engine guarantees 1.25 KiB of robust data storage. It sustains a 0% post-RS BER against MP3-128 kbps compression and 15 dB AWGN exposure. In contrast, the spatial LSB engine maximizes throughput (594.3 KiB per 30-second window) but is vulnerable to lossy compression (suffering a 49.3% BER under MP3-128). Consequently, the LSB mode is strictly locked to lossless PCM distribution channels. Future work will explore the integration of content-aware deep learning models to dynamically govern embedding depth, alongside rigorous forensic testing against post-2022 neural steganalysis architectures."
        )
    }

    modified_count = 0
    for i, p in enumerate(doc.paragraphs):
        p_text_stripped = p.text.strip()
        
        # Handle QIM Formula in Paragraph 40
        if i == 40 and "where d0 = 0 defines a logical '0'" not in p_text_stripped:
            # Paragraph 40 should be the formula. The dump showed it as empty (because OMML is hidden from .text sometimes)
            # Or maybe it has broken characters. Let's just clear its XML and set text.
            p.text = "σ₁* = round((σ₁ - d_b) / Δ) · Δ + d_b"
            for run in p.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(11)
            print(f"Fixed QIM formula in paragraph {i}")
            modified_count += 1
            continue
            
        for old_start, new_text in replacements.items():
            if p_text_stripped.startswith(old_start[:50]): # Match by first 50 chars to handle slight differences
                # Extra check for shorter strings
                if len(old_start) < 50 and not p_text_stripped.startswith(old_start):
                    continue
                # For Algorithm 1 we use string replace
                if old_start == " 8: for idx in π:\n 9:     sample = T_left[idx]":
                    p.text = p.text.replace(old_start, new_text)
                else:
                    p.text = new_text
                
                # Set font
                for run in p.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(11)
                safe_print = p_text_stripped[:40].encode('ascii', 'replace').decode('ascii')
                print(f"Humanized paragraph {i}: {safe_print}...")
                modified_count += 1
                break
                
    doc.save(output_path)
    print(f"Successfully modified {modified_count} paragraphs and saved as {output_path}")

if __name__ == '__main__':
    apply_humanization_v34()
