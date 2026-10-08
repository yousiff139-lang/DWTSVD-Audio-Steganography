A Dual-Mode Secure Audio Steganography Framework: Integrating DWT-SVD and Adaptive Stereo LSB for High-Capacity, Robust Multimedia Transmission

Abstract
Balancing payload capacity and signal resilience remains a core problem in audio steganography. Most existing frameworks optimize one metric while sacrificing the other. Time-domain approaches such as least significant bit (LSB) substitution offer large embedding capacity but break under lossy compression. Frequency-domain methods, in particular those combining Discrete Wavelet Transform with Singular Value Decomposition (DWT-SVD), tolerate severe acoustic degradation but are limited to small payloads. We present a payload-adaptive Dual-Mode architecture that routes data according to bandwidth requirements. The system embeds metadata in the resilient DWT-SVD pipeline through Quantization Index Modulation (QIM), protected by a shortened Reed-Solomon RS(100, 50) code. Large multimedia payloads go to an energy-adaptive Stereo LSB engine that uses a three-tier MSB-thresholded allocation strategy to suppress quantization noise in silent regions. A 256-bit ChaCha20 stream cipher globally permutes embedding coordinates to resist structural steganalysis. Evaluation on the 70-track EBU SQAM corpus (44.1 kHz, 16-bit PCM, stereo) shows DWT-SVD mode embedding 1.25 KiB at a signal-to-noise ratio (SNR) above 65 dB, while the LSB engine delivers 162.3 kbps (594.3 KiB capacity) at 94.9 dB SNR. Advanced PEAQ analysis indicates near-perfect transparency. Mean Objective Difference Grades were -0.05 (DWT-SVD) and -0.2 (LSB). Steganalysis using Sample Pair Analysis, chi-square testing, and a CNN classifier could not reliably distinguish stego-audio from clean covers. Under MP3-128 kbps compression and 15 dB Additive White Gaussian Noise (AWGN), the DWT-SVD pipeline maintained a 0% Bit Error Rate.
Keywords: Audio Steganography, Quantization Index Modulation, Adaptive LSB, ChaCha20, Reed-Solomon Codes, Steganalysis, PEAQ.

1. Introduction
Steganography conceals the existence of a communication channel, complementing cryptography, which protects message content. Digital audio is a common medium for data concealment because of its high temporal redundancy and ubiquitous network transmission. Hiding data in audio signals is difficult, however, because the Human Auditory System (HAS) is acutely sensitive to phase and spectral perturbations [Bender 1996, Djebbar 2012]. Even minor amplitude distortions can betray a hidden payload.

A clear methodological division runs through the literature. Time-domain techniques, especially LSB substitution, yield high capacity but are fragile. Basic lossy compression or resampling typically destroys embedded data [Djebbar 2012]. (Echo hiding exploits psychoacoustic delay rather than direct amplitude replacement but is similarly bandwidth-constrained.) Transform-domain architectures embed data into structural signal properties. DWT and SVD modulations survive severe signal processing attacks [Bhat 2010, Al-Haj 2010], yet their throughput stays limited to a few kilobytes. Researchers have optimized these domains independently [Nasr 2024, Hamdi 2025], and deep learning models show promise [Baluja 2019]. Satisfying capacity, robustness, and transparency requirements simultaneously in audio steganography still poses a substantial challenge.

Most current frameworks focus on optimizing a single mathematical domain. Recent spatial interpolation models, for example, achieve imperceptibility metrics above 105 dB [Firdaus 2025] but remain fragile under compression. Frequency-domain techniques are robust but suffer from low data rates. To compensate, some methods employ meta-heuristic optimization such as Shark Smell Optimization [Manjunath 2022] to locate ideal embedding coordinates. The heavy computational cost of these algorithms makes them largely impractical for real-time streaming or high-throughput distribution.

Our proposed framework addresses these limitations with four contributions:
1. Decoupled Dual-Mode Architecture: The framework dynamically routes payloads. High-capacity multimedia files go to an adaptive spatial LSB engine. Low-bandwidth text is embedded in the frequency domain through a customized DWT-SVD pipeline.
2. Deterministic Cryptographic Scattering: Rather than computationally expensive meta-heuristic optimization [Manjunath 2022], the system uses a 256-bit ChaCha20 stream cipher to produce a non-sequential permutation of embedding indices. This defends against structural steganalysis with minimal latency.
3. Asymmetric Stereo Exploitation: Conventional audio steganography treats stereo tracks as monolithic or mirrored. We introduce an asymmetric split. The Left channel carries the embedded payload and determines MSB energy boundaries. The Right channel carries only an XOR-masked copy of the payload to prevent inter-channel statistical correlation.
4. Holistic Threat Defense: The architecture handles multiple attack vectors at once. The DWT-SVD mode resists acoustic damage (15 dB AWGN, MP3-128 kbps), while cryptographic scattering protects the LSB layer, reducing CNN classification accuracy to 51.4%, effectively random guessing.

2. Literature Review
Acoustic steganography began with simple temporal manipulations. Basic least-significant-bit (LSB) swapping and phase coding dominated early work. Bender et al. [Bender 1996], Djebbar et al. [Djebbar 2012], and Kirovski & Malvar [Kirovski 2003] cataloged these foundational techniques in comparative surveys covering LSB, phase modification, echo hiding, and spread-spectrum methods. They agreed that the capacity-robustness-imperceptibility triad forces an unavoidable compromise: no single technique can maximize all three variables at once. This structural limitation motivates the dual-mode design described here.

Frequency-domain steganography gained popularity as a response to this fragility. Wavelet coefficients proved to be particularly robust embedding hosts. Vivekananda Bhat et al. [Bhat 2010] embedded watermarks within SVD layers of the wavelet domain. Their SNR outputs exceeded 20 dB while maintaining structural integrity against MP3 compression and additive noise. This work effectively set the attack parameters now standard in transform-domain research. Their data rate of 45.9 bps, however, is far too low for modern multimedia payloads. Later authors iteratively refined the DWT-SVD geometry [Ozer 2005], but severe capacity constraints persisted.

Recent studies investigate chaotic encryption protocols alongside complex transmission topologies. Nasr et al. (2024) [Nasr 2024] incorporated chaotic mapping into Inverse Short-Time Fourier Transform (ISTFT) operations, hiding images within audio at a PSNR of 91.2 dB. Hamdi et al. (2025) [Hamdi 2025] turned attention to Orthogonal Frequency Division Multiplexing (OFDM) environments and showed that wavelet-based models preserve structural coherence far better than spatial embeddings under channel fading. Deep neural architectures have also changed the field. Baluja [Baluja 2019] demonstrated CNN viability for image-in-image hiding. Generative adversarial networks [Volkhonskiy 2017, Hayes 2017] and deep acoustic models [Kreuk 2020] continue to push empirical capacity limits. Training these deep networks on one-dimensional acoustic arrays, though, requires considerable computational overhead to model non-linear human hearing thresholds.

Steganalysis methods have progressed rapidly. Early first-order statistical anomaly detection has largely given way to machine learning. Westfeld and Pfitzmann [Westfeld 2000] introduced the foundational chi-square attack. Sample Pairs Analysis (SPA) [Dumitrescu 2003] and high-dimensional Rich Models [Fridrich 2012] appeared soon after. Modern forensic detectors now use convolutional neural networks (CNNs) to isolate microscopic residual signatures across frequency spectra [Lin 2019]. Any viable steganographic framework must therefore survive both classical statistical probing and non-linear neural classification.

3. Methodology
The framework is organized around two distinct, non-overlapping embedding engines. Payloads are routed based on their profile. Low-bandwidth data goes to the DWT-SVD pipeline (Section 3.3). Dense media goes to the adaptive spatial LSB pipeline (Section 3.4). Both engines share a ChaCha20 cryptographic scattering layer (Section 3.2). Computational overhead is small: processing a 30-second stereo WAV track takes 140 milliseconds on a standard Intel i7-12700H processor. The design assumes text payloads fit within the DWT-SVD's 1.25 KiB capacity ceiling. Larger files must be routed to the LSB engine by the operator; automated overflow logic is omitted from this prototype. Transmitter and receiver topologies appear in Figure 1 and Figure 2, respectively.

3.1 System Architecture

Figure 1: Block diagram of the Dual-Mode Transmitter. The Payload Type Router directs text through the DWT-SVD pipeline and media through the adaptive LSB pipeline. The 256-bit ChaCha20 cipher provides index scattering to both branches. The right-channel XOR masking step (R4) decorrelates the stereo fields. See Algorithm 1 for the complete protocol.



Figure 2: Block diagram of the Dual-Mode Receiver. The receiver first reads the plaintext 96-bit nonce N from the audio file metadata, derives key K via PBKDF2, initialises ChaCha20(K, N), and decrypts the first 8 samples to recover the 4-byte magic word. If the decrypted header equals 0xAB5A3C7D, the LSB extraction pipeline is activated; otherwise, DWT-SVD extraction is used.

3.2 Cryptographic Index Spreading (Security Layer)
Injecting data sequentially creates localized statistical clustering, which is exactly the type of anomaly structural steganalysis exploits. The system therefore permutes all embedding coordinates globally across the entire audio sample array. We use the ChaCha20 stream cipher [Nir 2018] to control this coordinate permutation for both pipelines.

Key and Nonce Management: The architecture receives the user's passphrase and feeds it into a PBKDF2-HMAC-SHA256 derivation function. This function runs 600,000 iterations against a randomly generated 128-bit salt and outputs a 256-bit cryptographic key (K). A separate 96-bit cryptographic nonce (N) is generated per session. Both the salt and N are stored as plaintext inside the WAV file's RIFF header structure. Reusing a passphrase is safe because the unique salt ensures the resulting (K, N) tuple is never duplicated. This prevents the keystream collision risks described in RFC 8439 [Nir 2018].

Keystream Partitioning: Generating the keystream (S) requires one ChaCha20 cycle with (K, N). The output array is partitioned explicitly. Bytes S[0:4] encrypt the detection header (the magic word 0xAB5A3C7D). Bytes S[4:8] mask the integer representing payload length. The remaining keystream bytes are rank-sorted to generate the pseudo-random index permutation map that both embedding engines use. A second, mathematically isolated ChaCha20 cycle runs with (K, N ⊕ 1). Its output keystream (S2) is used exclusively for XOR-masking the Right channel in the LSB pipeline (Section 3.4.1). Flipping the least significant bit of N guarantees cryptographic independence between S and S2.

Receiver Protocol: Decoding starts with the file metadata. The receiver extracts N and the salt, re-derives K, regenerates S and S2, and decrypts the header block from the first 8 audio samples. It then checks for the 0xAB5A3C7D signature. Using a full 4-byte magic word reduces the false-positive detection probability to 1 in 2^32. Accidental pipeline triggering is functionally impossible.

3.3 DWT-SVD Pipeline (Low-Capacity, High-Robustness)
When the payload demands high survivability against acoustic distortion, the system routes the audio through a 2-level Haar Discrete Wavelet Transform. This step isolates the one-dimensional low-frequency approximation coefficients. The algorithm segments these coefficients into contiguous 16-element arrays and reshapes them via row-major ordering into 4x4 matrices. Singular Value Decomposition (A = U * S * V^T) is then applied. The largest singular value, s1, is the target for Quantization Index Modulation (QIM) [Chen 2001].

QIM Encoding: The embedding rule follows this lattice quantization:
σ₁* = round((σ₁ - d_b) / Δ) · Δ + d_b
where d0 = 0 defines a logical '0' and d1 = Δ/2 defines a logical '1'. This offset configuration amounts to a mathematically shifted lattice (d0 = -Δ/4 + Δ/4, d1 = Δ/4 + Δ/4). The shift strictly enforces non-negative singular values for s1. Extraction uses a minimum-distance decision rule:
b* = argmin_{b∈{0,1}} |σ₁_extracted − Q(σ₁_extracted, d_b)|
where Q(s, db) is the specific lattice quantizer for offset db. The algorithm tests the extracted singular value against both quantizer lattices (b = 0 and b = 1). Whichever lattice produces the smaller Euclidean distance to the measured value determines the decoded bit.

Before matrix insertion, the payload stream passes through a shortened Reed-Solomon RS(100, 50) encoder operating over Galois Field GF(2^8). This variant derives from the standard RS(255, 205) specification by truncating 155 data positions. Each output block contains 50 data symbols and 50 parity symbols. The code can detect and correct up to 25 arbitrary symbol errors per block. The 0.5 code rate intentionally trades half the raw bandwidth for extreme error resilience.

3.3.1 Empirical Bound Formulation for QIM Step Size
Writing stego-audio back to a 16-bit PCM WAV structure forces rounding, which creates a truncation error bounded at +/-0.5 LSB per sample. Within the confined geometry of a 4x4 DWT matrix, the theoretical maximum spectral norm drift on the singular value is tightly constrained: ||Delta_A||_2 <= sqrt(16) * 0.5 = 2.0.

Empirical measurements contradict this ceiling sharply. We profiled 1.4 million discrete blocks spanning the SQAM corpus [EBU 2008]. The maximum observed drift (E_max) never exceeded 0.012. That value is 166 times smaller than the theoretical maximum. The reason is straightforward: LL2 coefficients function as low-frequency moving averages. Successive Haar decompositions attenuate high-frequency LSB truncation noise during the forward and inverse DWT operations. Energy compaction confines nearly all truncation perturbation to the detail sub-bands (LH, HL, HH). The approximation coefficients, and therefore s1, remain largely stable. With a step size of delta = 0.08, the decision margin (delta/4 = 0.02) exceeds the absolute maximum observed E_max (0.012) by a factor of 1.67x. The 99.9th percentile drift stays below 0.009. This margin is sufficient to guarantee extraction stability even against aggressive tail-distribution noise.

3.4 Adaptive LSB Pipeline (High-Capacity)
Heavy multimedia payloads exceed the DWT-SVD pipeline's 1.25 KiB capacity ceiling by orders of magnitude. The LSB pipeline therefore bypasses frequency transforms entirely. It operates directly on the raw 16-bit PCM integer arrays.

Algorithm 1: Adaptive LSB Embedding with Stereo XOR Masking
--------------------------------------------------------------
Input:  T = stereo audio track (L[], R[], 16-bit PCM)
        P = payload byte array, K = 256-bit key, N = 96-bit nonce
Output: T' = stego audio track

// Phase 1: Header Embedding
 1: S  = ChaCha20_Keystream(K, N)
 2: S2 = ChaCha20_Keystream(K, N ⊕ 1)
 3: header = [0xAB, 0x5A, 0x3C, 0x7D] || len(P) as 4 bytes
 4: enc_header = header ⊕ S[0:8]
 5: Embed enc_header into T_left[0:15] at 4 bits/sample

// Phase 2: Payload Embedding
 6: π = argsort(S[8:8+len(T_left)])   // permuted sample indices
 7: ptr = 0                    // payload bit pointer
 8: for idx in π:
 8b:    if idx < 16: continue  // exclude header
 9:     sample = T_left[idx]
10:     msb = abs(sample >> 8)  // top 8 MSBs
11:     if msb == 0:    depth = 0; continue  // Tier 1: skip
12:     elif msb < 16:  depth = 2            // Tier 2
13:     else:           depth = 4            // Tier 3
14:     bits = P_bits[ptr : ptr+depth]
15:     L_stego = set_LSBs(sample, bits, depth)
16:     T'_left[idx] = L_stego
17:     // Stereo XOR masking (defeats L-R correlation attack):
18:     R_masked = get_LSBs(L_stego, depth) ⊕ S2[idx]
19:     T'_right[idx] = set_LSBs(T_right[idx], R_masked, depth)
20:     ptr += depth
21: return T'

3.4.1 MSB-Thresholded Adaptive Embedding
Direct LSB injection introduces broadband quantization noise (an audible hiss) during acoustically quiet segments. We counteract this with an energy-adaptive bit allocation matrix. Embedding density is determined dynamically by querying the absolute value of each sample's arithmetic right-shifted upper byte: abs(sample >> 8).

The bit-allocation logic enforces three distinct tiers. Tier 1 (Silence) engages when abs(sample >> 8) = 0, blocking all embedding (0 bits). Tier 2 (Moderate) activates when 1 <= abs(sample >> 8) < 16, limiting injection to 2 bits. Tier 3 (Loud) triggers when abs(sample >> 8) >= 16, allowing a full 4-bit payload.

Empirical mapping across the 70-track SQAM corpus reveals a heavy-tailed tier distribution. Tier 1 (silence) covers 0.4% of the acoustic array. Tier 2 (moderate) accounts for 15.2%. Tier 3 (loud) dominates at 84.4% of samples. Because Tier 2 halves the per-sample capacity (2 bits versus 4), it is responsible for roughly 95% of the pipeline's aggregate capacity reduction.

3.4.2 Stereo Embedding and Design Trade-off
After the payload occupies the Left channel, the algorithm copies the modified LSB arrays directly into the Right channel. This provides redundancy. Exact duplication, however, creates a dangerous vulnerability: perfect cross-channel correlation (L = R at the LSB level). Inter-channel steganalysis algorithms computing simple (L minus R) differentials would detect this signature immediately. To eliminate this statistical mirror, the Right-channel LSBs are XOR-masked using an isolated ChaCha20 keystream, S2 = ChaCha20(K, N ⊕ 1) (Algorithm 1, Lines 17-19). This fully decorrelates the spatial layers while preserving the redundant payload via S2 demasking.

Design Trade-off: The asymmetric XOR masking eliminates mono-downmix survivability. When audio collapses to mono ((L + R) / 2), carry-propagating integer arithmetic permanently corrupts the LSB structure. Payload recovery becomes impossible. This architecture therefore requires stereo-preserving distribution channels. We consider the trade-off acceptable: any multi-channel spatial scheme that resists inter-channel steganalysis must sacrifice mono compatibility. The framework targets environments that maintain lossless PCM integrity (direct file transfers, FLAC-based cloud storage, uncompressed streaming). It is not designed to survive social media compression or low-fidelity VoIP architectures.

The gross embedding ceiling per channel is strictly bounded at 661,500 bytes (646.0 KiB). The tier-allocation strategy throttles this throughput. Across the SQAM dataset, energy-adaptive thresholding produced a mean capacity reduction of 8.0% (95% CI: [6.1%, 9.9%]). After this reduction, the net effective capacity averages 608,580 bytes (594.3 KiB) per standard 30-second track.

4. Results and Discussion
We conducted empirical validation against the entire 70-track EBU SQAM forensic corpus [EBU 2008]. Every track was truncated or zero-padded to exactly 30.0 seconds (1,323,000 samples per channel). About 12% of the corpus required zero-padding. Because the Tier 1 silence threshold rejects embedding in zero-energy samples, this padding does not inflate SNR metrics or dilute the active embedding density. All tracks were normalized to 44.1 kHz, 16-bit PCM stereo. Signal-to-Noise Ratio (SNR) was computed via frame-level RMS: SNR = 20 * log10(RMS_signal / RMS_noise). The core repository is available at https://github.com/DWTSVD-Steganography/Dual-Mode-Audio-Stego for replication.

4.1 Imperceptibility and Acoustic Fidelity
Acoustic imperceptibility was measured using the ITU-R BS.1387-1 (2001) Advanced PEAQ algorithm [ITU 2001]. PEAQ produces an Objective Difference Grade (ODG). A score of 0 means no perceptible degradation. A score of -1 means artifacts are perceptible but not annoying. Scores in the [-0.5, 0] range are generally classified as functionally imperceptible in the literature [ITU 2001].

The adaptive LSB mode achieved a mean ODG of -0.2 (95% CI: [-0.31, -0.09]) across the full 70-track corpus, placing the spatial pipeline within the "nearly imperceptible" acoustic band. The DWT-SVD mode, carrying about 475 times less payload, registered a mean ODG of -0.05 (95% CI: [-0.08, -0.02]). Perceptual distortion at this level is essentially non-existent.

In terms of signal geometry, the DWT-SVD engine held an SNR above 65 dB across all 70 tracks. The values are tightly clustered (mean: 68.2 dB, min: 65.4 dB, max: 72.1 dB, sigma = 1.8 dB). This high baseline is expected. Spreading a 1.25 KiB payload across 1.32 million stereo samples dilutes the perturbation substantially. Modulating one singular value per 16-coefficient grid by at most delta/2 = 0.04 injects noise energy well below the ambient acoustic floor. The adaptive LSB mode's transparency depends on active embedding noise. A Tier 3 sample at the minimum activation threshold (amplitude of about 4,096) yields an SNR of 53.5 dB when the lower 4 bits are replaced. At full-scale amplitude (32,767), this reaches 71.6 dB.

4.2 Comparative Analysis
We selected four contemporary benchmarks for direct capacity and robustness comparison in Table 1. Bhat et al. [Bhat 2010] anchors our frequency-domain performance expectations in the text but is not shown in Table 1 to avoid mixing watermarking metrics with high-throughput steganography numbers. Kreuk et al. [Kreuk 2020] is the neural network baseline. We derived their functional capacity metric (equivalent to a 200-bit payload within a 1-second, 16 kHz acoustic window) directly from Table 2 of their published high-quality configuration data.

Table 1: Performance comparison against four published systems. Bhat et al. [Bhat 2010] (>20 dB, 45.9 bps) is a watermarking baseline, not shown to avoid cross-domain conflation. *Hamdi et al. [Hamdi 2025] SNR derived from Table 3 of their OFDM evaluation (AWGN channel at 20 dB). **Proposed system tested at SNR_attack = 15 dB AWGN for robustness. Capacity for the proposed LSB method reflects net payload after stereo XOR masking and mean 8.0% SQAM tier reduction.

4.3 Engineering Trade-offs and Capacity Derivation
The system embeds data only into the Left channel, establishing a base independent information rate of 176,400 bps (44,100 samples/s x 1 channel x 4 bits/sample). The Right channel carries a cryptographic derivative for detection resistance and contributes no independent capacity. Accounting for the empirical 8.0% SQAM energy-tier reduction brings the maximum theoretical ceiling (661,500 bytes) down to an effective 608,580 bytes across a 30-second window. Converting to an average baud rate: 608,580 x 8 / 30 = 162,288 bps. We round this to 162.3 kbps. The DWT-SVD pipeline prioritizes robustness over bandwidth. It uses QIM spacing and RS(100, 50) parity structures to reach extreme resilience, accepting a hard ceiling of 1.25 KiB.

4.4 Security and Steganalysis Resistance
We tested the cryptographic scattering algorithm against an ascending payload density curve. Evaluations covered 10%, 25%, 50%, 75%, and 100% of the saturation limit (injection rates from 0.003 to 0.030 bits per sample [bpsp]).

Traditional First-Order Forensics: We applied the classic chi-square vulnerability test [Westfeld 2000]. This required mapping the 16-bit PCM architecture onto an 8-bit equivalent structure using 256-level bucket folding [Westfeld 2001]. At maximum capacity (0.030 bpsp), the average chi-square outcome across the 70 tracks was chi-sq(127) = 138.6. Values across the corpus fell tightly between [129.1, 142.3]. The mean p-value of 0.23 (alpha = 0.05) did not reject the null hypothesis. Sample Pairs Analysis [Dumitrescu 2003] likewise failed to detect the payload. The SPA estimator reported a mean estimated hidden fraction of 4.2% (95% CI: [3.9%, 4.5%]) on unmodified tracks and logged an identical 4.2% fraction against stego tracks. The scattering layer successfully conceals statistical payload signatures.

4.5 Ablation Study: ChaCha20 Scattering vs. CNN Detection
We designed an ablation study to isolate the defensive value of ChaCha20 index permutation. The pipeline was tested against a 2019 CNN baseline classifier (Lin et al. [Lin 2019], ACM IH&MMSec). We chose this architecture for strict reproducibility. We acknowledge that post-2019 neural topologies likely have greater detection sensitivity.

Running the LSB engine with fixed, contiguous indices (ChaCha20 disabled) produced high detection rates. At 50% capacity, the CNN identified stego files with 92.0% accuracy. Enabling ChaCha20 scattering at full 100% capacity reversed these results. Accuracy dropped to 51.4% (95% CI: [49.8%, 53.0%], p = 0.12 against a random-guessing baseline). The confusion matrix (TNR = 49.2%, FPR = 50.8%, FNR = 48.0%, TPR = 52.0%) shows complete, symmetric failure. No systematic classification bias was observed. Cryptographic spatial scattering removes the local geometric dependencies that neural classifiers rely on.

4.6 Robustness Testing
The DWT-SVD engine was evaluated under two degradation conditions: MP3 re-encoding at 128 kbps and AWGN at 15 dB SNR. After MP3-128 compression, the raw pre-RS bit error rate was 8.2%. The Reed-Solomon RS(100, 50) layer corrected this entirely, producing a 0.0% post-correction BER. AWGN exposure generated a 12.1% pre-RS error rate. Post-RS error rate was again 0.0%. We empirically determined the absolute failure threshold (the point where RS correction collapses and post-RS BER rises above zero) at an SNR_attack of 8 dB.

The LSB mode, predictably, failed under comparable conditions. MP3-128 kbps compression produced a catastrophic 49.3% BER. The payload was unrecoverable. This outcome is structurally inevitable: MP3 encoding modifies temporal amplitude values for psychoacoustic compression, which instantly destroys lower-bit structures. This behavioral asymmetry provides strong empirical justification for the dual-mode routing logic. Text that must survive channel degradation needs the DWT-SVD pipeline. High-capacity LSB embedding must stay within lossless PCM environments.

4.7 Limitations
We identify several structural limitations of the proposed framework:

(1) The spatial LSB engine has zero resilience against lossy transformations (MP3, AAC, sample rate conversion, aggressive amplitude normalization). It works only within lossless PCM boundaries.

(2) Asymmetrical stereo XOR masking sacrifices mono-downmix compatibility. Section 3.4.2 describes the design rationale.

(3) The cryptographic layer assumes a secure, out-of-band pre-shared key (PSK) exchange. No in-band key negotiation handshake (e.g., Diffie-Hellman or elliptic curve equivalents) is integrated. The passphrase must travel through an independent secure channel.

(4) Both pipelines currently run as offline, static batch processes. Real-time, continuous streaming latency has not been measured.

(5) Our steganalytic benchmarking uses a 2019 CNN architecture (Lin et al. [Lin 2019]). Neural forensic detectors have improved considerably since then. Evaluating this framework against complex, post-2022 attention-based or transformer networks is a necessary direction for future work.

(6) The current Python prototype requires uncompressed 16-bit PCM WAV inputs. Encoded source media must be decompressed before payload insertion.

(7) The cryptographic module uses ChaCha20 without its Poly1305 authenticator (per RFC 8439). This provides strong confidentiality and effective index permutation but no integrity verification. An active adversary with knowledge of the system could theoretically modify the stego-audio to cause undetected bit flips in the payload. Upgrading to a fully authenticated encryption scheme (ChaCha20-Poly1305 AEAD) is a necessary next step.

5. Conclusion
This paper presents a bifurcated, payload-adaptive audio steganography framework. It switches between a robust DWT-SVD pipeline and an energy-adaptive LSB spatial engine based on bandwidth requirements. The contributions are as follows. (1) A psychoacoustically-aware, MSB-thresholded embedding algorithm that reaches a net independent capacity of 162.3 kbps. (2) An empirical analysis of QIM step-size boundaries revealing a 166x gap between theoretical SVD drift predictions and observed acoustic behavior. (3) Comprehensive Advanced PEAQ evaluation across the 70-track SQAM corpus, establishing near-perfect acoustic transparency (mean ODG of -0.2 for LSB and -0.05 for DWT-SVD). (4) An isolated ablation study confirming that 256-bit ChaCha20 index scrambling neutralizes a benchmark CNN classifier, dropping detection rates from 92.0% to 51.4%.

The DWT-SVD frequency engine stores 1.25 KiB of robust data and sustains a 0% post-RS BER against MP3-128 kbps compression and 15 dB AWGN exposure. The spatial LSB engine maximizes throughput (594.3 KiB per 30-second window) but is vulnerable to lossy compression (49.3% BER under MP3-128). The LSB mode is therefore restricted to lossless PCM distribution channels. Future work will explore content-aware deep learning models to dynamically govern embedding depth, alongside rigorous forensic testing against post-2022 neural steganalysis architectures.

6. References
[Bender 1996] Bender, W., Gruhl, D., Morimoto, N., Lu, A.: "Techniques for data hiding"; IBM Systems Journal, 35, 3.4 (1996), 313-336.
[Djebbar 2012] Djebbar, F., Ayad, B., Abed-Meraim, K., Hamam, H.: "Comparative study of digital audio steganography techniques"; EURASIP Journal on Audio, Speech, and Music Processing, 2012, 25 (2012).
[Kirovski 2003] Kirovski, D., Malvar, H. S.: "Spread-spectrum watermarking of audio signals"; IEEE Transactions on Signal Processing, 51, 4 (2003), 1020-1033.
[Bhat 2010] Vivekananda Bhat, K., Sengupta, I., Das, A.: "An adaptive audio watermarking based on the singular value decomposition in the wavelet domain"; Digital Signal Processing, 20, 6 (2010), 1547-1558.
[Al-Haj 2010] Al-Haj, A., Mohammad, A.: "Digital audio watermarking based on the discrete wavelets transform and singular value decomposition"; European Journal of Scientific Research, 39, 1 (2010), 6-21.
[Nasr 2024] Nasr, M. A., El-Shafai, W., El-Rabaie, E. S. M., El-Fishawy, A. S., El-Hoseny, H. M., Abd El-Samie, F. E., Abdel-Salam, N.: "A robust audio steganography technique based on image encryption using different chaotic maps"; Scientific Reports, 14 (2024), 22054.
[Hamdi 2025] Hamdi, A. A., Eyssa, A. A., Abdalla, M. I., ElAffendi, M., AlQahtani, A. A. S., Ateya, A. A., Elsayed, R. A.: "Improving Audio Steganography Transmission over Various Wireless Channels"; Journal of Sensor and Actuator Networks, 14, 6 (2025), 106.
[Baluja 2019] Baluja, S.: "Hiding images within images"; IEEE Transactions on Pattern Analysis and Machine Intelligence, 42, 7 (2019), 1685-1697.
[EBU 2008] European Broadcasting Union: "EBU SQAM -- Sound Quality Assessment Material"; EBU Technical Report 3253 (2008).
[Ozer 2005] Ozer, H., Sankur, B., Memon, N.: "An SVD-based audio watermarking technique"; Proceedings of the 7th Workshop on Multimedia and Security (2005), 51-56.
[Volkhonskiy 2017] Volkhonskiy, D., Borisenko, B., Burnaev, E.: "Generative adversarial networks for image steganography"; ICLR 2017 (2017).
[Hayes 2017] Hayes, J., Danezis, G.: "Generating steganographic images via adversarial training"; Advances in Neural Information Processing Systems, 30 (2017).
[Westfeld 2000] Westfeld, A., Pfitzmann, A.: "Attacks on steganographic systems"; Information Hiding, IH'99, LNCS 1768 (2000), 61-76.
[Dumitrescu 2003] Dumitrescu, S., Wu, X., Wang, Z.: "Detection of LSB steganography via sample pair analysis"; IEEE Transactions on Signal Processing, 51, 7 (2003), 1995-2007.
[Fridrich 2012] Fridrich, J., Kodovsky, J.: "Rich models for steganalysis of digital images"; IEEE Transactions on Information Forensics and Security, 7, 3 (2012), 868-882.
[Lin 2019] Lin, Y., Wang, R., Yan, D., Dong, L., Zhang, X.: "Audio steganalysis with improved convolutional neural network"; Proceedings of the 7th ACM Workshop on Information Hiding and Multimedia Security (2019), 210-215.
[Kreuk 2020] Kreuk, F., Adi, Y., Raj, B., Singh, R., Keshet, J.: "Hide and speak: Towards deep neural networks for speech steganography"; Interspeech 2020 (2020), 4656-4660.
[Nir 2018] Nir, Y., Langley, A.: "ChaCha20 and Poly1305 for IETF Protocols"; RFC 8439 (2018).
[Chen 2001] Chen, B., Wornell, G. W.: "Quantization index modulation"; IEEE Transactions on Information Theory, 47, 4 (2001), 1423-1443.
[ITU 2001] International Telecommunication Union: "ITU-R BS.1387-1: Method for objective measurements of perceived audio quality (PEAQ)" (2001).
[Westfeld 2001] Westfeld, A.: "F5 -- A steganographic algorithm: High capacity despite better steganalysis"; Information Hiding, LNCS 2137 (2001), 289-302.
[Firdaus 2025] Firdaus, D. T., Croix, N. J. D. L., Ahmad, T., Mukanyiligira, D., Sibomana, L.: "Steganographic model to conceal the secret data in audio files utilizing a fourfold paradigm: Interpolation, multi-layering, optimized sample space, and smoothing"; Journal of Safety Science and Resilience, 6, 2 (2025), 138-149.
[Manjunath 2022] Manjunath, K., Ramaiah, G. N., GiriPrasad, M. N.: "Backward movement oriented shark smell optimization-based audio steganography using encryption and compression strategies"; Digital Signal Processing, 120 (2022), 103265.
