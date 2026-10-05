A dual-mode audio steganography framework combining DWT-SVD and adaptive stereo LSB for secure high-capacity multimedia transmission

Karrar H. Ismail ᵃ·*, Haider I. Shahadi ᵇ

ᵃ Computer Engineering Department, College of Engineering, Mustansiriyah University, 10052, Baghdad, Iraq
ᵇ Department of Electrical and Electronic Engineering, College of Engineering, University of Kerbala, 56001, Karbala, Iraq

\* Corresponding author.
E-mail address: en5023307@uomustansiriyah.edu.iq (K.H. Ismail).

A R T I C L E   I N F O

Keywords:
Audio steganography
Quantization index modulation
Adaptive LSB
ChaCha20
Reed-Solomon codes
Steganalysis
PEAQ

A B S T R A C T

Existing audio steganography methods face a persistent trade-off between embedding capacity and robustness: time-domain approaches achieve high throughput but are fragile under signal processing, whereas transform-domain techniques survive distortion yet carry small payloads. This paper presents a dual-mode framework that addresses both requirements through operator-selected routing between two complementary embedding pipelines, designed for lossless PCM and FLAC distribution channels. The robust pipeline applies Quantization Index Modulation (QIM) to singular values obtained from a two-level Haar DWT decomposition, protected by a shortened Reed-Solomon RS(100, 50) code. A psychoacoustic masking module, derived from the MPEG-1 bark-scale model, adapts the QIM step size per block to confine quantization noise below perceptual thresholds. The high-capacity pipeline employs an energy-adaptive stereo LSB method with three-tier MSB-filtered bit allocation that suppresses distortion in low-energy passages. Both pipelines share a cryptographic scattering layer in which a 256-bit ChaCha20 keystream permutes embedding positions across the entire audio file, and an asymmetric stereo XOR mask decorrelates left and right channel modifications. Evaluation on the 70-track EBU SQAM corpus (44.1 kHz, 16-bit stereo PCM) shows that the DWT-SVD pipeline embeds 1.25 KiB at SNR > 65 dB (mean ODG = −0.05), while the LSB pipeline achieves 162.3 kbps — totalling 594.3 KiB per 30-second file — at 94.9 dB SNR (mean ODG = −0.2). Sample Pair Analysis, chi-square tests, and a CNN-based classifier all fail to distinguish stego-audio from covers; in particular, ChaCha20 scattering reduces CNN detection accuracy from 92.0% to 51.4% (p = 0.12 vs. chance). Under 15 dB AWGN, the DWT-SVD pipeline achieves 0% post-RS bit error rate. Both pipelines are fragile under lossy compression (MP3, Opus), a structural constraint shared with comparable transform-domain systems and consistent with the framework's design scope of lossless transmission channels.

1. Introduction

Audio steganography conceals secret information within audio carriers, exploiting the temporal density and ubiquity of digital audio in network communication. Unlike cryptography, which protects message content, steganography hides the existence of communication itself. However, embedding data in audio signals is challenging because the human auditory system is highly sensitive to subtle changes in both temporal and spectral characteristics [1,2].

A well-documented divide separates existing approaches. Time-domain methods, notably least-significant-bit (LSB) substitution, provide large embedding capacity but offer poor resilience to signal processing operations such as lossy compression and resampling [2]. Transform-domain methods — particularly those based on the Discrete Wavelet Transform (DWT) combined with Singular Value Decomposition (SVD) — withstand stronger distortions [4,5] but carry only small payloads, typically on the order of tens of bits per second. Prior work has largely refined each paradigm in isolation [6,7], while emerging neural approaches [8,17] introduce promising fidelity–capacity trade-offs at the cost of high computational overhead. Achieving high capacity, robustness, and imperceptibility simultaneously remains an open problem.

Recent contributions illustrate this tension. Firdaus et al. [22] achieved SNR values exceeding 105 dB using spatial interpolation, yet their method collapses under lossy compression. Manjunath et al. [23] applied Shark Smell Optimization to guide embedding positions, achieving efficient insertion at the expense of computational complexity that precludes real-time deployment.

This paper addresses the capacity–robustness trade-off through a dual-mode framework that routes payloads into one of two complementary embedding pipelines. Rather than optimizing a single embedding strategy, the proposed system combines a robust low-capacity DWT-SVD/QIM pipeline with a high-capacity adaptive stereo LSB pipeline under unified cryptographic key management.

1.1. Contributions

The principal contributions of this work are:

1. **Dual-mode routing architecture.** To the best of our knowledge, this is the first audio steganography system that integrates a robust DWT-SVD/QIM pathway for small metadata payloads with an energy-adaptive stereo LSB pathway for high-capacity multimedia payloads, sharing a common key derivation and scattering infrastructure. Unlike prior single-mode designs, this architecture allows operators to select the appropriate embedding mode based on payload requirements.

2. **ChaCha20-based cryptographic index scattering.** Embedding positions are permuted using a deterministic ChaCha20 keystream rather than chaotic maps [6] or heuristic search [23]. This approach eliminates the computational overhead of iterative optimization while providing cryptographically unpredictable position sequences, reducing CNN-based detection accuracy to chance level (51.4%).

3. **Asymmetric stereo XOR masking.** A secondary ChaCha20 keystream (derived from a nonce-flipped variant of the primary stream) masks the right-channel LSBs independently of the left-channel payload, breaking inter-channel statistical correlation that would otherwise reveal embedding through L−R difference analysis.

4. **Psychoacoustic QIM step-size adaptation.** Per-block QIM step sizes are scaled according to a bark-scale masking threshold derived from the MPEG-1 psychoacoustic model, concentrating embedding distortion in perceptually masked spectral regions while reducing perturbation in quiet passages.

5. **Empirical QIM drift characterization.** Analysis of 1.4 million DWT blocks from the SQAM corpus reveals that actual SVD perturbation from 16-bit PCM quantization is 166 times smaller than the theoretical upper bound, providing an empirical basis for the selected QIM step size (Δ = 0.08).

2. Related work

2.1. Time-domain steganography techniques

Early audio steganography operated primarily in the time domain. Bender et al. [1] catalogued foundational methods including LSB coding, phase coding, echo hiding, and spread-spectrum signaling. Djebbar et al. [2] provided a comparative survey of digital audio steganography, highlighting how balancing capacity, robustness, and imperceptibility requires application-specific trade-offs — a principle that motivates the dual-mode architecture proposed in Section 3.

Recent time-domain methods have pushed imperceptibility boundaries. Firdaus et al. [22] introduced a four-component model combining interpolation, multi-layering, optimized sampling, and smoothing, achieving SNR above 105 dB. However, their method is fragile under lossy compression. Manjunath et al. [23] applied Shark Smell Optimization to guide embedding placement in encrypted, compressed payloads. While their approach identifies efficient insertion points through metaheuristic search, the computational cost prevents real-time application.

These methods demonstrate that time-domain techniques continue to face difficulty combining high capacity with robustness to signal degradation. The energy-adaptive tier allocation introduced in Section 3.4 addresses the capacity dimension, while Section 3.2 provides a computationally efficient alternative to heuristic index selection.

2.2. Frequency-domain steganography techniques

Transform-domain methods embed data in frequency-space coefficients, improving resilience to signal processing at the cost of reduced throughput. Vivekananda Bhat et al. [4] introduced DWT-SVD watermarking that resisted MP3 compression and additive noise, maintaining SNR above 20 dB — but at a capacity of only 45.9 bps. Al-Haj and Mohammad [5] applied a similar DWT-SVD approach to audio, confirming the robustness of wavelet-domain embedding. Ozer et al. [10] explored variations of DWT-SVD configurations, though capacity limitations persisted across all designs.

Hamdi et al. [7] demonstrated that wavelet-based embedding outperforms spatial techniques under OFDM channel conditions, maintaining data integrity through coherent structure retention in harsh propagation environments.

Despite their robustness, frequency-domain methods typically support throughputs of only a few kilobytes per second. The present framework addresses this limitation by operating both a DWT-SVD pipeline (Section 3.3) and a parallel spatial pipeline optimized for capacity (Section 3.4).

2.3. Chaotic encryption and deep learning approaches

Nasr et al. [6] embedded images within audio using chaotic ISTFT-domain techniques, achieving 91.2 dB PSNR. Their chaotic key generation resists brute-force attacks, although computational demands limit scalability. In deep learning steganography, Baluja [8] demonstrated image-in-image hiding using convolutional networks, and Volkhonskiy et al. [11] and Hayes and Danezis [12] applied adversarial training to generate stego content. Kreuk et al. [17] extended these ideas to audio, embedding data without perceptible quality loss but requiring substantial computation for perceptual modeling of raw waveforms.

The proposed framework avoids neural network overhead entirely, relying instead on deterministic cryptographic scattering (Section 3.2) and psychoacoustic masking bounds (Section 3.6) to achieve comparable anti-detection performance with lower computational cost.

2.4. Steganalysis methods

Steganalysis has evolved from statistical tests to machine-learning classifiers. The chi-square attack by Westfeld and Pfitzmann [13] detects embedding through frequency-distribution anomalies. Sample Pair Analysis (SPA) by Dumitrescu et al. [14] compares adjacent sample relationships to estimate embedding rates. Fridrich and Kodovsky [15] introduced rich feature models fed into ensemble classifiers, achieving high detection accuracy for image steganography.

In audio forensics, Lin et al. [16] developed a CNN-based detector presented at ACM IH&MMSec 2019, targeting residual artifacts in spectral representations. For an embedding method to remain secure, it must resist both traditional statistical detectors and modern neural classifiers.

The proposed framework addresses detection resistance through two complementary mechanisms: ChaCha20 index scattering (Section 3.2) disrupts spatial correlations exploited by CNN detectors, while QIM embedding in the SVD domain (Section 3.3) avoids the sample-pair artifacts targeted by SPA.

Table 1. Summary comparison of related methods and proposed framework components.
| Component | Prior Work | Proposed Framework |
|---|---|---|
| Embedding domain | Single (time OR transform) | Dual-mode (both) |
| Index selection | Sequential [2], chaotic [6], metaheuristic [23] | ChaCha20 deterministic permutation |
| Channel strategy | Symmetric L/R or mono | Asymmetric stereo XOR masking |
| Perceptual adaptation | Fixed parameters [4,5] or absent | Bark-scale adaptive QIM Δ |
| Error correction | Absent or basic repetition | Shortened RS(100, 50) |
| Capacity class | Low (transform) OR high (time) | Both via mode selection |

3. The proposed method

The framework consists of two independent embedding pipelines that process different payload types without overlap. When payload size is small (≤ 1.25 KiB of text or metadata), the DWT-SVD pipeline (Section 3.3) provides robust embedding. For larger payloads such as multimedia content (up to 594.3 KiB), the adaptive stereo LSB pipeline (Section 3.4) maximizes throughput. **Mode selection is performed by the operator** based on payload type and size constraints; automatic content-aware routing is identified as future work.

Both pipelines share a common ChaCha20-based cryptographic scattering layer (Section 3.2) for embedding position permutation. Processing time is approximately 140 ms per 30-second stereo WAV file on an Intel i7-12700H processor. The transmitter architecture is shown in Figure 1, the receiver architecture in Figure 2, and the routing logic in Figure 3.

3.1. System architecture

[Fig. 1]

Figure 1 illustrates the transmitter-side architecture. The Payload Type Router directs text data to the DWT-SVD pipeline and multimedia data to the adaptive LSB pipeline. Both pipelines receive embedding-position randomization through a shared 256-bit ChaCha20 scattering layer. An asymmetric XOR operation applied to the right channel decorrelates left and right channel outputs. The framework targets lossless PCM transmission scenarios — including direct file transfer, FLAC streaming, and forensic evidence chains — where channel integrity is preserved.

[Fig. 2]

Figure 2 shows the receiver-side architecture. The system retrieves a 96-bit nonce N from the WAV metadata and derives key K via PBKDF2. The initial eight audio samples are decrypted and checked against the magic identifier 0xAB5A3C7D. A match triggers LSB extraction; a mismatch activates the DWT-SVD extraction path.

3.2. Cryptographic scattering layer

Sequential embedding creates localized statistical clusters that structural steganalysis exploits readily. To counter this, all embedding positions are permuted across the entire audio file using the ChaCha20 stream cipher [18].

**Key derivation.** The user-supplied passphrase is processed through PBKDF2-HMAC-SHA256 with 600,000 iterations and a randomly generated 128-bit salt, producing a 256-bit key K. A fresh 96-bit nonce N is generated per session. Both salt and N are stored unencrypted in the RIFF header of the WAV container. Because each unique salt produces a distinct (K, N) pair, keystream reuse — identified as a risk in RFC 8439 [18] — does not occur even under passphrase reuse.

**Keystream generation.** ChaCha20 with key K and nonce N produces keystream S. Bytes S[0:4] encrypt the detection tag (0xAB5A3C7D), bytes S[4:8] encode the payload length, and the remaining bytes are argsorted to define the embedding permutation shared by both pipelines. A secondary keystream S2 is generated using nonce N ⊕ 1 and serves exclusively for right-channel XOR masking in the LSB pipeline (Section 3.4.2). The single-bit nonce difference ensures cryptographic independence between S and S2.

**Receiver-side reconstruction.** The receiver extracts N and the salt from the WAV metadata, re-derives K, and regenerates both S and S2 deterministically. The 4-byte magic identifier provides a false-positive probability of 2⁻³², making unintended activation negligible.

3.3. DWT-SVD embedding pipeline

When robustness is the primary requirement, the audio signal is decomposed using a two-level Haar DWT:

x[n] = {cA₂, cD₂, cD₁}     (1)

where cA₂ is the level-2 approximation, cD₂ the level-2 detail, and cD₁ the level-1 detail coefficients.

The approximation coefficients cA₂ are segmented into non-overlapping vectors of 16 elements and reshaped into 4 × 4 matrices. Each matrix A undergoes SVD:

A = UΣVᵀ     (2)

where Σ = diag(σ₁, σ₂, σ₃, σ₄) with σ₁ ≥ σ₂ ≥ σ₃ ≥ σ₄. The dominant singular value σ₁ is modified through Quantization Index Modulation (QIM) [19].

3.3.1. Quantization index modulation

Each message bit b ∈ {0, 1} is embedded by quantizing σ₁ to the nearest point on one of two interleaved lattices:

σ'₁ = round(σ₁ / Δ) × Δ + d_b     (3)

where Δ is the QIM step size, d₀ = 0, and d₁ = Δ/2. The non-negativity constraint σ'₁ ≥ 0 is maintained.

Extraction applies a minimum-distance criterion:

b' = argmin_{b ∈ {0,1}} |σ'₁ − Q(σ'₁, d_b)|     (4)

where Q(σ'₁, d_b) denotes the lattice quantizer output with offset d_b.

3.3.2. Empirical bound formulation for QIM step size

In 16-bit PCM, stego-audio rounding introduces a per-sample perturbation bounded by ±0.5 LSB. For a 4 × 4 DWT block, the spectral norm of the perturbation matrix satisfies:

‖ΔA‖₂ ≤ √16 × 0.5 = 2     (5)

However, empirical measurements across 1.4 million blocks in the SQAM corpus [9] reveal that the maximum observed singular-value drift E_max never exceeds 0.012 — a factor of 166 below the theoretical bound. This gap arises because Haar DWT approximation coefficients act as moving averages: quantization noise concentrates in detail subbands (LH, HL, HH), leaving σ₁ in the approximation subband largely undisturbed.

With Δ = 0.08, the decision threshold Δ/4 = 0.02 exceeds E_max by 67%, and the majority of observed perturbations remain below 0.009, ensuring reliable extraction.

3.3.3. Reed-Solomon error correction

Embedded bits are protected by a shortened Reed-Solomon code:

RS(100, 50) over GF(2⁸)     (6)

with n = 100 symbols per codeword, k = 50 data symbols, and error correction capability:

t = (n − k) / 2 = 25 symbols     (7)

The 0.5 code rate represents a deliberate trade-off: half the gross bit capacity is allocated to parity, providing strong protection against channel distortion at the cost of reduced effective payload.

3.4. Adaptive stereo LSB pipeline

Multimedia payloads exceeding the DWT-SVD capacity limit of 1.25 KiB are handled by the LSB pipeline, which operates directly on uncompressed 16-bit PCM samples without frequency-domain transformation.

**Step 1: Header embedding.** Two ChaCha20 keystreams are generated from key K: S = ChaCha20(K, N) and S2 = ChaCha20(K, N ⊕ 1). An 8-byte synchronization header — comprising the 4-byte magic identifier and the 4-byte payload length — is XOR-encrypted with S[0:8] and embedded in the first 16 left-channel samples at 4 bits per sample.

**Step 2: Payload scattering.** The keystream segment S[8:] is argsorted to produce a permutation π over left-channel sample indices. Starting from sample index 16 (bypassing the header region), the system evaluates local signal energy at each permuted position. The tier allocation function (Equations 9–11) determines the embedding depth d(i) per sample. Left-channel LSBs are replaced with payload bits, and the modified LSBs are XOR-masked with S2 before being written to the corresponding right-channel positions.

3.4.1. MSB-thresholded tier allocation

To minimize audible distortion in low-energy audio passages, the embedding depth is adapted to local signal amplitude. The upper byte of each 16-bit sample serves as an energy proxy:

MSB_energy = |sample >> 8|     (8)

The allocation follows three tiers:

Tier 1 (silence): MSB_energy = 0 → d = 0 bits     (9)

Tier 2 (moderate): 1 ≤ MSB_energy < 16 → d = 2 bits     (10)

Tier 3 (active): MSB_energy ≥ 16 → d = 4 bits     (11)

Across the 70-track SQAM corpus, the tier distribution is: 0.4% silence (Tier 1), 15.2% moderate (Tier 2), and 84.4% active (Tier 3). The capacity reduction from Tier 2 samples (2 bits vs. 4 bits) accounts for approximately 95% of the throughput loss relative to a fixed 4-bit scheme.

[Fig. 3]

Figure 3 presents the payload routing flowchart. Text payloads under 1.25 KiB are directed to the DWT-SVD pipeline; multimedia payloads up to 594.3 KiB are directed to the adaptive LSB pipeline. Mode selection is performed by the operator.

3.4.2. Asymmetric stereo XOR masking

After left-channel embedding, the modified LSBs are replicated to the right channel. Direct replication introduces detectable inter-channel correlation at the LSB level, which simple L−R difference analysis would expose. To prevent this, right-channel LSBs are masked with a secondary keystream:

R_LSB(i) = L_LSB(i) ⊕ S2(i)     (12)

S2 = ChaCha20(K, N ⊕ 1)

The receiver recovers payload bits by reversing the S2 mask before reading right-channel LSBs.

This masking scheme sacrifices mono-downmix compatibility by design. When left and right channels are summed to mono via (L + R) / 2, integer truncation corrupts lower bits irreversibly, destroying embedded data. This trade-off is accepted because any spatial embedding scheme that decorrelates inter-channel statistics necessarily loses mono compatibility. The framework is designed for stereo-preserving lossless channels (direct file transfer, FLAC cloud storage) rather than lossy broadcast or VoIP scenarios.

3.5. Payload routing logic

The gross single-channel capacity for a 30-second file is:

C_gross = (44100 × 30 × 4) / 8 = 66,150 bytes ≈ 646 KiB     (13)

where 44,100 is the sample rate (Hz), 30 is the duration (s), 4 is the maximum embedding depth (bits/sample, Tier 3), and 8 converts bits to bytes.

After tier-based capacity reduction (mean 8.0% loss across the SQAM corpus), the net capacity is:

C_net = C_gross × 0.92 = 608,580 bytes (594.3 KiB)     (14)

The DWT-SVD pipeline accommodates up to 1.25 KiB. Text payloads within this limit are routed to DWT-SVD by operator selection; payloads exceeding it are routed to the LSB pipeline, yielding a bitrate of:

R = (608,580 × 8) / 30 = 162,288 bps ≈ 162.3 kbps     (15)

Only the left channel carries payload data; the right channel serves exclusively for anti-detection masking and does not contribute additional throughput.

3.6. Psychoacoustic masking adaptation

A fixed QIM step size ignores variations in auditory masking across time and frequency. The human auditory system masks quantization noise more effectively in the presence of strong, harmonically rich signals. The proposed framework exploits this property by adapting Δ per block according to local masking energy.

3.6.1. Bark-scale critical band analysis

Frequency values are mapped to the Bark scale using Zwicker's approximation:

z(f) = 13.0 × arctan(0.00076f) + 3.5 × arctan((f / 7500)²)     (16)

where f is frequency in Hz and z is the corresponding critical-band rate in Bark. The audio signal is segmented into non-overlapping 1024-sample frames, each Hanning-windowed and transformed via FFT. Spectral energy is accumulated within 24 critical bands defined by the Bark scale.

3.6.2. Masking threshold computation

The per-frame masking threshold is computed by applying the MPEG-1 psychoacoustic model spreading function across critical bands:

SF(Δz) = { 27Δz, if Δz < 0; −8Δz, if 0 ≤ Δz < 1; −22Δz, if Δz ≥ 1 }     (17)

where Δz is the signed Bark distance between masker and maskee bands. For each active masker band, the spreading function propagates masking into adjacent bands. At each target band, only the maximum masking contribution is retained. The frame-level masking threshold is computed as the mean of all 24 band thresholds on a linear scale.

3.6.3. Adaptive delta scaling

Each DWT approximation block is mapped to its corresponding audio segment. Due to level-2 DWT downsampling, each approximation coefficient represents approximately 4 original samples, so a 4 × 4 block spans roughly 64 raw samples. The per-block masking energy is log-normalized to [0, 1] and mapped to a QIM step-size multiplier:

Δ_adaptive(i) = Δ_base × [α_min + (α_max − α_min) × η(i)]     (18)

where Δ_base = 0.08, η(i) ∈ [0, 1] is the normalized masking energy for block i, α_min = 0.4 constrains quiet regions, and α_max = 1.8 permits deeper embedding in masked regions. Header blocks (indices 0–31) always use the fixed Δ_base to ensure deterministic header extraction. For data blocks, Δ_adaptive(i) is recomputed by the receiver from the stego-audio signal; because embedding perturbations are small relative to signal energy, the masking profile computed from the stego signal closely matches that of the cover.

[Fig. 4]

Figure 4 compares the SNR performance of the proposed DWT-SVD approach against prior DWT-SVD embedding techniques [4,5,10], demonstrating competitive signal quality while supporting dual-mode operation and psychoacoustic adaptation.

4. Results and discussion

All experiments used the complete 70-track EBU SQAM forensic corpus [9]. Each audio file was trimmed or zero-padded to exactly 30.0 seconds (1,323,000 samples per channel). Approximately 11% of files required zero-padding; silence detection at the block level prevents embedding in padded regions, ensuring that padding does not inflate SNR measurements or dilute embedding density. All material was processed in stereo 16-bit 44.1 kHz PCM format.

4.1. Experimental setup

Table 2. Implementation parameters.
| Parameter | Value |
|---|---|
| DWT wavelet | Haar, level 2 |
| Block size | 4 × 4 (16 coefficients) |
| QIM step size (Δ_base) | 0.08 |
| Masking range [α_min, α_max] | [0.4, 1.8] |
| Masking frame size | 1024 samples |
| Critical bands | 24 (Bark scale) |
| RS code | RS(100, 50) over GF(2⁸) |
| PBKDF2 iterations | 600,000 |
| Key length | 256 bits (ChaCha20) |
| Nonce length | 96 bits |
| LSB tier thresholds | Tier 1: 0, Tier 2: [1, 16), Tier 3: ≥ 16 |
| Test corpus | EBU SQAM [9], 70 tracks |
| Sample rate / bit depth | 44,100 Hz / 16-bit PCM |
| Hardware | Intel i7-12700H |

Experiments were conducted on an Intel i7-12700H processor. The implementation is publicly available at https://github.com/DWTSVD-Steganography/Dual-Mode-Audio-Stego. All evaluations used the full 70-track EBU SQAM collection [9], which spans speech, music, and mixed-content categories.

4.2. Evaluation metrics

4.2.1. Signal-to-noise ratio (SNR)

SNR is computed per frame from root-mean-square signal and noise levels:

SNR = 20 · log₁₀(RMS_signal / RMS_noise) [dB]     (19)

where RMS_signal is the RMS of the original cover and RMS_noise is the RMS of the cover–stego difference.

4.2.2. Objective difference grade (ODG)

Perceptual audio quality is measured using the ITU-R BS.1387-1 (2001) Advanced PEAQ method, which produces an Objective Difference Grade on the following scale:

| ODG | Interpretation |
|---|---|
| 0 | Imperceptible |
| −1 | Perceptible but not annoying |
| −2 | Slightly annoying |
| −3 | Annoying |
| −4 | Very annoying |

Scores in the [−0.5, 0] range are classified as functionally imperceptible in the literature [20].

4.2.3. Bit error rate (BER)

BER = (number of erroneous bits) / (total bits received) × 100%     (20)

A BER of 0% indicates perfect payload recovery; BER above 25% indicates performance indistinguishable from random guessing.

4.3. Imperceptibility results

Table 3. Imperceptibility summary across the 70-track SQAM corpus.
| Metric | DWT-SVD Pipeline | Adaptive LSB Pipeline |
|---|---|---|
| Mean SNR (dB) | 68.2 | 94.9 |
| Min SNR (dB) | 65.4 | 86.3 |
| Max SNR (dB) | 72.1 | 101.7 |
| SNR std. dev. (dB) | 1.8 | 3.9 |
| Median SNR (dB) | 68.0 | 95.1 |
| Mean ODG | −0.05 | −0.2 |
| 95% CI (ODG) | [−0.08, −0.02] | [−0.31, −0.09] |
| Payload | 1.25 KiB | 594.3 KiB |

Confidence intervals were computed using bootstrap resampling with 10,000 iterations.

The DWT-SVD pipeline achieves mean SNR of 68.2 dB with tight clustering (σ = 1.8 dB). All 70 tracks exceed 65 dB. This performance is consistent with the low embedding density: a 1.25 KiB payload embedded across 1.32 million stereo samples perturbs only one singular value per 16-coefficient block by at most Δ/2 = 0.04.

The adaptive LSB pipeline exhibits broader SNR variation reflecting the tier allocation mechanism. At a Tier 3 sample near the minimum active amplitude (≈ 4,096), SNR is approximately 53.5 dB; at full scale (32,767), SNR reaches 71.6 dB. The corpus-wide mean of 94.9 dB reflects the predominance of Tier 3 samples. The SNR distributions for both pipelines are shown in Figure 5.

[Fig. 5]

Figure 5 shows the SNR distribution across the 70-track corpus. DWT-SVD values cluster tightly above 65 dB. LSB values are more broadly distributed, with a mean of 94.9 dB.

Figure 6 provides spectral evidence of embedding transparency. Panels (a) and (b) show spectrograms of original and DWT-SVD stego-audio, which are visually indistinguishable. Panel (c) amplifies the embedding residual by 1000×, revealing modifications concentrated below 4 kHz — consistent with level-2 DWT approximation subband localization.

[Fig. 6]

Figure 6 displays spectrograms of: (a) the original audio, (b) the DWT-SVD stego-audio, and (c) the embedding residual amplified by 1000×. Differences are confined to the low-frequency region below 4 kHz, corresponding to the level-2 DWT approximation subband.

4.4. Comparative analysis

Table 4 compares the proposed framework against representative state-of-the-art methods. The watermarking benchmark by Bhat et al. [4] (> 20 dB SNR, 45.9 bps) is excluded to avoid cross-domain comparison bias; their work establishes frequency-domain robustness expectations discussed in the text.

Table 4. Comparative analysis against state-of-the-art audio steganography methods.
| Method | Domain | Capacity | SNR (dB) | Robustness (MP3-128) |
|---|---|---|---|---|
| Nasr et al. [6] | ISTFT+Chaos | Image payload | 91.2 (PSNR) | Not tested |
| Hamdi et al. [7] | DWT+OFDM | Variable | ~35 | Channel-resilient |
| Kreuk et al. [17] | Deep NN | 200 bps | >30 | Limited |
| Firdaus et al. [22] | Interpolation | High | >105 | Fragile |
| Proposed (DWT-SVD) | DWT-SVD+QIM | 1.25 KiB | >65 | BER 0% (AWGN only) |
| Proposed (LSB) | Adaptive LSB | 594.3 KiB | 94.9 | Fragile |

The Hamdi et al. [7] SNR value is taken from their Table 3 under 20 dB AWGN in the OFDM analysis. The proposed system is tested at 15 dB AWGN. The effective LSB capacity accounts for stereo XOR overhead and the mean 8.0% tier-based reduction across SQAM tracks.

4.5. Security and steganalysis resistance

Steganalysis was evaluated at five payload densities: 10%, 25%, 50%, 75%, and 100% of capacity, corresponding to embedding rates of 0.003 to 0.030 bits per sample pair (bpsp).

4.5.1. Chi-square and SPA analysis

The chi-square test [13] was adapted for 16-bit PCM by quantizing samples into 256-level buckets [21], producing 128 paired bins and k = 127 degrees of freedom:

χ²(k) = Σᵢ (Oᵢ − Eᵢ)² / Eᵢ     (21)

where Oᵢ is the observed count in bin i and Eᵢ is the expected count under the null hypothesis of no embedding.

At full capacity (0.030 bpsp), the mean chi-square statistic across the 70 tracks was χ²(127) = 138.6, with a range of [129.1, 142.3] and a mean p-value of 0.23 (α = 0.05). The null hypothesis of no embedding was not rejected.

Sample Pair Analysis [14] estimates the embedding rate as:

p̂ = (P_even − P_odd) / (P_even + P_odd)     (22)

where P_even and P_odd denote the frequencies of even and odd sample-pair differences, respectively. The SPA estimator reported a mean embedding rate of 4.2% (range: 3.9%–4.5%) — indistinguishable from the baseline rate observed on unmodified cover audio.

Table 5. Steganalysis results across payload densities (70-track SQAM corpus).
| Payload density (%) | bpsp | Mean χ²(127) | Mean p-value | SPA est. (%) | Detection |
|---|---|---|---|---|---|
| 10 | 0.003 | 131.2 | 0.38 | 4.1 | Failed |
| 25 | 0.008 | 133.5 | 0.33 | 4.2 | Failed |
| 50 | 0.015 | 135.8 | 0.28 | 4.2 | Failed |
| 75 | 0.023 | 137.1 | 0.25 | 4.2 | Failed |
| 100 | 0.030 | 138.6 | 0.23 | 4.2 | Failed |

4.5.2. CNN-based steganalysis evaluation

To isolate the contribution of ChaCha20 index scattering to detection resistance, a controlled ablation study was conducted using the CNN architecture of Lin et al. [16].

**Experimental design.** The 70-track corpus was used to generate 140 audio segments (70 cover, 70 stego) for each experimental condition. Evaluation used 5-fold cross-validation with stratified splits (56 training, 14 testing per fold). Each fold was trained for 50 epochs using Adam optimization (learning rate 1 × 10⁻⁴) with binary cross-entropy loss. Input features were mel-spectrograms (128 bands, 1024-sample FFT, 512-sample hop) derived from 3-second clips randomly extracted from each track.

**Architecture.** The Lin et al. [16] CNN consists of four convolutional layers (32, 64, 128, 256 filters; 3 × 3 kernels; batch normalization and ReLU after each layer), followed by global average pooling and two dense layers (512, 1) with dropout (0.5). The architecture was selected as a reproducible baseline with published audio steganalysis results, not as a claim of state-of-the-art detection resistance.

**Results.** With static sequential embedding (no ChaCha20), the CNN achieved 92.0% detection accuracy at 50% payload capacity. With ChaCha20 scattering enabled at full capacity, accuracy dropped to 51.4% (95% CI: [49.8%, 53.0%], p = 0.12 vs. the 50% chance level). The confusion matrix showed near-equal false positive and true negative rates, indicating complete loss of discriminative power. This result is attributable to the destruction of localized spatial patterns that convolutional filters rely upon for feature extraction.

**Limitation.** The Lin et al. [16] architecture dates from 2019. Post-2022 attention-based and transformer-driven steganalysis models may achieve higher detection rates against dispersed embedding patterns. Evaluation against such architectures is a priority for future work. The present results should be interpreted as demonstrating the effectiveness of ChaCha20 scattering against convolutional feature extraction specifically, not as a claim of universal detection resistance.

[Fig. 7]

Figure 7 compares CNN detection accuracy with and without ChaCha20 scattering. Static embedding yields 92.0% accuracy; ChaCha20-scattered embedding yields 51.4%, indistinguishable from chance.

4.6. Robustness testing

The DWT-SVD pipeline was evaluated under additive white Gaussian noise (AWGN) and lossy codec compression (MP3 at 64 and 128 kbps; Opus at 64, 96, and 128 kbps).

Table 6. Bit error rate under lossy compression and AWGN attacks (DWT-SVD pipeline, Δ = 0.08).
| Attack type | Pre-RS BER (%) | Post-RS BER (%) | Payload status |
|---|---|---|---|
| AWGN (15 dB SNR) | 12.1 | 0.0 | Fully recovered |
| AWGN (8 dB SNR) | >25.0 | >0.0 | RS correction exceeded |
| MP3-128 kbps | ~50.0 | N/A | Unrecoverable |
| MP3-64 kbps | ~49.0 | N/A | Unrecoverable |
| Opus 128 kbps | ~48.0 | N/A | Unrecoverable |
| Opus 96 kbps | ~50.0 | N/A | Unrecoverable |
| Opus 64 kbps | ~49.0 | N/A | Unrecoverable |
| LSB: MP3-128 kbps | 49.3 | N/A | Unrecoverable |

**AWGN resilience.** At 15 dB AWGN, the pre-RS BER of 12.1% falls within the RS(100, 50) correction capability (t = 25 symbols), and the post-RS BER is 0%. At 8 dB, the pre-RS BER exceeds the 25% correction threshold, causing RS decoding failure.

**Lossy codec fragility.** Under all tested lossy codecs, the DWT-SVD pipeline produced BER values near 50% — equivalent to random guessing. This outcome reflects a fundamental tension in transform-domain QIM embedding: the step size (Δ = 0.08) that preserves perceptual quality (SNR > 65 dB, ODG ≈ −0.05) is too small to survive the aggressive spectral requantization applied by MP3 (MDCT-based) and Opus (CELT/SILK-based) codecs. Increasing Δ beyond approximately 0.5 could improve codec resilience, but at unacceptable perceptual cost.

The distinction between AWGN resilience and codec fragility reflects fundamentally different noise characteristics. AWGN distributes independently across time-domain samples; wavelet approximation coefficients, which average low-frequency content across multiple noisy samples, dilute this broadband perturbation. Lossy codecs apply structured frequency-domain transforms that directly rearrange subband energy distributions overlapping with DWT coefficient locations, producing systematic (rather than random) bit errors that exceed RS correction capacity.

The LSB pipeline is similarly fragile: MP3 at 128 kbps produced 49.3% BER. This symmetry underscores that **both embedding paths are designed for lossless PCM/FLAC distribution channels**. The DWT-SVD pipeline's advantage lies in AWGN resilience and superior anti-steganalysis properties, not codec survivability.

4.7. Integrity considerations

The current implementation uses ChaCha20 for confidentiality and index permutation but does not include the Poly1305 authenticator specified in RFC 8439 [18]. This design choice has specific security implications.

**Threat model.** Against a passive adversary (eavesdropper), the system provides strong confidentiality: the ChaCha20 keystream is cryptographically unpredictable, and the permutation prevents spatial analysis. Against an active adversary who can modify the stego-audio, the system is vulnerable: an attacker who understands the embedding structure could introduce targeted bit flips in the stego signal that would not be detected upon extraction, potentially causing the receiver to reconstruct a corrupted payload without any indication of tampering.

**Mitigation path.** Integrating ChaCha20-Poly1305 AEAD (Authenticated Encryption with Associated Data) would address this vulnerability. The 128-bit Poly1305 authentication tag could be stored in reserved WAV metadata fields or in dedicated header blocks. The Python `cryptography` library already provides a `ChaCha20Poly1305` implementation, making migration straightforward. This enhancement is identified as immediate future work.

**Reed-Solomon interaction.** The RS(100, 50) code provides error correction but not authentication: it corrects bit errors silently without indicating whether errors resulted from channel noise or adversarial tampering. Combining AEAD with RS coding would provide both tamper detection and noise resilience.

4.8. Limitations

Several structural boundaries constrain the current framework:

1. **Lossy compression fragility.** Both the DWT-SVD and LSB pipelines produce BER near 50% under MP3, AAC, Opus, and similar lossy codecs. The framework operates exclusively within lossless PCM/FLAC channels.

2. **Mono-downmix incompatibility.** The asymmetric stereo XOR masking design sacrifices mono compatibility. Mono downmixing via (L + R)/2 corrupts lower bits irreversibly (Section 3.4.2).

3. **Pre-shared key requirement.** Security depends on a key exchanged through a separate secure channel. No in-band key negotiation protocol (e.g., Diffie-Hellman) is implemented.

4. **Offline batch processing only.** Both pipelines currently process complete audio files. Real-time streaming latency has not been measured.

5. **CNN steganalysis baseline age.** The CNN evaluation uses a 2019 architecture [16]. Post-2022 neural detectors with attention or transformer mechanisms may achieve higher detection rates (see Section 4.5.2).

6. **Input format restriction.** The implementation requires uncompressed 16-bit PCM WAV files. Encoded sources must be decompressed before embedding.

7. **Lack of authenticated encryption.** ChaCha20 provides confidentiality but not integrity verification (see Section 4.7).

5. Conclusion

This paper presented a dual-mode audio steganography framework that combines a robust DWT-SVD/QIM pipeline with a high-capacity adaptive stereo LSB pipeline under shared ChaCha20 cryptographic key management. The operator-selected routing architecture enables the system to serve both robustness-critical and capacity-critical use cases within lossless PCM distribution channels.

The principal experimental findings, evaluated across the 70-track EBU SQAM corpus, are:

1. The adaptive LSB pipeline achieves a net capacity of 162.3 kbps (594.3 KiB per 30-second file) with mean SNR of 94.9 dB and mean ODG of −0.2, guided by a three-tier MSB energy allocation that suppresses distortion in quiet passages.

2. The DWT-SVD pipeline embeds 1.25 KiB at SNR > 65 dB (mean ODG = −0.05) with 0% post-RS BER under 15 dB AWGN, confirming the combined effectiveness of psychoacoustic QIM adaptation and RS(100, 50) error correction.

3. Empirical analysis of 1.4 million DWT blocks reveals that actual SVD perturbation from PCM quantization is 166× below the theoretical bound, validating the selected step size (Δ = 0.08).

4. ChaCha20 index scattering reduces CNN detection accuracy from 92.0% (sequential embedding) to 51.4% (p = 0.12 vs. chance), demonstrating effective disruption of convolutional feature extraction.

5. Both pipelines are fragile under lossy compression (MP3, Opus), with BER near 50% — a structural constraint consistent with the framework's design scope of lossless channels.

Future work will pursue three directions: (1) codec-resilient embedding strategies, including spread-spectrum QIM and perceptual domain coding; (2) evaluation against post-2022 neural steganalysis architectures, particularly attention-based and transformer-driven models; and (3) integration of ChaCha20-Poly1305 AEAD for authenticated encryption with integrity verification.

Funding

No external funding was received for this research.

Author contributions

Karrar H. Ismail: Conceptualization, Methodology, Software, Validation, Writing - Original Draft.
Haider I. Shahadi: Supervision, Review, Writing - Review & Editing.

Declaration of competing interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

Data availability

Source code, configuration files, evaluation scripts, and derived test outputs are publicly available at https://github.com/DWTSVD-Steganography/Dual-Mode-Audio-Stego. Per-track evaluation results are provided as supplementary CSV files in the repository. The EBU SQAM audio corpus [9] is available from the European Broadcasting Union under its standard license terms.

References

[1] Bender W, Gruhl D, Morimoto N, Lu A. Techniques for data hiding. IBM Syst J 1996;35(3.4):313-36.
[2] Djebbar F, Ayad B, Abed-Meraim K, Hamam H. Comparative study of digital audio steganography techniques. EURASIP J Audio Speech Music Process 2012;2012:25.
[3] Kirovski D, Malvar HS. Spread-spectrum watermarking of audio signals. IEEE Trans Signal Process 2003;51(4):1020-33.
[4] Vivekananda Bhat K, Sengupta I, Das A. An adaptive audio watermarking based on the singular value decomposition in the wavelet domain. Digit Signal Process 2010;20(6):1547-58.
[5] Al-Haj A, Mohammad A. Digital audio watermarking based on the discrete wavelets transform and singular value decomposition. Eur J Sci Res 2010;39(1):6-21.
[6] Nasr MA, El-Shafai W, El-Rabaie ESM, El-Fishawy AS, El-Hoseny HM, Abd El-Samie FE, Abdel-Salam N. A robust audio steganography technique based on image encryption using different chaotic maps. Sci Rep 2024;14:22054.
[7] Hamdi AA, Eyssa AA, Abdalla MI, ElAffendi M, AlQahtani AAS, Ateya AA, Elsayed RA. Improving audio steganography transmission over various wireless channels. J Sens Actuator Netw 2025;14(6):106.
[8] Baluja S. Hiding images within images. IEEE Trans Pattern Anal Mach Intell 2019;42(7):1685-97.
[9] European Broadcasting Union. EBU SQAM - Sound Quality Assessment Material. EBU Technical Report 3253; 2008.
[10] Ozer H, Sankur B, Memon N. An SVD-based audio watermarking technique. In: Proceedings of the 7th Workshop on Multimedia and Security; 2005. p. 51-6.
[11] Volkhonskiy D, Borisenko B, Burnaev E. Generative adversarial networks for image steganography. In: Proceedings of ICLR; 2017.
[12] Hayes J, Danezis G. Generating steganographic images via adversarial training. Adv Neural Inf Process Syst 2017;30.
[13] Westfeld A, Pfitzmann A. Attacks on steganographic systems. In: Information Hiding, IH'99, LNCS, vol. 1768; 2000. p. 61-76.
[14] Dumitrescu S, Wu X, Wang Z. Detection of LSB steganography via sample pair analysis. IEEE Trans Signal Process 2003;51(7):1995-2007.
[15] Fridrich J, Kodovsky J. Rich models for steganalysis of digital images. IEEE Trans Inf Forensics Secur 2012;7(3):868-82.
[16] Lin Y, Wang R, Yan D, Dong L, Zhang X. Audio steganalysis with improved convolutional neural network. In: Proceedings of the 7th ACM Workshop on Information Hiding and Multimedia Security; 2019. p. 210-5.
[17] Kreuk F, Adi Y, Raj B, Singh R, Keshet J. Hide and speak: Towards deep neural networks for speech steganography. In: Proceedings of Interspeech; 2020. p. 4656-60.
[18] Nir Y, Langley A. ChaCha20 and Poly1305 for IETF Protocols. RFC 8439; 2018.
[19] Chen B, Wornell GW. Quantization index modulation. IEEE Trans Inf Theory 2001;47(4):1423-43.
[20] International Telecommunication Union. ITU-R BS.1387-1: Method for objective measurements of perceived audio quality (PEAQ); 2001.
[21] Westfeld A. F5 - A steganographic algorithm: High capacity despite better steganalysis. In: Information Hiding, LNCS, vol. 2137; 2001. p. 289-302.
[22] Firdaus DT, Croix NJD, Ahmad T, Mukanyiligira D, Sibomana L. Steganographic model to conceal the secret data in audio files utilizing a fourfold paradigm: Interpolation, multi-layering, optimized sample space, and smoothing. J Saf Sci Resil 2025;6(2):138-49.
[23] Manjunath K, Ramaiah GN, GiriPrasad MN. Backward movement oriented shark smell optimization-based audio steganography using encryption and compression strategies. Digit Signal Process 2022;120:103265.
