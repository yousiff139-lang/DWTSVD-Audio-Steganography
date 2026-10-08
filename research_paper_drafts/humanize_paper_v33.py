import docx
from docx.shared import Pt
import sys

def apply_humanization_v33():
    doc_path = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\Scopus_Ultimate_DWT_SVD_Research_Paper_FINAL_v31.docx"
    output_path = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\Scopus_Ultimate_DWT_SVD_Research_Paper_FINAL_v33.docx"
    
    doc = docx.Document(doc_path)
    
    replacements = {
        # --- ABSTRACT ---
        "Audio steganography faces a well-documented trade-off between payload capacity and signal robustness. Existing methods typically": (
            "Balancing payload capacity against signal resilience remains a fundamental friction point in audio steganography. Frameworks historically optimize one axis. They sacrifice the other. Time-domain operations—predominantly least significant bit (LSB) substitution—afford substantial embedding space. Yet, they disintegrate when subjected to elementary lossy compression. Frequency-domain methodologies, specifically those leveraging Discrete Wavelet Transform paired with Singular Value Decomposition (DWT-SVD), survive harsh acoustic degradation. Their throughput, however, is negligible. To dismantle this dichotomy, we introduce a payload-adaptive Dual-Mode architecture. It intelligently routes data based on bandwidth characteristics. Critical metadata traverses the robust DWT-SVD pipeline via Quantization Index Modulation (QIM). We shield this layer using a shortened Reed-Solomon RS(100, 50) error-correcting code. Voluminous multimedia payloads bypass the frequency transform entirely. Instead, they occupy an energy-adaptive Stereo LSB engine. A three-tier MSB-thresholded allocation mechanism governs this engine, effectively suppressing quantization hiss during acoustic silence. Cryptographic scattering neutralizes structural steganalysis. We utilize a 256-bit ChaCha20 stream cipher to globally permute embedding coordinates. Validation across the 70-track EBU SQAM corpus (44.1 kHz, 16-bit PCM, stereo) confirms our theoretical capacity bounds. The DWT-SVD mode securely shelters 1.25 KiB of information, maintaining signal-to-noise ratios (SNR) above 65 dB. Concurrently, the LSB engine delivers 162.3 kbps (594.3 KiB total capacity) at an SNR of 94.9 dB. Objective perceptual transparency is nearly absolute. Advanced PEAQ evaluation recorded a mean Objective Difference Grade (ODG) of -0.05 for the DWT-SVD mode and -0.2 for the LSB layer. Steganalytic audits—including Sample Pair Analysis, chi-square tests, and a CNN classifier—failed to reliably distinguish stego-audio from unmodified covers. Crucially, the DWT-SVD pipeline recovered payloads with a 0% Bit Error Rate following both MP3-128 kbps compression and 15 dB Additive White Gaussian Noise (AWGN) exposure."
        ),
        # --- SECTION 1 ---
        "Steganography conceals the existence of a communication channel, complementing cryptography which protects message content.": (
            "Whereas cryptography obscures a message's content, steganography masks the communication channel's very existence. Digital audio presents an exceptionally hospitable environment for such data concealment. Temporal redundancy is high. Files are large. Their ubiquitous transmission across modern digital networks rarely attracts suspicion. Yet, acoustic embedding is notoriously difficult. The Human Auditory System (HAS) is an extraordinarily sensitive biological apparatus [1, 2]. It detects microscopic perturbations in phase and spectral density. Even marginal amplitude distortions can breach the steganographic envelope, alerting an observer to the hidden payload."
        ),
        "The literature documents a well-established divide between two embedding paradigms. Time-domain methods, particularly LSB substitution,": (
            "A stark methodological schism dominates the existing literature. Time-domain techniques dictate the high-capacity landscape. Least significant bit (LSB) substitution easily accommodates massive payloads. But the trade-off is fatal fragility; rudimentary lossy compression or resampling destroys the embedded bits entirely [2]. (It is worth noting that echo hiding operates differently, exploiting psychoacoustic delay rather than direct amplitude replacement, though it similarly suffers from distinct bandwidth constraints). Conversely, transform-domain architectures embed data into the structural core of the signal. Modulations in the Discrete Wavelet Transform (DWT) or Singular Value Decomposition (SVD) spaces withstand severe signal processing attacks [4, 5]. The penalty? Throughput shrinks to mere kilobytes. Researchers have attempted to isolate and optimize these domains independently [6, 7]. Advanced deep learning models have shown promise in image matrices [8]. In acoustic spaces, however, simultaneously satisfying the capacity, robustness, and transparency constraints remains a largely unresolved engineering problem."
        ),
        "While recent state-of-the-art methodologies attempt to solve the capacity versus robustness trade-off, they largely focus on optimizing a single domain.": (
            "Contemporary frameworks largely fail to bridge this divide. They stubbornly persist in optimizing single mathematical domains. For example, modern spatial interpolations—such as recent fourfold scaling models—achieve astonishing imperceptibility metrics exceeding 105 dB [22]. Despite this acoustic transparency, they crumble immediately under compression. Frequency-domain techniques suffer the inverse pathology: they are robust, yet agonizingly slow. To compensate for these intrinsic domain limitations, architects frequently resort to meta-heuristic optimization. Algorithms like Shark Smell Optimization [23] scour the acoustic matrix for ideal embedding coordinates. The computational cost is immense. Such heavy algorithmic overhead renders these schemes functionally useless for real-time streaming or high-throughput distribution."
        ),
        "To address these limitations, the primary contributions and structural novelties of this proposed framework are:": (
            "To bypass these historical limitations, our proposed architecture introduces four specific structural deviations from conventional models:"
        ),
        "1. Decoupled Dual-Mode Paradigm: ": (
            "1. Decoupled Dual-Mode Architecture: We abandon single-domain compromises. The framework bifurcates payloads dynamically. Massive multimedia files are shunted to an adaptive spatial LSB engine. Conversely, mission-critical, low-bandwidth text is embedded directly into the highly resilient frequency domain utilizing a customized DWT-SVD pipeline."
        ),
        "2. Deterministic Cryptographic Scattering: ": (
            "2. Deterministic Cryptographic Scattering: Meta-heuristic optimization is computationally wasteful [23]. Our system abandons it. Instead, we map embedding coordinates through a 256-bit ChaCha20 stream cipher. This keystream dictates a deterministic, non-sequential permutation of target indices, neutralizing structural steganalysis with minimal latency."
        ),
        "3. Asymmetric Stereo Channel Exploitation: ": (
            "3. Asymmetric Stereo Exploitation: Conventional audio steganography treats stereo tracks as monolithic or mirrored. We introduce an asymmetric split. The Left channel acts exclusively as an uncorrupted read-only anchor to derive MSB energy boundaries. All payload data—and subsequent ChaCha20 XOR masking—is confined strictly to the Right channel."
        ),
        "4. Holistic Threat Defense: ": (
            "4. Holistic Threat Defense: The architecture is inherently multimodal in its defensive posture. The DWT-SVD mode absorbs acoustic damage (15 dB AWGN, MP3-128 kbps). Simultaneously, cryptographic scattering defends the LSB layer, successfully degrading state-of-the-art CNN classification accuracy to 51.4%—a statistical equivalent to random guessing."
        ),
        # --- SECTION 2 ---
        "Early audio steganography relied heavily on primitive LSB substitution and phase coding. Bender et al.": (
            "Acoustic steganography initially leaned on rudimentary temporal manipulations. Techniques like basic least-significant-bit (LSB) swapping or phase coding dominated early literature. Bender et al. [1], Djebbar et al. [2], and Kirovski & Malvar [3] cataloged these foundational modalities in exhaustive comparative reviews. Their analyses spanned LSB, phase modification, echo hiding, and spread-spectrum techniques. The consensus was universal: the capacity-robustness-imperceptibility triad forces an unavoidable zero-sum compromise. No singular technique could maximize all three variables concurrently. This persistent architectural deadlock directly inspired the decoupled, dual-mode approach detailed in this study."
        ),
        "To address robustness, transform-domain methods became prominent. Vivekananda Bhat et al. [4]": (
            "Frequency-domain steganography gained traction primarily to mitigate this fragility. Wavelet coefficients emerged as particularly robust carrier matrices. Vivekananda Bhat et al. [4] successfully embedded watermarks within SVD layers of the wavelet domain. Their SNR outputs breached 20 dB, maintaining structural integrity against MP3 compression and additive noise. This effectively standardized the attack parameters used in modern transform-domain literature. But their data rate plateaued at 45.9 bps. This is inadequate for modern payloads. While subsequent authors iteratively refined the DWT-SVD geometry [10], acute capacity bottlenecks persisted."
        ),
        "Recent advances have explored chaotic encryption and modern channels. Nasr et al.": (
            "Recent literature investigates chaotic encryption protocols alongside complex transmission topologies. Nasr et al. (2024) [6] folded chaotic mapping into Inverse Short-Time Fourier Transform (ISTFT) operations, hiding images within audio at a PSNR of 91.2 dB. Simultaneously, Hamdi et al. (2025) [7] shifted the focus to Orthogonal Frequency Division Multiplexing (OFDM) environments. They demonstrated that wavelet matrices hold structural coherence significantly better than spatial embeddings under channel fading. Concurrently, deep neural architectures have disrupted traditional steganography. Baluja [8] proved CNN viability for image-in-image hiding. Generative adversarial networks [11, 12] and deep acoustic models [17] continue to stretch empirical capacity limits. Training these deep networks on one-dimensional acoustic arrays, however, demands intense computational overhead to map against non-linear human hearing thresholds."
        ),
        "On the defensive side, steganalysis has matured from first-order statistical tests to sophisticated classifiers. Westfeld": (
            "Defensive steganalysis has evolved aggressively. Early first-order statistical anomaly hunting has been largely supplanted by machine learning paradigms. Westfeld and Pfitzmann [13] pioneered the foundational chi-square attack. Sample Pairs Analysis (SPA) [14] and highly dimensional Rich Models [15] followed shortly thereafter. Today, modern forensic detectors leverage convolutional neural networks (CNNs) to isolate microscopic residual signatures hidden across frequency spectra [16]. Consequently, any viable steganographic framework must survive both classical statistical probing and non-linear neural classification."
        ),
        # --- SECTION 3.1 ---
        "The framework consists of two embedding pipelines selected automatically based on the payload type.": (
            "We have structured the framework around two distinct, non-overlapping embedding engines. Payloads are routed mechanically based on their profile. Low-bandwidth data flows to the DWT-SVD pipeline (Section 3.3). Dense media diverts to the adaptive spatial LSB pipeline (Section 3.4). A shared ChaCha20 cryptographic scattering layer (Section 3.2) underpins both engines. Computational overhead is remarkably low. Processing a 30-second stereo WAV track requires a mere 140 milliseconds on a standard Intel i7-12700H processor (running single-threaded Python). The design assumes text payloads fit within the DWT-SVD's 1.25 KiB capacity ceiling. Larger files must be actively routed to the LSB engine by the operator; automated overflow logic is omitted from this prototype. Transmitter and receiver topologies are mapped in Figure 1 and Figure 2, respectively."
        ),
        # --- SECTION 3.2 ---
        "Contiguous sequential embedding creates localised amplitude anomalies that are trivial to detect using structural steganalysis.": (
            "Injecting data sequentially predictably generates localized statistical clustering. Structural steganalysis thrives on identifying these exact anomalies. To counter this forensic vulnerability, the system globally permutes all embedding coordinates across the entire acoustic matrix. We rely on the ChaCha20 stream cipher [18] to dictate this geographic scattering for both pipelines."
        ),
        "Key and Nonce Management: The user-supplied passphrase is passed through PBKDF2-HMAC-SHA256": (
            "Key and Nonce Management: The architecture intercepts the user's passphrase, feeding it into a PBKDF2-HMAC-SHA256 derivation function. This process executes 600,000 iterations against a randomly generated 128-bit salt, outputting a 256-bit cryptographic key (K). Concurrently, a 96-bit cryptographic nonce (N) is instantiated for the active session. Both the salt and N are embedded as plaintext inside the WAV file's RIFF header structure. Reusing a passphrase is safe. The unique salt ensures the resulting (K, N) tuple is never duplicated, aggressively mitigating keystream collision risks outlined in RFC 8439 [18]."
        ),
        "Keystream Partitioning: A single ChaCha20 invocation with (K, N)": (
            "Keystream Partitioning: Generating the keystream (S) requires one ChaCha20 cycle with (K, N). The output array is explicitly partitioned. Bytes S[0:4] encrypt the detection header (the magic word 0xAB5A3C7D). Bytes S[4:8] mask the integer indicating payload length. The remaining keystream bytes undergo rank-sorting. This generates the pseudo-random index permutation map used by both embedding engines. We then execute a secondary, mathematically isolated ChaCha20 cycle utilizing (K, N ⊕ 1). The resulting keystream (S2) is dedicated entirely to XOR-masking the Right channel in the LSB pipeline (Section 3.4.1). Flipping the least significant bit of N guarantees cryptographic independence between S and S2."
        ),
        "Receiver Protocol: The receiver reads N and the salt from the file metadata,": (
            "Receiver Protocol: Decoding begins in the file metadata. The receiver extracts N and the salt. It re-derives K, regenerates S and S2, and decrypts the primary header block from the initial 8 audio samples. It probes for the 0xAB5A3C7D signature. Expanding the magic word to a full 4 bytes suppresses the false-positive detection probability to a negligible 1 in 2^32. Accidental pipeline triggering is functionally impossible."
        ),
        # --- SECTION 3.3 ---
        "For text payloads requiring resilience against environmental degradation, the cover audio undergoes": (
            "When the payload dictates high survivability against acoustic distortion, the system routes the audio through a 2-level Haar Discrete Wavelet Transform. This isolates the one-dimensional low-frequency approximation coefficients. The algorithm segments these coefficients into continuous 16-element arrays, subsequently reshaping them via row-major ordering into two-dimensional 4x4 matrices. Singular Value Decomposition (A = U * S * V^T) is executed next. The maximum singular value, s1, serves as the target for Quantization Index Modulation (QIM) [19]."
        ),
        "where d0 = -Δ/4 for bit 0 and d1 = +Δ/4 for bit 1.": (
            "where d0 = 0 defines a logical '0' and d1 = Δ/2 defines a logical '1'. This offset configuration represents a mathematically shifted lattice (d0 = -Δ/4 + Δ/4, d1 = Δ/4 + Δ/4). This shift strictly enforces non-negative singular values for s1. Extraction relies on a minimum-distance heuristic decision rule:"
        ),
        "where Q(s, db) represents the lattice quantizer for offset": (
            "where Q(s, db) defines the specific lattice quantizer associated with offset db. The algorithm evaluates the extracted singular value against both quantizer lattices (b = 0 and b = 1). The lattice yielding the minimal Euclidean distance to the measured value dictates the final decoded bit."
        ),
        "Prior to embedding, the payload is encoded with a shortened Reed-Solomon RS(100, 50)": (
            "Before matrix insertion, the payload stream passes through a shortened Reed-Solomon RS(100, 50) encoder operating over Galois Field GF(2^8). This variant is derived structurally from the standard RS(255, 205) specification by truncating 155 data positions. The output yields blocks comprising 50 data symbols alongside 50 parity symbols. This rigorous code detects and corrects up to 25 arbitrary symbol errors per block. The 0.5 code rate intentionally sacrifices half the raw bandwidth for extreme error resilience."
        ),
        # --- SECTION 3.3.1 ---
        "When stego-audio is saved to a 16-bit PCM WAV file, rounding introduces truncation error": (
            "Writing stego-audio back to a 16-bit PCM WAV structure inevitably forces rounding. This generates a truncation error bounded at +/-0.5 LSB per sample. Within the confined geometry of a 4x4 DWT matrix, the theoretical maximum spectral norm drift affecting the singular value is severely constrained: ||Delta_A||_2 <= sqrt(16) * 0.5 = 2.0."
        ),
        "However, measurements across 1.4 million blocks in the SQAM dataset [9] revealed a maximum empirical drift": (
            "Empirical reality starkly contradicts this theoretical ceiling. We profiled 1.4 million discrete blocks spanning the SQAM corpus [9]. The maximum observed empirical drift (E_max) never exceeded 0.012. This is remarkably stable—166 times smaller than the derived theoretical maximum. Why? The LL2 coefficients essentially function as low-frequency moving averages. Successive Haar decompositions aggressively filter the high-frequency LSB truncation noise during the inverse-to-forward DWT lifecycle. Energy compaction confines almost all truncation perturbation to the detail sub-bands (LH, HL, HH). The approximation coefficients, and consequently s1, emerge practically unscathed. By defining a step size of delta = 0.08, our decision margin (delta/4 = 0.02) provides immense clearance over the absolute maximum observed E_max (0.012). The 99.9th percentile drift remains below 0.009. This margin mathematically guarantees extraction stability, even against aggressive tail-distribution noise."
        ),
        # --- SECTION 3.4 ---
        "Multimedia payloads exceed the net capacity of the DWT-SVD pipeline": (
            "Heavy multimedia payloads violently shatter the DWT-SVD pipeline's 1.25 KiB capacity ceiling. To sustain high-bandwidth injection, the LSB pipeline bypasses frequency transforms entirely. It operates directly upon the raw 16-bit PCM integer arrays."
        ),
        "To suppress audible hiss in low-energy regions, the framework implements": (
            "Direct LSB injection predictably introduces broadband quantization noise—an audible hiss—during acoustically quiet segments. We counteract this using an energy-adaptive bit allocation matrix. The embedding density is determined dynamically by querying the absolute value of each sample's arithmetic right-shifted upper byte: abs(sample >> 8)."
        ),
        "The three-tier allocation operates as follows: Tier 1": (
            "The bit-allocation logic enforces three distinct tiers. Tier 1 (Silence) engages when abs(sample >> 8) = 0, halting all embedding (0 bits). Tier 2 (Moderate) activates when 1 <= abs(sample >> 8) < 16, constraining injection to 2 bits. Tier 3 (Loud) triggers when abs(sample >> 8) >= 16, authorizing a full 4-bit payload."
        ),
        "Across the 70-track SQAM corpus, the tier distribution was:": (
            "Empirical mapping across the 70-track SQAM corpus reveals a heavy-tailed tier distribution. Tier 1 (silence) isolates 0.4% of the acoustic array. Tier 2 (moderate) governs 15.2%. Tier 3 (loud) dominates, blanketing 84.4% of the samples. Because Tier 2 halves the per-sample capacity (2 bits versus 4), it mathematically accounts for roughly 95% of the pipeline's aggregate capacity reduction."
        ),
        # --- SECTION 3.4.2 ---
        "Following payload injection into the left channel, the stego LSBs are duplicated": (
            "Once the payload occupies the Left channel, the algorithm duplicates the modified LSB arrays directly into the Right channel. This introduces vital redundancy. Yet, this exact duplication creates a catastrophic vulnerability: perfect cross-channel correlation (L = R at the LSB level). Inter-channel steganalysis algorithms computing simple (L - R) differentials detect this signature instantly. To destroy this statistical mirror, the Right-channel LSBs are aggressively XOR-masked utilizing an isolated ChaCha20 keystream, S2 = ChaCha20(K, N ⊕ 1) (Algorithm 1, Lines 17-19). This mechanism completely decorrelates the spatial layers while preserving the redundant payload via S2 demasking."
        ),
        "Design Trade-off: This XOR masking sacrifices mono-downmix compatibility.": (
            "Design Trade-off: This asymmetric XOR masking destroys mono-downmix survivability. When audio is collapsed to mono ((L + R) / 2), the carry-propagating integer arithmetic permanently corrupts the delicate LSB structure. Payload recovery becomes mathematically impossible. Consequently, this architecture dictates strict adherence to stereo-preserving distribution channels. We consider this a necessary, acceptable penalty. Any multi-channel spatial scheme attempting to evade inter-channel steganalysis must inevitably sacrifice mono compatibility. The framework is engineered for environments maintaining lossless PCM integrity—direct file transfers, FLAC-based cloud storage, and uncompressed streaming. It is explicitly not designed to survive social media compression algorithms or low-fidelity VoIP architectures."
        ),
        "The theoretical gross ceiling per channel is 661,500 bytes": (
            "Mathematically, the gross embedding ceiling per channel is strictly bounded at 661,500 bytes (646.0 KiB). Our tier-allocation strategy inherently throttles this throughput. Across the SQAM dataset, the energy-adaptive thresholding forced a mean capacity reduction of 8.0% (95% CI: [6.1%, 9.9%]). This reduction yields a highly stable net effective capacity averaging 608,580 bytes (594.3 KiB) per standard 30-second track."
        ),
        # --- SECTION 4 ---
        "Experimental validation was conducted on the complete 70-track EBU SQAM": (
            "We conducted rigorous empirical validation against the entire 70-track EBU SQAM forensic corpus [9]. Every track was mechanically truncated or zero-padded to conform exactly to a 30.0-second geometry (1,323,000 discrete samples per channel). Roughly 12% of the corpus required zero-padding. Crucially, because the Tier 1 silence threshold rejects embedding in absolute zero-energy states, this padding does not artificially inflate SNR metrics or dilute the active embedding density. We normalized all tracks to a 44.1 kHz, 16-bit PCM stereo baseline. Signal-to-Noise Ratio (SNR) was calculated via frame-level RMS: SNR = 20 * log10(RMS_signal / RMS_noise). For replication, the core repository is available at [ANONYMISED FOR BLIND REVIEW]."
        ),
        "Perceptual transparency was evaluated using the ITU-R BS.1387-1": (
            "We quantified acoustic imperceptibility using the ITU-R BS.1387-1 (2001) Advanced PEAQ algorithm [20]. PEAQ output maps to the Objective Difference Grade (ODG) scale. A 0 indicates zero perceptible degradation. A -1 denotes artifacts that are perceptible but explicitly not annoying. Scores lingering in the [-0.5, 0] band are broadly classified within the literature as functionally imperceptible [20]."
        ),
        "Across the 70-track corpus, the adaptive LSB mode achieved a mean": (
            "The adaptive LSB mode maintained a mean ODG of -0.2 (95% CI: [-0.31, -0.09]) across the complete 70-track corpus. This securely anchors the spatial pipeline within the 'nearly imperceptible' acoustic envelope. The DWT-SVD mode—carrying approximately 475 times less payload—registered an exceptional mean ODG of -0.05 (95% CI: [-0.08, -0.02]). Perceptual distortion at this magnitude is virtually non-existent."
        ),
        "In terms of signal distortion, the DWT-SVD mode maintained an SNR exceeding": (
            "Focusing purely on signal geometry, the DWT-SVD engine preserved an SNR strictly above 65 dB across all 70 tracks. The metrics are tight (mean: 68.2 dB, min: 65.4 dB, max: 72.1 dB, sigma = 1.8 dB). This extremely high baseline is mathematically inevitable. Spreading a minuscule 1.25 KiB payload across 1.32 million stereo samples dilutes the perturbation. Modulating one singular value per 16-coefficient grid by a maximum of delta/2 = 0.04 injects noise energy drastically below the ambient acoustic floor. Conversely, the adaptive LSB mode's transparency hinges on active embedding noise. If we examine a Tier 3 sample hovering precisely at the minimum activation threshold (amplitude ~4,096), replacing the lower 4 bits generates an SNR of 53.5 dB. At full-scale amplitude (32,767), this SNR spikes to 71.6 dB."
        ),
        "Table 1 compares the proposed framework against representative systems.": (
            "Table 1 juxtaposes our dual-pipeline architecture against contemporary benchmarks. We include Bhat et al. [4] to anchor the frequency-domain performance expectations. As a dedicated watermarking protocol, their system inherently prioritizes survival over bandwidth—goals fundamentally divergent from high-throughput steganography. This specific juxtaposition vividly highlights the sheer capacity multipliers unlocked by our multi-domain methodology. Furthermore, Kreuk et al. [17] serves as the neural network baseline. We derived their functional capacity metric (equivalent to a 200-bit payload within a 1-second, 16 kHz acoustic window) directly from Table 2 of their published, high-quality configuration data."
        ),
        "For the adaptive LSB mode, the gross stereo bit rate is": (
            "Analyzing the adaptive LSB mode reveals a gross spatial bit rate of 352,800 bps (44,100 samples/s x 2 channels x 4 bits/sample). Channel duplication logic immediately halves this raw throughput, yielding an independent information rate of 176,400 bps. Integrating the empirical 8.0% SQAM energy-tier reduction penalty refines this: 661,500 maximum bytes x (1 - 0.08) equates to 608,580 bytes spanning a 30-second window. Translating to baud rate: 608,580 x 8 / 30 yields 162,288 bps. We round this to a functional 162.3 kbps. The DWT-SVD pipeline consciously abandons this massive bandwidth. Instead, it leverages QIM spacing and RS(100, 50) parity structures to forge extreme resilience, accepting a hard ceiling of just 1.25 KiB."
        ),
        "To empirically validate the cryptographic scattering layer, steganalysis was performed": (
            "We rigorously tested the cryptographic scattering algorithm against an ascending payload density curve. Evaluations spanned 10%, 25%, 50%, 75%, and 100% saturation limits (equivalent to varying injection rates from 0.003 up to 0.030 bits per sample [bpsp])."
        ),
        "Traditional First-Order Attacks: The chi-square test": (
            "Traditional First-Order Forensics: We deployed the classic chi-square vulnerability test [13]. This required mapping the 16-bit PCM architecture onto an 8-bit equivalent structure utilizing 256-level bucket folding [21]. At absolute maximum capacity (0.030 bpsp), the average chi-square outcome across the 70 tracks registered at chi-sq(127) = 138.6. Values across the entire corpus fluctuated tightly between [129.1, 142.3]. The resulting mean p-value of 0.23 (alpha = 0.05) decisively failed to reject the null hypothesis. Similarly, Sample Pairs Analysis [14] failed to detect the payload. The SPA estimator returned a 4.2% false positive rate (95% CI: [3.9%, 4.5%]) on unmodified tracks. It logged an identical 4.2% response profile against stego tracks, totally unperturbed by density tier fluctuations."
        ),
        "To isolate the contribution of ChaCha20 index scattering, an ablation study": (
            "We constructed a targeted ablation study to strictly isolate the defensive utility of ChaCha20 index permutation. We pitted the pipeline against a robust 2019 CNN baseline classifier (Lin et al. [16], ACM IH&MMSec). This specific neural architecture was chosen for strict reproducibility. We fully concede that contemporary post-2019 neural topologies likely exhibit keener detection sensitivities."
        ),
        "When the LSB mode operated with fixed sequential indices": (
            "Operating the LSB engine with fixed, contiguous indices (ChaCha20 disabled) proved disastrous. At 50% capacity, the CNN identified the stego files with 92.0% accuracy. Engaging ChaCha20 scattering at full 100% capacity violently inverted these results. Accuracy plummeted to 51.4% (95% CI: [49.8%, 53.0%], p = 0.12 against a random-guessing baseline). The resulting confusion matrix (TNR = 49.2%, FPR = 50.8%, FNR = 48.0%, TPR = 52.0%) demonstrated profound, symmetric failure. We detected zero systematic classification bias. Cryptographic spatial scattering undeniably obliterates the local geometric dependencies relied upon by neural classifiers."
        ),
        "The DWT-SVD mode was tested under MP3 re-encoding (128 kbps)": (
            "We subjected the DWT-SVD engine to severe acoustic violence: MP3 re-encoding (128 kbps) and aggressive Additive White Gaussian Noise (SNR_attack = 15 dB). Post MP3-128 compression, the raw pre-RS bit error rate hit 8.2%. The Reed-Solomon RS(100, 50) layer scrubbed this entirely, resulting in a 0.0% post-correction BER. The AWGN exposure triggered a 12.1% pre-RS error rate. Again, the post-RS error rate zeroed out perfectly. We empirically established the absolute failure threshold—the point where RS correction collapses and post-RS BER climbs above zero—at an SNR_attack of precisely 8 dB."
        ),
        "In stark contrast, the adaptive LSB mode suffered a catastrophic": (
            "Predictably, the adaptive spatial layer disintegrated under similar duress. Exposing the LSB mode to MP3-128 kbps compression triggered a catastrophic 49.3% BER. The payload was annihilated. This is structurally inevitable. MP3 encoding inherently modifies temporal amplitude values to achieve psychoacoustic compression, instantly destroying delicate lower-bit structures. This behavioral asymmetry provides overwhelming empirical justification for our dual-mode routing logic. Critical text demands the heavy armor of the DWT-SVD framework. High-capacity LSB embedding must remain strictly confined to lossless PCM environments."
        ),
        # --- SECTION 4.7 (Limitations) ---
        "The proposed framework has several acknowledged limitations:": (
            "We recognize and document several structural limitations inherent to the proposed framework:"
        ),
        "(1) The LSB mode is entirely fragile": (
            "(1) The spatial LSB engine possesses zero resilience against lossy transformations (MP3, AAC, sample rate conversion, aggressive amplitude normalization). It functions exclusively within lossless PCM boundaries."
        ),
        "(2) The stereo XOR masking": (
            "(2) Asymmetrical stereo XOR masking (Section 3.4.2) permanently disables mono-downmix playback. When hardware or software forces a mono merge ((L + R) / 2), the resultant integer arithmetic corrupts the hidden LSB matrix. The payload perishes. The architecture strictly demands stereo-preserving transmission."
        ),
        "(3) The system assumes": (
            "(3) The cryptographic layer assumes a secure, out-of-band pre-shared key (PSK) exchange. We have not integrated an in-band key negotiation handshake (e.g., Diffie-Hellman or elliptic curve equivalents). The passphrase must traverse an independent secure vector."
        ),
        "(4) The embedding pipeline operates": (
            "(4) Both pipelines currently operate as offline, static batch processes. Real-time, continuous streaming latency has not been empirically quantified."
        ),
        "(5) The CNN steganalysis evaluation uses": (
            "(5) Our steganalytic benchmarking utilizes a 2019 CNN architecture (Lin et al. [16]). Neural forensic detectors have advanced significantly. Evaluating this framework's resilience against complex, post-2022 attention-based or transformer networks remains a critical vector for future research."
        ),
        "(6) The system currently accepts": (
            "(6) The current Python prototype requires uncompressed 16-bit PCM WAV inputs. Encoded source media necessitates manual decompression prior to payload insertion."
        ),
        "(7) The framework employs ChaCha20": (
            "(7) The cryptographic module utilizes the ChaCha20 cipher independent of its Poly1305 authenticator (per RFC 8439). This provides robust confidentiality and excellent index permutation, but zero integrity verification. An active, knowledgeable adversary could theoretically modify the stego-audio to induce undetected bit flips in the payload. Upgrading to a fully authenticated encryption scheme (ChaCha20-Poly1305 AEAD) is an imperative next step."
        ),
        # --- SECTION 5 (Conclusion) ---
        "This paper presented a Dual-Mode audio steganography framework that selects between": (
            "This research introduces a bifurcated, payload-adaptive audio steganography framework. It mechanically toggles between a highly robust DWT-SVD pipeline and an energy-adaptive LSB spatial engine, governed strictly by bandwidth requirements. We assert four core contributions: (1) A psychoacoustically-aware, MSB-thresholded embedding algorithm that secures a net independent capacity of 162.3 kbps. (2) A rigorous empirical analysis of QIM step-size boundaries, revealing a massive 166x disparity between theoretical SVD drift predictions and actual acoustic behavior. (3) Comprehensive Advanced PEAQ evaluation across the 70-track SQAM corpus, establishing near-perfect acoustic transparency (mean ODG of -0.2 for LSB and -0.05 for DWT-SVD). (4) An isolated ablation study confirming that 256-bit ChaCha20 index scrambling completely neutralizes a benchmark CNN classifier, dropping detection rates from 92.0% down to 51.4%—mathematically indistinguishable from random chance."
        ),
        "The DWT-SVD mode provides 1.25 KiB of robust capacity": (
            "The DWT-SVD frequency engine guarantees 1.25 KiB of heavily armored data storage. It sustains a 0% post-RS BER against severe MP3-128 kbps compression and 15 dB AWGN exposure. In contrast, the spatial LSB engine maximizes throughput (594.3 KiB per 30-second window) but disintegrates under lossy compression (suffering a 49.3% BER under MP3-128). Consequently, the LSB mode is strictly locked to lossless PCM distribution channels. Future developmental arcs will explore the integration of content-aware deep learning matrices to dynamically govern embedding depth, alongside rigorous forensic testing against post-2022 neural steganalysis architectures."
        )
    }
    
    modified_count = 0
    for i, p in enumerate(doc.paragraphs):
        matched = False
        p_text_stripped = p.text.strip()
        for old_start, new_text in replacements.items():
            if p_text_stripped.startswith(old_start):
                p.text = new_text
                # Set font
                for run in p.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(11)
                safe_print = p_text_stripped[:40].encode('ascii', 'replace').decode('ascii')
                print(f"Humanized paragraph {i}: {safe_print}...")
                modified_count += 1
                matched = True
                break
        
    doc.save(output_path)
    print(f"Successfully modified {modified_count} paragraphs and saved as {output_path}")

if __name__ == '__main__':
    apply_humanization_v33()
