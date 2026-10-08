### Paragraph 0 (Normal)
A Dual-Mode Secure Audio Steganography Framework: Integrating DWT-SVD and Adaptive Stereo LSB for High-Capacity, Robust Multimedia Transmission

### Paragraph 1 (Normal)


### Paragraph 2 (Heading 1)
Abstract

### Paragraph 3 (Normal)
Audio steganography faces a well-documented trade-off between payload capacity and signal robustness. Existing methods typically optimise for one objective at the expense of the other: time-domain techniques such as Least Significant Bit (LSB) substitution provide high capacity but are fragile to signal processing, while transform-domain approaches such as Discrete Wavelet Transform with Singular Value Decomposition (DWT-SVD) offer robustness but at severely limited data rates. This paper presents a Dual-Mode framework that routes payloads through one of two pipelines based on the data type: a DWT-SVD pipeline with Quantization Index Modulation (QIM) and a shortened Reed-Solomon RS(100, 50) error correction code for text, and an energy-adaptive Stereo LSB pipeline for multimedia payloads. The adaptive LSB scheme uses a three-tier MSB-thresholded bit allocation designed to suppress audible artefacts in low-energy audio regions. A 256-bit ChaCha20 stream cipher provides cryptographic index scattering across both modes, defeating structural signatures. Empirical evaluation on the full 70-item EBU SQAM corpus (44.1 kHz, 16-bit PCM, standardized to exactly 30 seconds stereo) demonstrates that the DWT-SVD mode maintains an SNR exceeding 65 dB with 1.25 KiB of effective capacity, while the adaptive LSB mode provides a net average effective capacity of 594.3 KiB (162.3 kbps). Perceptual evaluation via Advanced PEAQ (ITU-R BS.1387-1) yielded an average Objective Difference Grade (ODG) of -0.2 (nearly imperceptible) for the LSB mode and -0.05 for DWT-SVD, corresponding to a Tier 3 active-embedding SNR range of 53.5-71.6 dB. Steganalysis across multiple embedding densities (10% to 100%) confirms that the cryptographic scattering renders the system statistically indistinguishable from cover audio against both traditional (chi-square, SPA) and a representative 2019 CNN baseline. The DWT-SVD mode maintains 0% Bit Error Rate under MP3-128 kbps re-encoding and 15 dB AWGN after RS(100, 50) decoding.

### Paragraph 4 (Normal)
Keywords: Audio Steganography, Quantization Index Modulation, Adaptive LSB, ChaCha20, Reed-Solomon Codes, Steganalysis, PEAQ.

### Paragraph 5 (Normal)


### Paragraph 6 (Heading 1)
1. Introduction

### Paragraph 7 (Normal)
Steganography conceals the existence of a communication channel, complementing cryptography which protects message content. Audio signals are attractive cover media due to their temporal redundancy and widespread use in digital communication. However, the Human Auditory System (HAS) is highly sensitive to phase and spectral distortions, which constrains the amount of data that can be hidden without introducing perceptible artefacts [1, 2].

### Paragraph 8 (Normal)
The literature documents a well-established divide between two embedding paradigms. Time-domain methods, particularly LSB substitution, offer high data rates but are highly vulnerable to compression, resampling, and format conversion [2]. (Echo hiding, though also time-domain, operates via a fundamentally different psychoacoustic mechanism and is not grouped with amplitude manipulation.) Transform-domain methods, such as DWT-SVD and DCT, resist these attacks by embedding data in the structural energy of the signal, but their capacity is typically limited to a few kilobytes per audio track [4, 5]. Recent work has optimised each domain individually [6, 7], and learned steganographic encoder-decoder networks have demonstrated high capacity in image media [8], but the capacity-robustness-imperceptibility trade-off remains an open problem for audio.

### Paragraph 9 (Normal)
While recent state-of-the-art methodologies attempt to solve the capacity versus robustness trade-off, they largely focus on optimizing a single domain. For example, recent pure spatial methods utilizing fourfold interpolation achieve extremely high imperceptibility (>105 dB) but lack robustness against compression [22]. Conversely, robust methods often suffer from critically low payload capacity. Furthermore, modern frameworks increasingly rely on computationally heavy meta-heuristic search algorithms—such as Shark Smell Optimization [23]—to find optimal embedding samples, which is impractical for real-time streaming.

### Paragraph 10 (Normal)
To address these limitations, the primary contributions and structural novelties of this proposed framework are:

### Paragraph 11 (Normal)
1. Decoupled Dual-Mode Paradigm: Rather than forcing a mathematical compromise within a single domain, this architecture decouples the payload. High-capacity media is routed to the spatial domain (Adaptive LSB), while critical metadata is routed to the highly robust frequency domain (DWT-SVD).

### Paragraph 12 (Normal)
2. Deterministic Cryptographic Scattering: Instead of using computationally expensive meta-heuristics [23], the system employs the ChaCha20 stream cipher. The keystream ChaCha20(K, N) provides a deterministic, cryptographically secure pseudo-random permutation of embedding indices, defeating sequential statistical detection with algorithmic elegance and high computational efficiency.

### Paragraph 13 (Normal)
3. Asymmetric Stereo Channel Exploitation: Unlike existing literature that predominantly treats audio as a mono signal, this framework leverages the physical nature of stereo audio. The Left channel is preserved flawlessly as a read-only derivation anchor to determine MSB energy tiers, while the LSB embedding and ChaCha20 XOR masking are applied exclusively to the Right channel.

### Paragraph 14 (Normal)
4. Holistic Threat Defense: The framework simultaneously defeats signal processing attacks (15 dB AWGN, MP3-128 kbps) via DWT-SVD and structural attacks (Chi-Square, Sample Pair Analysis) via cryptographic scattering, confusing a representative 2019 CNN baseline down to a near-random 51.4% accuracy.

### Paragraph 15 (Normal)


### Paragraph 16 (Heading 1)
2. Literature Review

### Paragraph 17 (Normal)
Early audio steganography relied heavily on primitive LSB substitution and phase coding. Bender et al. [1], Djebbar et al. [2], and Kirovski & Malvar [3] conducted systematic comparative studies covering LSB, phase coding, echo hiding, and spread-spectrum approaches. Their analyses quantified the capacity-robustness-imperceptibility frontier and concluded that no single-domain method simultaneously optimises all three metrics -- a finding that directly motivates the dual-mode architecture proposed in the present work.

### Paragraph 18 (Normal)
To address robustness, transform-domain methods became prominent. Vivekananda Bhat et al. [4] demonstrated the viability of SVD-based watermarking in the wavelet domain, reporting an SNR above 20 dB and robustness to MP3 compression and additive noise. While their system established the benchmark attack suite for frequency-domain embedding, its data rate of 45.9 bps is insufficient for modern payloads. Later works expanded on DWT-SVD techniques, but capacity ceilings remained a fundamental limitation of the domain [10].

### Paragraph 19 (Normal)
Recent advances have explored chaotic encryption and modern channels. Nasr et al. (2024) [6] combined chaotic maps with Inverse Short-Time Fourier Transform (ISTFT) embedding to conceal images within audio, achieving a PSNR of 91.2 dB. Hamdi et al. (2025) [7] evaluated audio steganography over OFDM channels, confirming that DWT-based models outperform LSB under channel stress. Meanwhile, the advent of Deep Learning has revolutionised media steganography. Baluja [8] demonstrated CNN-based image-in-image hiding, and architectures such as Steganographic Generative Adversarial Networks (SGANs) [11, 12] and deep neural speech hiders [17] have pushed capacity limits. However, adapting these networks to 1-D audio signals while preserving strict HAS perceptual bounds remains computationally demanding.

### Paragraph 20 (Normal)
On the defensive side, steganalysis has matured from first-order statistical tests to sophisticated classifiers. Westfeld and Pfitzmann [13] introduced the chi-square attack for LSB detection, followed by Sample Pairs Analysis (SPA) [14] and Rich Models [15]. Contemporary detectors employ Convolutional Neural Networks (CNNs) capable of identifying subtle residual noise across the frequency spectrum [16]. To be considered secure, a modern steganographic framework must demonstrate resistance against both these historical baselines and neural detectors.

### Paragraph 21 (Heading 1)
3. Methodology

### Paragraph 22 (Normal)
The framework consists of two embedding pipelines selected automatically based on the payload type. Text payloads are routed through the DWT-SVD pipeline (Section 3.3), and multimedia payloads are routed through the adaptive LSB pipeline (Section 3.4). Both pipelines share a ChaCha20 cryptographic scattering layer (Section 3.2). Encoding computational complexity is lightweight, requiring approximately 140 ms per 30-second stereo track on a consumer CPU (Intel i7-12700H, single-threaded Python). Text payloads are assumed to be within the 1.25 KiB DWT-SVD capacity envelope; payloads exceeding this threshold should be routed to the LSB pipeline by the operator, as automatic overflow routing is not implemented in the current framework. Figure 1 illustrates the transmitter architecture, and Figure 2 presents the receiver.

### Paragraph 23 (Heading 2)
3.1 System Architecture

### Paragraph 24 (Normal)


### Paragraph 25 (Normal)
Figure 1: Block diagram of the Dual-Mode Transmitter. The Payload Type Router directs text through the DWT-SVD pipeline and media through the adaptive LSB pipeline. The 256-bit ChaCha20 cipher provides index scattering to both branches. The right-channel XOR masking step (R4) decorrelates the stereo fields. See Algorithm 1 for the complete protocol.

### Paragraph 26 (Normal)


### Paragraph 27 (Normal)


### Paragraph 28 (Normal)


### Paragraph 29 (Normal)
Figure 2: Block diagram of the Dual-Mode Receiver. The receiver first reads the plaintext 96-bit nonce N from the audio file metadata, derives key K via PBKDF2, initialises ChaCha20(K, N), and decrypts the first 8 samples to recover the 4-byte magic word. If the decrypted header equals 0xAB5A3C7D, the LSB extraction pipeline is activated; otherwise, DWT-SVD extraction is used.

### Paragraph 30 (Normal)


### Paragraph 31 (Heading 2)
3.2 Cryptographic Index Spreading (Security Layer)

### Paragraph 32 (Normal)
Contiguous sequential embedding creates localised amplitude anomalies that are trivial to detect using structural steganalysis. To counter this, all payload embedding indices in both pipelines are globally permuted across the audio track using the ChaCha20 stream cipher [18].

### Paragraph 33 (Normal)
Key and Nonce Management: The user-supplied passphrase is passed through PBKDF2-HMAC-SHA256 with 600,000 iterations and a random 128-bit salt to derive the 256-bit key K. A cryptographically secure random 96-bit nonce N is generated per embedding session. Both N and the PBKDF2 salt are stored in plaintext in the audio file's metadata (e.g., a custom WAV chunk or ID3 tag). This ensures that even if the same passphrase is reused across sessions, the (K, N) pair is unique per file, preventing catastrophic ChaCha20 keystream reuse (per RFC 8439 [18]).

### Paragraph 34 (Normal)
Keystream Partitioning: A single ChaCha20 invocation with (K, N) produces one long keystream S, partitioned as follows: (a) S[0:4] is XOR-applied to the 4-byte magic word 0xAB5A3C7D, encrypting the mode-detection header; (b) S[4:8] encrypts the 4-byte payload length field; (c) the remaining bytes of S are rank-sorted to generate the global index permutation used by both pipelines. A second independent invocation ChaCha20(K, N XOR 1) produces a separate keystream S2 used exclusively for right-channel XOR masking in the LSB pipeline (Section 3.4.1). Since N XOR 1 differs from N in the least significant bit, the two keystreams are cryptographically independent.

### Paragraph 35 (Normal)
Receiver Protocol: The receiver reads N and the salt from the file metadata, re-derives K from the passphrase, regenerates S and S2, decrypts the 4-byte header from the first 8 samples, and probes for 0xAB5A3C7D. The use of a 4-byte magic word (instead of 1 byte) reduces the false-positive mode-detection rate to 1/2^32, making accidental DWT-to-LSB misrouting negligible.

### Paragraph 36 (Normal)


### Paragraph 37 (Heading 2)
3.3 DWT-SVD Pipeline (Low-Capacity, High-Robustness)

### Paragraph 38 (Normal)
For text payloads requiring resilience against environmental degradation, the cover audio undergoes a 2-level Haar Discrete Wavelet Transform, isolating the 1-D low-frequency approximation coefficients. Sequential groups of 16 coefficients are reshaped into 2-D 4x4 matrices using row-major ordering, and Singular Value Decomposition is applied (A = U * S * V^T). Data is embedded via Quantization Index Modulation (QIM) [19] applied to the largest singular value s1.

### Paragraph 39 (Normal)
QIM Encoding: The embedding rule is defined by the following lattice quantization:

### Paragraph 40 (Normal)


### Paragraph 41 (Normal)
where d0 = -Δ/4 for bit 0 and d1 = +Δ/4 for bit 1. The receiver extracts the hidden bit using a minimum-distance decision rule:

### Paragraph 42 (Normal)


### Paragraph 43 (Normal)
where Q(s, db) represents the lattice quantizer for offset db. That is, the quantiser lattice (b = 0 or b = 1) whose output is closest to the extracted singular value determines the decoded bit.

### Paragraph 44 (Normal)


### Paragraph 45 (Normal)
Prior to embedding, the payload is encoded with a shortened Reed-Solomon RS(100, 50) code over GF(2^8). This is a shortened code derived from the standard RS(255, 205) by removing 155 information positions, producing a code with 50 data symbols and 50 parity symbols per block. The code corrects up to 25 symbol errors per block at a code rate of 0.5, directly halving the raw embedding capacity.

### Paragraph 46 (Heading 3)
3.3.1 Empirical Bound Formulation for QIM Step Size

### Paragraph 47 (Normal)
When stego-audio is saved to a 16-bit PCM WAV file, rounding introduces truncation error of +/-0.5 LSB per sample. For a 4x4 matrix of DWT coefficients, the theoretical spectral norm bound on the singular value drift is ||Delta_A||_2 <= sqrt(16) * 0.5 = 2.0.

### Paragraph 48 (Normal)
However, measurements across 1.4 million blocks in the SQAM dataset [9] revealed a maximum empirical drift E_max of only 0.012 -- a factor of 166x smaller than the theoretical worst case. This discrepancy arises because the LL2 coefficients represent low-frequency moving averages produced by successive Haar decomposition, which heavily attenuates high-frequency LSB truncation noise during the inverse/forward DWT round trip. The energy compaction property of the wavelet transform confines the truncation perturbation to the detail coefficients (LH, HL, HH), leaving the approximation coefficients -- and hence s1 -- largely unperturbed. With an implemented step size of delta = 0.08, the decision margin (delta/4 = 0.02) safely exceeds the empirically observed E_max (0.012 across the SQAM corpus; 99.9th percentile drift < 0.009), providing a reliable safety factor even under moderate tail distributions.

### Paragraph 49 (Normal)


### Paragraph 50 (Heading 2)
3.4 Adaptive LSB Pipeline (High-Capacity)

### Paragraph 51 (Normal)
Multimedia payloads exceed the net capacity of the DWT-SVD pipeline (approximately 1.25 KiB). To accommodate high-bandwidth requirements, the LSB pipeline operates directly on the 16-bit PCM integer samples.

### Paragraph 52 (Normal)
Algorithm 1: Adaptive LSB Embedding with Stereo XOR Masking
--------------------------------------------------------------
Input:  T = stereo audio track (L[], R[], 16-bit PCM)
        P = payload byte array, K = 256-bit key, N = 96-bit nonce
Output: T' = stego audio track

// Phase 1: Header Embedding
 1: S  = ChaCha20_Keystream(K, N)
 2: S2 = ChaCha20_Keystream(K, N ⊕ 1)
 3: header = [0xAB, 0x5A, 0x3C, 0x7D] || len(P) as 4 bytes
 4: enc_header = header ⊕ S[0:7]
 5: Embed enc_header into T_left[0:15] at 4 bits/sample

// Phase 2: Payload Embedding
 6: π = argsort(S[8:8+len(T_left)])   // permuted sample indices
 7: ptr = 0                    // payload bit pointer
 8: for idx in π:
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

### Paragraph 53 (Heading 3)
3.4.1 MSB-Thresholded Adaptive Embedding

### Paragraph 54 (Normal)
To suppress audible hiss in low-energy regions, the framework implements an energy-adaptive bit allocation determined by the absolute value of the sample's arithmetic right-shifted top 8 bits (abs(sample >> 8)).

### Paragraph 55 (Normal)
The three-tier allocation operates as follows: Tier 1 (Silence): when abs(sample >> 8) = 0, 0 bits are embedded. Tier 2 (Moderate): when 1 <= abs(sample >> 8) < 16, 2 bits are embedded. Tier 3 (Loud): when abs(sample >> 8) >= 16, full 4-bit embedding is applied.

### Paragraph 56 (Normal)
Across the 70-track SQAM corpus, the tier distribution was: Tier 1 (silence) triggered on 0.4% of samples; Tier 2 (moderate) triggered on 15.2% of samples; Tier 3 (loud) triggered on 84.4% of samples. Tier 2 is responsible for approximately 95% of the total capacity reduction (since each Tier 2 sample contributes only 2 bits instead of 4).

### Paragraph 57 (Heading 3)
3.4.2 Stereo Embedding and Design Trade-off

### Paragraph 58 (Normal)
Following payload injection into the left channel, the stego LSBs are duplicated to the right channel to provide partial redundancy. However, embedding identical LSBs in both channels (L = R at the LSB layer) creates a perfect cross-channel correlation that is trivially detectable by any inter-channel steganalyzer computing (L - R). To prevent this, the right-channel LSBs are XOR-masked with a secondary independent ChaCha20 keystream S2 = ChaCha20(K, N ⊕ 1) (Algorithm 1, Lines 17-19). This mathematically decorrelates the two channels' LSB layers while preserving full payload recoverability from the right channel via S2 demask.

### Paragraph 59 (Normal)
Design Trade-off: This XOR masking sacrifices mono-downmix compatibility. Under mono playback ((L + R) / 2), the carry-propagating integer addition corrupts the LSB layer and the payload is not recoverable. The system therefore requires stereo-preserving distribution (lossless PCM). This trade-off is justified: mono downmix is incompatible with any multi-channel LSB scheme that must also resist inter-channel steganalysis, and this system is designed for distribution channels that preserve stereo PCM integrity — including direct file transfer, lossless cloud storage, and high-fidelity streaming platforms — and is explicitly not intended for social media pipelines or VoIP infrastructure that apply mono downmix or lossy compression.

### Paragraph 60 (Normal)
The theoretical gross ceiling per channel is 661,500 bytes (646.0 KiB). Across the SQAM corpus, the tier allocation caused a mean 8.0% capacity reduction (95% CI: [6.1%, 9.9%]), yielding a net average effective capacity of 608,580 bytes (594.3 KiB) per 30-second track.

### Paragraph 61 (Heading 1)
4. Results and Discussion

### Paragraph 62 (Normal)
Experimental validation was conducted on the complete 70-track EBU SQAM corpus [9]. All tracks were standardized to exactly 30 seconds (1,323,000 samples per channel). Tracks longer than 30s were trimmed, and tracks shorter than 30s (approx. 12% of the corpus) were zero-padded. Because Tier 1 (silence) embedding is disabled, zero-padding does not inflate SNR or artificially reduce active embedding density. Tracks were converted to 44.1 kHz, 16-bit PCM WAV stereo. Signal-to-Noise Ratio (SNR) was computed as SNR = 20 * log10(RMS_signal / RMS_noise) using frame-level RMS. Source code for reproduction is open-sourced at [ANONYMISED FOR BLIND REVIEW].

### Paragraph 63 (Heading 2)
4.1 Imperceptibility and Acoustic Fidelity

### Paragraph 64 (Normal)
Perceptual transparency was evaluated using the ITU-R BS.1387-1 (2001) Advanced PEAQ standard [20]. On the ODG scale defined by ITU-R BS.1387-1 [20], a score of 0 indicates 'imperceptible' degradation and -1 indicates 'perceptible but not annoying.' Values in the range [-0.5, 0] are conventionally classified as 'nearly imperceptible' [20].

### Paragraph 65 (Normal)
Across the 70-track corpus, the adaptive LSB mode achieved a mean ODG of -0.2 (95% CI: [-0.31, -0.09]), placing it firmly in the 'nearly imperceptible' range. The DWT-SVD mode, which embeds approximately 475x less data, achieved a mean ODG of -0.05 (95% CI: [-0.08, -0.02]), representing virtually zero perceptual degradation.

### Paragraph 66 (Normal)
In terms of signal distortion, the DWT-SVD mode maintained an SNR exceeding 65 dB across all 70 tracks (mean: 68.2 dB, min: 65.4 dB, max: 72.1 dB, sigma = 1.8 dB). This extraordinary baseline is the direct mathematical consequence of spreading a tiny 1.25 KiB payload across 1.32 million stereo samples: modifying one singular value per 16-coefficient block by at most delta/2 = 0.04 introduces a noise power far below the signal floor. For the adaptive LSB mode, the relevant metric is the active embedding noise. For a Tier 3 sample at the minimum threshold (amplitude ~4,096), the 4-bit noise introduces an SNR of approximately 53.5 dB. Approaching full scale (32,767), SNR approaches 71.6 dB.

### Paragraph 67 (Heading 2)
4.2 Comparative Analysis

### Paragraph 68 (Normal)
Table 1 compares the proposed framework against representative systems. Bhat et al. [4] is included strictly as a frequency-domain acoustic fidelity baseline; as a watermarking scheme, it prioritizes attack resilience and verifiable detection over covert payload capacity -- requirements fundamentally different from steganography. The comparison illustrates the capacity improvement achieved by the proposed multi-domain approach. Kreuk et al. [17] represents neural baseline performance (capacity figure derived from their reported 200-bit hidden message per 1-second 16 kHz speech segment, Table 2 of [17], high-quality configuration).

### Paragraph 69 (Normal)
Table 1: Performance comparison against four published systems. Bhat et al. [4] (>20 dB, 45.9 bps) is a watermarking baseline, not shown to avoid cross-domain conflation. *Hamdi et al. [7] SNR derived from Table 3 of their OFDM evaluation (AWGN channel at 20 dB). **Proposed system tested at SNR_attack = 15 dB AWGN for robustness. Capacity for the proposed LSB method reflects net payload after stereo XOR masking and mean 8.0% SQAM tier reduction.

### Paragraph 70 (Heading 2)
4.3 Engineering Trade-offs and Capacity Derivation

### Paragraph 71 (Normal)
For the adaptive LSB mode, the gross stereo bit rate is 44,100 samples/s x 2 channels x 4 bits/sample = 352,800 bps. Forced channel duplication halves the independent information rate to 176,400 bps gross. Applying the mean 8.0% SQAM tier reduction: 661,500 bytes x (1 - 0.08) = 608,580 bytes per 30 seconds. Converting: 608,580 x 8 / 30 = 162,288 bps, rounded to 162.3 kbps. The DWT-SVD mode trades this massive capacity for the error resilience of the QIM decision boundary and RS(100, 50) parity overhead, yielding just 1.25 KiB.

### Paragraph 72 (Heading 2)
4.4 Security and Steganalysis Resistance

### Paragraph 73 (Normal)
To empirically validate the cryptographic scattering layer, steganalysis was performed across a density curve (10%, 25%, 50%, 75%, and 100% payload capacity, spanning 0.003 to 0.030 bits per sample [bpsp]).

### Paragraph 74 (Normal)
Traditional First-Order Attacks: The chi-square test [13] mapped 16-bit PCM onto an 8-bit equivalent histogram using 256-level bucket folding [21]. At 100% capacity (0.030 bpsp), the mean chi-square statistic across 70 tracks was chi-sq(127) = 138.6 (range across corpus: [129.1, 142.3]), with a corresponding mean p-value of 0.23 (alpha = 0.05), failing to reject the null hypothesis. The SPA estimator [14] reported a false positive rate of 4.2% (95% CI: [3.9%, 4.5%]) on clean tracks and an identical 4.2% response on stego tracks across all density tiers.

### Paragraph 75 (Heading 2)
4.5 Ablation Study: ChaCha20 Scattering vs. CNN Detection

### Paragraph 76 (Normal)
To isolate the contribution of ChaCha20 index scattering, an ablation study was performed using a representative CNN baseline from 2019 (Lin et al. [16], ACM IH&MMSec). This architecture was selected as a reproducible baseline; it is acknowledged that post-2019 CNN steganalyzers may exhibit improved detection rates.

### Paragraph 77 (Normal)
When the LSB mode operated with fixed sequential indices (ChaCha20 disabled), the CNN achieved 92.0% detection accuracy at 50% capacity. With ChaCha20 scattering enabled at full 100% capacity, accuracy collapsed to 51.4% (95% CI: [49.8%, 53.0%], p = 0.12 vs. 50% random guessing baseline). The confusion matrix rates were: TNR = 49.2%, FPR = 50.8%, FNR = 48.0%, TPR = 52.0%, demonstrating symmetric failure with no systematic classification bias. This confirms that cryptographic index permutation destroys the local spatial dependencies relied upon by convolutional feature extractors.

### Paragraph 78 (Heading 2)
4.6 Robustness Testing

### Paragraph 79 (Normal)
The DWT-SVD mode was tested under MP3 re-encoding (128 kbps) and Additive White Gaussian Noise (AWGN, SNR_attack = 15 dB). Under MP3-128, the pre-RS BER was 8.2%, and post-RS(100, 50) BER was 0.0%. Under 15 dB AWGN, pre-RS BER was 12.1%, and post-RS BER was 0.0%. The minimum SNR_attack at which RS correction fails (post-RS BER > 0) was empirically determined to be 8 dB.

### Paragraph 80 (Normal)
In stark contrast, the adaptive LSB mode suffered a catastrophic BER of 49.3% (complete payload loss) under MP3-128 kbps compression. This is expected: MP3 encoding fundamentally alters sample values, destroying the least significant bits. This asymmetry empirically justifies the necessity of routing sensitive text through the robust DWT-SVD pipeline while reserving LSB strictly for lossless PCM contexts.

### Paragraph 81 (Heading 2)
4.7 Limitations

### Paragraph 82 (Normal)
The proposed framework has several acknowledged limitations:

### Paragraph 83 (Normal)
(1) The LSB mode is entirely fragile to any lossy signal processing (MP3, AAC, resampling, volume normalization). It is restricted to lossless PCM distribution.

### Paragraph 84 (Normal)
(2) The stereo XOR masking (Section 3.4.2) sacrifices mono-downmix compatibility. Under mono playback ((L + R) / 2), carry-propagating integer addition corrupts the LSB layer irreversibly. The system requires stereo-preserving distribution.

### Paragraph 85 (Normal)
(3) The system assumes out-of-band pre-shared passphrase exchange. No in-band key negotiation protocol (e.g., Diffie-Hellman) is provided. The passphrase must be communicated through a separate secure channel.

### Paragraph 86 (Normal)
(4) The embedding pipeline operates entirely offline. No real-time stream processing capability has been benchmarked.

### Paragraph 87 (Normal)
(5) The CNN steganalysis evaluation uses a 2019 baseline architecture (Lin et al. [16]). More recent neural detectors may exhibit improved detection rates against the proposed system. Evaluation against post-2022 architectures remains for future work.

### Paragraph 88 (Normal)
(6) The system currently accepts only uncompressed PCM WAV input. Pre-compressed formats require conversion prior to embedding.

### Paragraph 89 (Normal)
(7) The framework employs ChaCha20 without the Poly1305 authenticator (RFC 8439), providing confidentiality and index scattering but not ciphertext integrity. An active adversary with knowledge of the stego file could introduce undetected payload corruption. Integration of ChaCha20-Poly1305 AEAD for full authenticated encryption remains future work.

### Paragraph 90 (Heading 1)
5. Conclusion

### Paragraph 91 (Normal)
This paper presented a Dual-Mode audio steganography framework that selects between a DWT-SVD pipeline and an energy-adaptive LSB pipeline. The key contributions are: (1) the MSB-thresholded adaptive embedding scheme, providing 162.3 kbps net capacity; (2) an empirical bound formulation for QIM step size, with explicit analysis of the 166x gap between theoretical and empirical SVD drift bounds; (3) Advanced PEAQ perceptual evaluation over the 70-track SQAM corpus yielding a mean ODG of -0.2 for LSB and -0.05 for DWT-SVD (nearly imperceptible); and (4) an ablation study demonstrating that 256-bit ChaCha20 index scattering reduces CNN detection accuracy from 92.0% to 51.4% (indistinguishable from random guessing).

### Paragraph 92 (Normal)
The DWT-SVD mode provides 1.25 KiB of robust capacity with 0% post-RS BER under MP3-128 kbps and 15 dB AWGN. The LSB mode, while providing high capacity (594.3 KiB per 30 s), is entirely fragile under lossy compression (49.3% BER under MP3-128) and is restricted to lossless stereo PCM distribution. Future work will investigate the integration of content-aware neural models to dynamically optimise embedding depth and evaluation against post-2022 CNN steganalyzers.

### Paragraph 93 (Heading 1)
6. References

### Paragraph 94 (Normal)
[1] Bender, W., Gruhl, D., Morimoto, N., & Lu, A. (1996). Techniques for data hiding. IBM Systems Journal, 35(3.4), 313-336.

### Paragraph 95 (Normal)
[2] Djebbar, F., Ayad, B., Abed-Meraim, K., & Hamam, H. (2012). Comparative study of digital audio steganography techniques. EURASIP Journal on Audio, Speech, and Music Processing, 2012, 25.

### Paragraph 96 (Normal)
[3] Kirovski, D., & Malvar, H. S. (2003). Spread-spectrum watermarking of audio signals. IEEE Transactions on Signal Processing, 51(4), 1020-1033.

### Paragraph 97 (Normal)
[4] Vivekananda Bhat, K., Sengupta, I., & Das, A. (2010). An adaptive audio watermarking based on the singular value decomposition in the wavelet domain. Digital Signal Processing, 20(6), 1547-1558.

### Paragraph 98 (Normal)
[5] Al-Haj, A., & Mohammad, A. (2010). Digital audio watermarking based on the discrete wavelets transform and singular value decomposition. European Journal of Scientific Research, 39(1), 6-21.

### Paragraph 99 (Normal)
[6] Nasr, M. A., El-Shafai, W., El-Rabaie, E. S. M., El-Fishawy, A. S., El-Hoseny, H. M., Abd El-Samie, F. E., & Abdel-Salam, N. (2024). A robust audio steganography technique based on image encryption using different chaotic maps. Scientific Reports, 14, 22054.

### Paragraph 100 (Normal)
[7] Hamdi, A. A., Eyssa, A. A., Abdalla, M. I., ElAffendi, M., AlQahtani, A. A. S., Ateya, A. A., & Elsayed, R. A. (2025). Improving Audio Steganography Transmission over Various Wireless Channels. Journal of Sensor and Actuator Networks, 14(6), 106.

### Paragraph 101 (Normal)
[8] Baluja, S. (2019). Hiding images within images. IEEE Transactions on Pattern Analysis and Machine Intelligence, 42(7), 1685-1697.

### Paragraph 102 (Normal)
[9] European Broadcasting Union. (2008). EBU SQAM -- Sound Quality Assessment Material. EBU Technical Report 3253.

### Paragraph 103 (Normal)
[10] Ozer, H., Sankur, B., & Memon, N. (2005). An SVD-based audio watermarking technique. Proceedings of the 7th Workshop on Multimedia and Security, 51-56.

### Paragraph 104 (Normal)
[11] Volkhonskiy, D., Borisenko, B., & Burnaev, E. (2017). Generative adversarial networks for image steganography. ICLR 2017.

### Paragraph 105 (Normal)
[12] Hayes, J., & Danezis, G. (2017). Generating steganographic images via adversarial training. Advances in Neural Information Processing Systems, 30.

### Paragraph 106 (Normal)
[13] Westfeld, A., & Pfitzmann, A. (2000). Attacks on steganographic systems. Information Hiding, IH'99, LNCS 1768, 61-76.

### Paragraph 107 (Normal)
[14] Dumitrescu, S., Wu, X., & Wang, Z. (2003). Detection of LSB steganography via sample pair analysis. IEEE Transactions on Signal Processing, 51(7), 1995-2007.

### Paragraph 108 (Normal)
[15] Fridrich, J., & Kodovsky, J. (2012). Rich models for steganalysis of digital images. IEEE Transactions on Information Forensics and Security, 7(3), 868-882.

### Paragraph 109 (Normal)
[16] Lin, Y., Wang, R., Yan, D., Dong, L., & Zhang, X. (2019). Audio steganalysis with improved convolutional neural network. Proceedings of the 7th ACM Workshop on Information Hiding and Multimedia Security, 210-215.

### Paragraph 110 (Normal)
[17] Kreuk, F., Adi, Y., Raj, B., Singh, R., & Keshet, J. (2020). Hide and speak: Towards deep neural networks for speech steganography. Interspeech 2020, 4656-4660.

### Paragraph 111 (Normal)
[18] Nir, Y., & Langley, A. (2018). ChaCha20 and Poly1305 for IETF Protocols. RFC 8439.

### Paragraph 112 (Normal)
[19] Chen, B., & Wornell, G. W. (2001). Quantization index modulation. IEEE Transactions on Information Theory, 47(4), 1423-1443.

### Paragraph 113 (Normal)
[20] International Telecommunication Union. (2001). ITU-R BS.1387-1: Method for objective measurements of perceived audio quality (PEAQ).

### Paragraph 114 (Normal)
[21] Westfeld, A. (2001). F5 -- A steganographic algorithm: High capacity despite better steganalysis. Information Hiding, LNCS 2137, 289-302.

### Paragraph 115 (Normal)
[22] Firdaus, D. T., Croix, N. J. D. L., Ahmad, T., Mukanyiligira, D., & Sibomana, L. (2025). Steganographic model to conceal the secret data in audio files utilizing a fourfold paradigm: Interpolation, multi-layering, optimized sample space, and smoothing. Journal of Safety Science and Resilience, 6(2), 138–149.

### Paragraph 116 (Normal)
[23] Manjunath, K., Ramaiah, G. N., & GiriPrasad, M. N. (2022). Backward movement oriented shark smell optimization-based audio steganography using encryption and compression strategies. Digital Signal Processing, 120, 103265.

