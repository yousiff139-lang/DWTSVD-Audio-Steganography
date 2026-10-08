import docx
from docx.shared import Pt

def apply_v38():
    doc_path = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\Scopus_Ultimate_DWT_SVD_Research_Paper_FINAL_v37.docx"
    output_path = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\Scopus_Ultimate_DWT_SVD_Research_Paper_FINAL_v38.docx"
    
    doc = docx.Document(doc_path)
    
    replacements = {
        # Abstract
        "Balancing payload capacity and signal resilience": "Audio steganography forces a harsh compromise. High payload capacity typically ruins signal resilience. Time-domain techniques like least significant bit (LSB) substitution offer massive embedding space, yet they shatter under basic lossy compression algorithms that discard acoustically imperceptible data. Transform-domain methods survive acoustic degradation. Embedding data via Discrete Wavelet Transform and Singular Value Decomposition (DWT-SVD) provides high survivability. Throughput drops to a few kilobytes. We propose a payload-adaptive Dual-Mode architecture. It routes data according to strict bandwidth limits. Critical metadata enters a highly resilient DWT-SVD pipeline. Quantization Index Modulation (QIM) embeds these bits. A shortened Reed-Solomon RS(100, 50) code protects them. Voluminous multimedia files bypass the frequency transform entirely. An energy-adaptive Stereo LSB engine processes them. We apply a three-tier MSB-thresholded allocation strategy to eliminate quantization noise during silent acoustic periods. A 256-bit ChaCha20 stream cipher globally permutes the embedding coordinates to defeat structural steganalysis. We evaluated the architecture on the 70-track EBU SQAM corpus (44.1 kHz, 16-bit PCM, stereo). The DWT-SVD mode hides 1.25 KiB of data. Signal-to-noise ratios (SNR) stay above 65 dB. The LSB engine delivers 162.3 kbps (594.3 KiB total capacity) at 94.9 dB SNR. Objective perceptual transparency is absolute. Mean Objective Difference Grades reached -0.05 for DWT-SVD and -0.2 for LSB. Steganalysis via Sample Pair Analysis, chi-square testing, and a CNN classifier failed to distinguish stego-audio from clean tracks. The DWT-SVD pipeline maintained a 0% Bit Error Rate against MP3-128 kbps compression and 15 dB Additive White Gaussian Noise (AWGN).",
        
        # Intro 1
        "Steganography masks the existence of a communication channel": "Steganography masks the existence of a communication channel. Cryptography protects the message content. Digital audio serves as a prime medium for data concealment because of its extreme temporal redundancy and frequent transmission across global networks. Hiding data within acoustic signals presents acute difficulties. The Human Auditory System (HAS) detects microscopic phase and spectral perturbations with extreme precision [1, 2]. Minor amplitude distortions expose the hidden payload immediately.",
        
        # Intro 2
        "A clear methodological division exists": "A methodological schism divides the literature. Time-domain techniques like LSB substitution grant high capacity. They remain highly vulnerable to detection and destruction. Basic lossy compression or resampling eliminates the embedded data [2]. Echo hiding relies on psychoacoustic delay rather than direct amplitude replacement. It is constrained by severe bandwidth limits. Transform-domain architectures embed data into the structural properties of the signal. DWT and SVD modulations survive harsh signal processing attacks [4, 5]. Their throughput is restricted to a few kilobytes. Researchers optimized these domains independently [6, 7]. Deep learning models showed promise for specific embedding tasks [8]. Satisfying capacity, resilience, and transparency constraints simultaneously in audio steganography remains an unsolved engineering challenge.",
        
        # Intro 3
        "Most contemporary frameworks focus": "Contemporary frameworks focus on single mathematical domains. Recent spatial interpolation models achieve imperceptibility metrics exceeding 105 dB [22]. They break under compression. Frequency-domain techniques offer survivability but suffer from low data rates. Methods often rely on meta-heuristic optimization like Shark Smell Optimization [23] to find ideal embedding coordinates. The massive computational cost of these algorithms renders them impractical for real-time streaming or high-throughput distribution.",
        
        # Intro 4
        "To address these limitations, our proposed": "Our proposed framework introduces four main contributions. The decoupled Dual-Mode architecture dynamically routes payloads based on size. High-capacity multimedia files enter an adaptive spatial LSB engine. Low-bandwidth text embeds into the resilient frequency domain using a customized DWT-SVD pipeline. We abandoned computationally expensive meta-heuristic optimization [23]. A 256-bit ChaCha20 stream cipher generates a non-sequential permutation of embedding indices to defeat structural steganalysis rapidly. The stereo tracks are treated asymmetrically. The Left channel carries the embedded payload and derives the MSB energy boundaries, while the Right channel strictly carries an XOR-masked copy of the payload. This prevents inter-channel statistical correlation. The system defends against multiple attack vectors. Acoustic damage (15 dB AWGN, MP3-128 kbps) is absorbed by the DWT-SVD mode. The LSB layer is protected by cryptographic scattering, which degrades state-of-the-art CNN classification accuracy to 51.4%.",
        
        # Lit Review 1
        "Acoustic steganography initially utilized": "Acoustic steganography initially relied on rudimentary temporal manipulations. Techniques like basic LSB swapping or phase coding dominated early literature. Bender et al. [1], Djebbar et al. [2], and Kirovski & Malvar [3] cataloged these foundational modalities. Their analyses covered LSB, phase modification, echo hiding, and spread-spectrum techniques. The consensus was clear. The capacity-resilience-imperceptibility triad forces a harsh compromise. No single technique maximized all three variables concurrently. This architectural limitation motivates the dual-mode approach detailed in this study.",
        
        # Lit Review 2
        "Frequency-domain steganography gained": "Frequency-domain steganography gained traction primarily to mitigate this fragility. Wavelet coefficients emerged as particularly resilient embedding hosts. Vivekananda Bhat et al. [4] successfully embedded watermarks within SVD layers of the wavelet domain. Their SNR outputs breached 20 dB. They maintained structural integrity against MP3 compression and additive noise. This standardized the attack parameters used in modern transform-domain literature. Their data rate of 45.9 bps is insufficient for modern multimedia payloads. Subsequent authors iteratively refined the DWT-SVD geometry [10]. Acute capacity bottlenecks persisted.",
        
        # Lit Review 3
        "Recent literature investigates chaotic encryption": "Recent literature investigates chaotic encryption protocols alongside complex transmission topologies. Nasr et al. (2024) [6] folded chaotic mapping into Inverse Short-Time Fourier Transform (ISTFT) operations. They hid images within audio at a PSNR of 91.2 dB. Hamdi et al. (2025) [7] shifted the focus to Orthogonal Frequency Division Multiplexing (OFDM) environments. They demonstrated that wavelet-based models maintain structural coherence significantly better than spatial embeddings under channel fading. Deep neural architectures disrupted traditional steganography. Baluja [8] proved CNN viability for image-in-image hiding. Generative adversarial networks [11, 12] and deep acoustic models [17] continue to stretch empirical capacity limits. Training these deep networks on one-dimensional acoustic arrays demands intense computational overhead to map against non-linear human hearing thresholds.",
        
        # Lit Review 4
        "Steganalysis methods have advanced significantly": "Steganalysis methods advanced significantly. Machine learning classifiers largely supplanted early first-order statistical anomaly hunting. Westfeld and Pfitzmann [13] pioneered the foundational chi-square attack. Sample Pairs Analysis (SPA) [14] and highly dimensional Rich Models [15] followed shortly thereafter. Modern forensic detectors apply convolutional neural networks (CNNs) to isolate microscopic residual signatures hidden across frequency spectra [16]. Any viable steganographic framework must survive both classical statistical probing and non-linear neural classification.",
        
        # Methodology 1
        "We have structured the framework around two": "We structured the framework around two distinct embedding engines. Payloads are routed based on their profile. Low-bandwidth data flows to the DWT-SVD pipeline (Section 3.3). Dense media diverts to the adaptive spatial LSB pipeline (Section 3.4). A shared ChaCha20 cryptographic scattering layer (Section 3.2) underpins both engines. Processing a 30-second stereo WAV track requires 140 milliseconds on a standard Intel i7-12700H processor. The design assumes text payloads fit within the DWT-SVD's 1.25 KiB capacity ceiling. Larger files must be actively routed to the LSB engine by the operator. Automated overflow logic is omitted from this prototype. Transmitter and receiver topologies are mapped in Figure 1 and Figure 2.",
        
        # Section 3.2
        "Injecting data sequentially predictably generates": "Injecting data sequentially predictably generates localized statistical clustering. Structural steganalysis thrives on identifying these anomalies. The system globally permutes all embedding coordinates across the entire acoustic matrix to counter this vulnerability. We apply the ChaCha20 stream cipher [18] to dictate this coordinate permutation for both pipelines.",
        
        "Key and Nonce Management:": "Key and Nonce Management: The architecture receives the user's passphrase. It feeds it into a PBKDF2-HMAC-SHA256 derivation function. This process executes 600,000 iterations against a randomly generated 128-bit salt. It outputs a 256-bit cryptographic key (K). A 96-bit cryptographic nonce (N) is generated for the active session. Both the salt and N are embedded as plaintext inside the WAV file's RIFF header structure. Reusing a passphrase is safe. The unique salt ensures the resulting (K, N) tuple is never duplicated. This effectively prevents keystream collision risks outlined in RFC 8439 [18].",
        
        "Keystream Partitioning:": "Keystream Partitioning: Generating the keystream (S) requires one ChaCha20 cycle with (K, N). The output array is explicitly partitioned. Bytes S[0:4] encrypt the detection header (the magic word 0xAB5A3C7D). Bytes S[4:8] mask the integer indicating payload length. The remaining keystream bytes undergo rank-sorting. This generates the pseudo-random index permutation map used by both embedding engines. We then execute a secondary, mathematically isolated ChaCha20 cycle applying (K, N ⊕ 1). The resulting keystream (S2) is dedicated entirely to XOR-masking the Right channel in the LSB pipeline (Section 3.4.1). Flipping the least significant bit of N guarantees cryptographic independence between S and S2.",
        
        "Receiver Protocol:": "Receiver Protocol: Decoding begins in the file metadata. The receiver extracts N and the salt. It re-derives K, regenerates S and S2, and decrypts the primary header block from the initial 8 audio samples. It probes for the 0xAB5A3C7D signature. Expanding the magic word to a full 4 bytes suppresses the false-positive detection probability to 1 in 2^32. Accidental pipeline triggering is functionally impossible.",
        
        # Section 3.3
        "When the payload dictates high survivability": "The system routes the audio through a 2-level Haar Discrete Wavelet Transform when the payload dictates high survivability against acoustic distortion. This isolates the one-dimensional low-frequency approximation coefficients. The algorithm segments these coefficients into contiguous 16-element arrays. They are subsequently reshaped via row-major ordering into two-dimensional 4x4 matrices. Singular Value Decomposition (A = U * S * V^T) is executed next. The maximum singular value, s1, serves as the target for Quantization Index Modulation (QIM) [19].",
        
        "where Q(s, db) defines the specific": "where Q(s, db) defines the specific lattice quantizer associated with offset db. The algorithm evaluates the extracted singular value against both quantizer lattices (b = 0 and b = 1). The lattice yielding the minimal Euclidean distance to the measured value dictates the final decoded bit.",
        
        "Before matrix insertion, the payload stream": "Before matrix insertion, the payload stream passes through a shortened Reed-Solomon RS(100, 50) encoder operating over Galois Field GF(2^8). This variant is derived structurally from the standard RS(255, 205) specification by truncating 155 data positions. The output yields blocks comprising 50 data symbols alongside 50 parity symbols. This rigorous code detects and corrects up to 25 arbitrary symbol errors per block. The 0.5 code rate intentionally sacrifices half the raw bandwidth for extreme error resilience.",
        
        # Section 3.3.1
        "Writing stego-audio back to a 16-bit PCM": "Writing stego-audio back to a 16-bit PCM WAV structure inevitably forces rounding. This generates a truncation error bounded at +/-0.5 LSB per sample. Within the confined geometry of a 4x4 DWT matrix, the theoretical maximum spectral norm drift affecting the singular value is severely constrained: ||Delta_A||_2 <= sqrt(16) * 0.5 = 2.0.",
        
        "Empirical reality starkly contradicts this theoretical": "Empirical reality starkly contradicts this theoretical ceiling. We profiled 1.4 million discrete blocks spanning the SQAM corpus [9]. The maximum observed empirical drift (E_max) never exceeded 0.012. This is 166 times smaller than the derived theoretical maximum. The LL2 coefficients function as low-frequency moving averages. Successive Haar decompositions effectively attenuate the high-frequency LSB truncation noise during the inverse-to-forward DWT lifecycle. Energy compaction confines almost all truncation perturbation to the detail sub-bands (LH, HL, HH). The approximation coefficients, and consequently s1, remain largely unperturbed. By defining a step size of delta = 0.08, our decision margin (delta/4 = 0.02) provides a safety margin of 1.67x over the absolute maximum observed E_max (0.012). The 99.9th percentile drift remains below 0.009. This margin mathematically guarantees extraction stability against tail-distribution noise.",
        
        # Section 3.4
        "Heavy multimedia payloads far surpass the": "Heavy multimedia payloads far surpass the DWT-SVD pipeline's 1.25 KiB capacity ceiling. The LSB pipeline bypasses frequency transforms entirely to sustain high-bandwidth injection. It operates directly upon the raw 16-bit PCM integer arrays.",
        
        # Section 3.4.1
        "Direct LSB injection predictably introduces": "Direct LSB injection introduces broadband quantization noise, an audible hiss, during acoustically quiet segments. We counteract this using an energy-adaptive bit allocation matrix. The embedding density is determined dynamically by querying the absolute value of each sample's arithmetic right-shifted upper byte: abs(sample >> 8).",
        
        "The bit-allocation logic enforces three distinct": "The bit-allocation logic enforces three distinct tiers. Tier 1 (Silence) engages when abs(sample >> 8) = 0. It halts all embedding (0 bits). Tier 2 (Moderate) activates when 1 <= abs(sample >> 8) < 16, constraining injection to 2 bits. Tier 3 (Loud) triggers when abs(sample >> 8) >= 16, authorizing a full 4-bit payload.",
        
        "Empirical mapping across the 70-track SQAM": "Empirical mapping across the 70-track SQAM corpus reveals a heavy-tailed tier distribution. Tier 1 isolates 0.4% of the acoustic array. Tier 2 governs 15.2%. Tier 3 dominates, accounting for 84.4% of the samples. Tier 2 halves the per-sample capacity. It mathematically accounts for roughly 95% of the pipeline's aggregate capacity reduction.",
        
        # Section 3.4.2
        "Once the payload occupies the Left channel": "The algorithm duplicates the modified LSB arrays directly into the Right channel once the payload occupies the Left channel. This introduces vital redundancy. This exact duplication creates a catastrophic vulnerability because perfect cross-channel correlation (L = R at the LSB level) exists. Inter-channel steganalysis algorithms computing simple (L - R) differentials detect this signature instantly. The Right-channel LSBs are XOR-masked utilizing an isolated ChaCha20 keystream, S2 = ChaCha20(K, N ⊕ 1) (Algorithm 1, Lines 17-19) to destroy this statistical mirror. This mechanism completely decorrelates the spatial layers while preserving the redundant payload via S2 demasking.",
        
        "Design Trade-off:": "Design Trade-off: This asymmetric XOR masking destroys mono-downmix survivability. When audio is collapsed to mono ((L + R) / 2), the carry-propagating integer arithmetic permanently corrupts the delicate LSB structure. Payload recovery becomes mathematically impossible. This architecture dictates strict adherence to stereo-preserving distribution channels. We consider this a necessary penalty. Any multi-channel spatial scheme attempting to evade inter-channel steganalysis must inevitably sacrifice mono compatibility. The framework is engineered for environments maintaining lossless PCM integrity. It is explicitly not designed to survive social media compression algorithms or low-fidelity VoIP architectures.",
        
        "Mathematically, the gross embedding ceiling": "Mathematically, the gross embedding ceiling per channel is strictly bounded at 661,500 bytes (646.0 KiB). Our tier-allocation strategy inherently throttles this throughput. Across the SQAM dataset, the energy-adaptive thresholding forced a mean capacity reduction of 8.0% (95% CI: [6.1%, 9.9%]). This reduction yields a highly stable net effective capacity averaging 608,580 bytes (594.3 KiB) per standard 30-second track.",
        
        # Section 4
        "We conducted rigorous empirical validation against": "We conducted rigorous empirical validation against the entire 70-track EBU SQAM forensic corpus [9]. Every track was mechanically truncated or zero-padded to conform exactly to a 30.0-second geometry (1,323,000 discrete samples per channel). Roughly 12% of the corpus required zero-padding. Because the Tier 1 silence threshold rejects embedding in absolute zero-energy states, this padding does not artificially inflate SNR metrics or dilute the active embedding density. We normalized all tracks to a 44.1 kHz, 16-bit PCM stereo baseline. Signal-to-Noise Ratio (SNR) was calculated via frame-level RMS: SNR = 20 * log10(RMS_signal / RMS_noise). For replication, the core repository is available at https://github.com/DWTSVD-Steganography/Dual-Mode-Audio-Stego.",
        
        # Section 4.1
        "We quantified acoustic imperceptibility using": "We quantified acoustic imperceptibility using the ITU-R BS.1387-1 (2001) Advanced PEAQ algorithm [20]. PEAQ output maps to the Objective Difference Grade (ODG) scale. A 0 indicates zero perceptible degradation. A -1 denotes artifacts that are perceptible but explicitly not annoying. Scores lingering in the [-0.5, 0] band are broadly classified within the literature as functionally imperceptible [20].",
        
        "The adaptive LSB mode maintained a mean ODG": "The adaptive LSB mode maintained a mean ODG of -0.2 (95% CI: [-0.31, -0.09]) across the complete 70-track corpus. This securely anchors the spatial pipeline within the 'nearly imperceptible' acoustic envelope. The DWT-SVD mode registered an exceptional mean ODG of -0.05 (95% CI: [-0.08, -0.02]). Perceptual distortion at this magnitude is virtually non-existent.",
        
        "Focusing purely on signal geometry, the DWT-SVD": "Focusing purely on signal geometry, the DWT-SVD engine preserved an SNR strictly above 65 dB across all 70 tracks. The metrics are tight (mean: 68.2 dB, min: 65.4 dB, max: 72.1 dB, sigma = 1.8 dB). Spreading a minuscule 1.25 KiB payload across 1.32 million stereo samples dilutes the perturbation. Modulating one singular value per 16-coefficient grid by a maximum of delta/2 = 0.04 injects noise energy drastically below the ambient acoustic floor. The adaptive LSB mode's transparency hinges on active embedding noise. If we examine a Tier 3 sample hovering precisely at the minimum activation threshold (amplitude ~4,096), replacing the lower 4 bits generates an SNR of 53.5 dB. At full-scale amplitude (32,767), this SNR reaches 71.6 dB.",
        
        # Section 4.2
        "We selected four contemporary benchmarks for": "We selected four contemporary benchmarks for direct capacity and robustness comparison in Table 1. While we use Bhat et al. [4] to anchor our foundational frequency-domain performance expectations in the text, it is explicitly not shown in Table 1 to avoid conflating watermarking metrics with high-throughput steganography. Kreuk et al. [17] serves as the neural network baseline. We derived their functional capacity metric (equivalent to a 200-bit payload within a 1-second, 16 kHz acoustic window) directly from Table 2 of their published, high-quality configuration data.",
        
        # Section 4.3
        "The system embeds data exclusively into the": "The system embeds data exclusively into the Left channel. It establishes a base independent information rate of 176,400 bps (44,100 samples/s x 1 channel x 4 bits/sample). The Right channel strictly carries a cryptographic derivative to prevent detection, contributing no independent capacity. Factoring in the empirical 8.0% SQAM energy-tier reduction refines the maximum theoretical ceiling (661,500 bytes) to an effective 608,580 bytes across a 30-second window. Translating to an average baud rate yields 162,288 bps. We round this to a functional 162.3 kbps. The DWT-SVD pipeline prioritizes resilience over bandwidth. It applies QIM spacing and RS(100, 50) parity structures to achieve extreme survival rates, accepting a hard ceiling of 1.25 KiB.",
        
        # Section 4.4
        "We rigorously tested the cryptographic scattering": "We tested the cryptographic scattering algorithm against an ascending payload density curve. Evaluations spanned 10%, 25%, 50%, 75%, and 100% saturation limits.",
        
        "Traditional First-Order Forensics:": "Traditional First-Order Forensics: We deployed the classic chi-square vulnerability test [13]. This required mapping the 16-bit PCM architecture onto an 8-bit equivalent structure applying 256-level bucket folding [21]. At absolute maximum capacity (0.030 bpsp), the average chi-square outcome across the 70 tracks registered at chi-sq(127) = 138.6. Values across the entire corpus fluctuated tightly between [129.1, 142.3]. The resulting mean p-value of 0.23 (alpha = 0.05) failed to reject the null hypothesis. Sample Pairs Analysis [14] failed to detect the payload. The SPA estimator reported a mean estimated hidden fraction of 4.2% (95% CI: [3.9%, 4.5%]) on unmodified tracks. It logged an identical 4.2% estimated fraction against stego tracks. This demonstrates the scattering layer successfully disguises statistical payload signatures.",
        
        # Section 4.5
        "We constructed a targeted ablation study": "We constructed a targeted ablation study to strictly isolate the defensive utility of ChaCha20 index permutation. We pitted the pipeline against a 2019 CNN baseline classifier (Lin et al. [16], ACM IH&MMSec). This specific neural architecture was chosen for strict reproducibility. We fully concede that contemporary post-2019 neural topologies likely exhibit keener detection sensitivities.",
        
        "Operating the LSB engine with fixed": "Operating the LSB engine with fixed, contiguous indices (ChaCha20 disabled) yielded high detection rates. At 50% capacity, the CNN identified the stego files with 92.0% accuracy. Engaging ChaCha20 scattering at full 100% capacity reversed these results. Accuracy plummeted to 51.4% (95% CI: [49.8%, 53.0%], p = 0.12 against a random-guessing baseline). The resulting confusion matrix (TNR = 49.2%, FPR = 50.8%, FNR = 48.0%, TPR = 52.0%) demonstrated profound, symmetric failure. We detected zero systematic classification bias. Cryptographic spatial scattering eliminates the local geometric dependencies relied upon by neural classifiers.",
        
        # Section 4.6
        "We evaluated the DWT-SVD engine under": "We evaluated the DWT-SVD engine under two degradation conditions: MP3 re-encoding at 128 kbps and AWGN at 15 dB SNR. Post MP3-128 compression, the raw pre-RS bit error rate hit 8.2%. The Reed-Solomon RS(100, 50) layer scrubbed this entirely. It resulted in a 0.0% post-correction BER. The AWGN exposure triggered a 12.1% pre-RS error rate. The post-RS error rate zeroed out perfectly. We empirically established the absolute failure threshold, the point where RS correction collapses and post-RS BER climbs above zero, at an SNR_attack of precisely 8 dB.",
        
        "Predictably, the LSB mode failed under": "Predictably, the LSB mode failed under comparable conditions. Exposing the LSB mode to MP3-128 kbps compression triggered a catastrophic 49.3% BER. The payload was unrecoverable. This is structurally inevitable. MP3 encoding inherently modifies temporal amplitude values to achieve psychoacoustic compression, instantly destroying delicate lower-bit structures. This behavioral asymmetry provides overwhelming empirical justification for our dual-mode routing logic. Critical text demands the resilience of the DWT-SVD pipeline. High-capacity LSB embedding must remain strictly confined to lossless PCM environments.",
        
        # Section 4.7
        "We recognize and document several structural": "We recognize several structural limitations inherent to the proposed framework. The spatial LSB engine possesses zero resilience against lossy transformations (MP3, AAC, sample rate conversion, aggressive amplitude normalization). It functions exclusively within lossless PCM boundaries. Asymmetrical stereo XOR masking inherently sacrifices mono-downmix compatibility. See Section 3.4.2 for the detailed design rationale. The cryptographic layer assumes a secure, out-of-band pre-shared key (PSK) exchange. We have not integrated an in-band key negotiation handshake. Both pipelines operate as offline, static batch processes. Real-time, continuous streaming latency has not been empirically quantified. Our steganalytic benchmarking tests against a 2019 CNN architecture (Lin et al. [16]). Evaluating this framework's resilience against complex, post-2022 attention-based or transformer networks remains a critical vector for future research. The current Python prototype requires uncompressed 16-bit PCM WAV inputs. Encoded source media necessitates manual decompression prior to payload insertion. The cryptographic module applies the ChaCha20 cipher independent of its Poly1305 authenticator. This provides confidentiality and excellent index permutation, but zero integrity verification. An active adversary could theoretically modify the stego-audio to induce undetected bit flips in the payload. Upgrading to a fully authenticated encryption scheme (ChaCha20-Poly1305 AEAD) is an imperative next step.",
        
        # Lists (remove them completely as they are bundled into prose now)
        "1. Decoupled Dual-Mode": "",
        "2. Deterministic Cryptographic": "",
        "3. Asymmetric Stereo Exploitation:": "",
        "4. Holistic Threat Defense:": "",
        "(1) The spatial LSB engine": "",
        "(2) Asymmetrical stereo XOR masking": "",
        "(3) The cryptographic layer assumes": "",
        "(4) Both pipelines currently operate": "",
        "(5) Our steganalytic benchmarking utilizes": "",
        "(6) The current Python prototype requires": "",
        "(7) The cryptographic module utilizes": "",
        
        # Section 5
        "This research introduces a bifurcated": "This research introduces a bifurcated, payload-adaptive audio steganography framework. It switches between a resilient DWT-SVD pipeline and an energy-adaptive LSB spatial engine, governed by bandwidth requirements. We present four core contributions. First, a psychoacoustically-aware, MSB-thresholded embedding algorithm secures a net independent capacity of 162.3 kbps. Second, an empirical analysis of QIM step-size boundaries reveals a 166x disparity between theoretical SVD drift predictions and actual acoustic behavior. Third, exhaustive Advanced PEAQ evaluation across the 70-track SQAM corpus establishes near-perfect acoustic transparency (mean ODG of -0.2 for LSB and -0.05 for DWT-SVD). Finally, an isolated ablation study confirms that 256-bit ChaCha20 index scrambling neutralizes a benchmark CNN classifier, dropping detection rates from 92.0% down to 51.4%.",
        
        "The DWT-SVD frequency engine guarantees": "The DWT-SVD frequency engine guarantees 1.25 KiB of resilient data storage. It sustains a 0% post-RS BER against MP3-128 kbps compression and 15 dB AWGN exposure. In contrast, the spatial LSB engine maximizes throughput (594.3 KiB per 30-second window) but is vulnerable to lossy compression (suffering a 49.3% BER under MP3-128). The LSB mode is strictly locked to lossless PCM distribution channels. Future work will explore the integration of content-aware deep learning models to dynamically govern embedding depth, alongside rigorous forensic testing against post-2022 neural steganalysis architectures."
    }

    modified_count = 0
    empty_paragraphs = []
    
    for i, p in enumerate(doc.paragraphs):
        p_text = p.text.strip()
        if not p_text: continue
        
        for key, new_text in replacements.items():
            if p_text.startswith(key):
                if new_text == "":
                    empty_paragraphs.append(p)
                else:
                    p.text = new_text
                    for run in p.runs:
                        run.font.name = 'Times New Roman'
                        run.font.size = Pt(11)
                modified_count += 1
                break

    for p in empty_paragraphs:
        p._element.getparent().remove(p._element)
        
    doc.save(output_path)
    print(f"Successfully modified {modified_count} paragraphs and saved as {output_path}")

if __name__ == '__main__':
    apply_v38()
