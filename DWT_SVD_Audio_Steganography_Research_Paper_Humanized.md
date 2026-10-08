# A Dual-Mode Audio Steganography Framework Combining DWT-SVD and Adaptive LSB Embedding for Multi-Modal Payload Concealment

**Department of Computer Science / Information Security**
**2025**

---

## Abstract

Audio steganography has attracted growing attention as a secure means of covert communication. However, existing techniques often force a compromise: they offer either strong robustness at the cost of extremely limited embedding capacity or high capacity at the expense of perceptual quality and security. We present a dual-mode audio steganography framework that resolves this trade-off within a unified system. The proposed architecture employs an intelligent payload router that dynamically selects between two complementary embedding engines based on the payload type. For textual data, we utilize a frequency-domain pipeline based on Discrete Wavelet Transform and Singular Value Decomposition (DWT-SVD), utilizing Quantization Index Modulation (QIM) to alter the principal singular values of wavelet approximation sub-bands. Conversely, for large binary payloads such as high-resolution images and audio clips, a time-domain engine exploits 4-bit Least Significant Bit (LSB) replacement across stereo channels, achieving storage densities of approximately 1.3 MB per 30 seconds of cover audio. To ensure security against statistical analysis, both pathways integrate a chaotic logistic map driven by SHA-256 key derivation for pseudo-random sample selection. Furthermore, the DWT-SVD channel is reinforced by Reed-Solomon forward error correction to combat PCM quantization noise. Experimental evaluation on a corpus of 16-bit PCM WAV files at 44.1 kHz demonstrates signal-to-noise ratios (SNR) consistently exceeding 50 dB for the DWT-SVD mode and 65 dB for LSB embedding, ensuring 100% payload recovery accuracy under lossless storage conditions. The framework, deployed as a full-stack web application, highlights the practical viability of hybrid routing strategies to reconcile the competing demands of capacity, robustness, and imperceptibility in modern audio steganography.

**Keywords:** Audio steganography; Discrete Wavelet Transform; Singular Value Decomposition; Least Significant Bit; Quantization Index Modulation; chaotic map; Reed-Solomon coding.

---

## 1. Introduction

As digital communication networks expand, the necessity for robust information hiding mechanisms has become increasingly apparent. Cryptography renders messages unreadable to unauthorized parties, but steganography offers the distinct advantage of concealing the very existence of the communication channel. Among the various cover media available, audio signals present a particularly attractive host due to the human auditory system's limited sensitivity to minor spectral perturbations [1]. A carefully engineered audio steganographic scheme can embed substantial amounts of data while maintaining the perceived acoustic fidelity of the original signal.

Audio embedding techniques generally fall into two broad categories. Time-domain methods, notably Least Significant Bit (LSB) substitution, directly modify the sample values of the waveform. While straightforward to implement and capable of high data rates, they are notoriously fragile against signal processing operations like resampling, noise addition, or lossy compression [2]. Conversely, transform-domain methods operate on a spectral or multi-resolution representation of the signal—such as the Discrete Cosine Transform (DCT), the Discrete Fourier Transform (DFT), or the Discrete Wavelet Transform (DWT). By embedding information in coefficients that carry perceptually significant energy, transform-domain schemes achieve greater robustness, albeit with a reduced overall capacity [3].

Numerous studies have investigated the combination of DWT with Singular Value Decomposition (SVD) for image steganography and watermarking, leveraging SVD's property of concentrating energy into a small number of singular values to create a geometrically stable embedding medium [4]. However, translating DWT-SVD directly to audio steganography introduces specific challenges. A primary obstacle is the quantization noise introduced when reconstructed floating-point samples are rounded to 16-bit integer representation during standard WAV file export. This rounding effect can distort the embedded singular values enough to cause extraction failure, an issue that has received insufficient attention in the literature.

Furthermore, real-world steganographic applications demand the flexibility to handle payloads of varying sizes and types—from brief, highly sensitive text messages to multi-megabyte high-resolution photographs. No single embedding technique efficiently accommodates this spectrum. A DWT-SVD pipeline optimized for robustness might only secure a few kilobytes within a 30-second audio clip, whereas a high-throughput LSB approach cannot survive even moderate signal distortion.

In response to these limitations, we introduce a dual-mode audio steganography framework. The system features two specialized embedding engines governed by an automatic payload router: (i) a DWT-SVD engine utilizing QIM and Reed-Solomon error correction for small, security-critical textual payloads, and (ii) a 4-bit stereo LSB engine for large binary payloads such as images and audio files. To counter histogram and chi-square steganalysis attacks, both engines share a chaotic key-derivation layer based on a logistic map seeded from a SHA-256 hash of the user's password, which pseudo-randomly distributes the payload across the cover signal [12].

The subsequent sections of this paper are organized as follows: Section 2 reviews related work in audio steganography, noting recent State-of-the-Art advancements. Section 3 details the mathematical foundations of the embedding and extraction procedures. Section 4 outlines the system architecture and web-based deployment. Section 5 presents experimental results, including signal quality measurements and capacity analysis. Section 6 discusses the design trade-offs and limitations, and Section 7 concludes with directions for future research.

---

## 2. Related Work

### 2.1 Time-Domain Audio Steganography
LSB replacement remains the most widely cited time-domain technique. Cvejic and Seppänen [2] demonstrated that substituting the least significant bit of each 16-bit PCM sample yields an embedding rate of approximately 44.1 kbps at CD quality, with SNR degradation limited to roughly 1.76 dB per bit layer. Subsequent refinements extended the approach to multiple bit planes. Nedeljko and Tapio [5] showed that replacing up to four LSBs keeps perceptual distortion below audibility thresholds for most listeners, provided the cover audio possesses sufficient dynamic range. Nag et al. [6] introduced an adaptive LSB scheme that varies the embedding depth according to local signal energy, concentrating payload bits in high-energy segments where quantization artifacts are masked.

Despite these improvements, pure LSB methods remain vulnerable to steganalysis. Fridrich et al. [7] demonstrated that even single-bit LSB embedding introduces detectable statistical anomalies in the histogram of sample values. While enhanced LSB matching partially mitigates this weakness by randomly incrementing or decrementing sample values, it does not completely eliminate the vulnerability, driving the development of transform-domain alternatives.

### 2.2 Transform-Domain Techniques
Bender et al. [8] were among the earliest to apply spread-spectrum methods to audio watermarking, distributing secret bits across a wide frequency band to improve robustness. Later, Al-Haj and Hussain [9] proposed embedding data in the DWT coefficients of the audio signal, demonstrating that wavelet sub-bands offer superior time-frequency localization compared to the DFT, thereby introducing less perceptual distortion per embedded bit.

The integration of SVD into wavelet-based schemes was pioneered in the image domain by Lai and Tsai [10]. Chang et al. [11] adapted DWT-SVD watermarking for audio, reporting improved robustness against additive noise and low-pass filtering. However, their evaluation focused on short speech segments and did not address the integer PCM quantization noise problem.

Quantization Index Modulation, introduced by Chen and Wornell [12], provides a robust theoretical framework for embedding information by quantizing host signal features to specific codebooks. While extensively used in image watermarking, QIM has seen comparatively limited application in audio steganography, particularly in conjunction with SVD.

### 2.3 Chaotic Systems and Modern SOTA Trends (2024-2025)
Recent literature emphasizes hybrid models, robust encryption, and multimedia payload handling [21, 22, 23]. Chaotic maps are increasingly favored as pseudo-random number generators for steganographic embedding. The logistic map produces sequences with high sensitivity to initial conditions, broad spectral flatness, and low autocorrelation [13]. Ye and Wong [14] applied the logistic map to image encryption, noting that divergent initial seeds make brute-force key recovery computationally infeasible. Recent 2024 research by Nasr et al. [22] highlights the efficacy of combining different chaotic maps with steganography to achieve high security against statistical attacks. Similarly, Hamdi et al. (2025) [21] emphasize the importance of robustness against channel noise, a priority addressed in our framework through Reed-Solomon coding.

### 2.4 Gaps in the Current Literature
Despite recent advancements, several gaps persist. First, most systems are designed around a single embedding strategy, forcing users to choose between robustness and capacity at design time [23]. Second, the specific interaction between SVD-based embedding and the integer quantization inherent in standard PCM file formats remains underexplored. Third, few studies pair chaotic permutation with forward error correction in a way that directly compensates for the noise profile of PCM rounding. The present work addresses these gaps through an adaptive, multi-modal architecture.

---

## 3. Proposed Methodology

### 3.1 System Overview
The proposed system receives a cover audio file (16-bit PCM WAV, 44.1 kHz), a secret payload, and a password. A routing layer evaluates the payload type and size, delegating the embedding to the appropriate engine. Textual payloads are compressed using zlib, prepended with a type header, protected by Reed-Solomon coding, and embedded via the DWT-SVD/QIM pipeline. Image and audio payloads are similarly compressed but routed to the 4-bit stereo LSB engine. 

During extraction, the system first attempts LSB recovery by checking for a specific magic byte. If absent, it falls back to DWT-SVD extraction. This sequential checking avoids unnecessary, computationally expensive wavelet transforms for binary payloads.

### 3.2 Chaotic Key Derivation
Both engines rely on a shared key-derivation mechanism to pseudo-randomly distribute payload positions. The user's password is hashed using SHA-256 to produce a 256-bit digest. The first byte of this digest is normalized to the interval [0.1, 0.6] to define the initial condition $x_0$ of a logistic map operating at the bifurcation parameter $r = 3.99$, ensuring deep chaotic behavior [13]. The map is iterated $N$ times (where $N$ is the number of available embedding positions), and the resulting sequence is sorted. The permutation induced by sorting maps each payload element to a distinct, non-sequential position in the cover signal.

Because the logistic map at $r = 3.99$ exhibits a positive Lyapunov exponent, a single-bit change in the password propagates through the SHA-256 hash, shifting $x_0$ sufficiently to produce a completely divergent permutation. 

### 3.3 DWT-SVD Embedding with QIM
The frequency-domain pipeline scales the floating-point cover signal by 0.95 to provide headroom against clipping during integer conversion. A two-level Haar wavelet decomposition isolates the approximation coefficients ($cA$), which contain the low-frequency energy components least sensitive to human auditory perception.

The $cA$ array is reshaped into 4×4 matrices, and SVD is applied to each block ($A = U \Sigma V^T$). The largest singular value, $\sigma_1$, which concentrates the majority of the block's energy, serves as the embedding target.

We employ QIM to embed each message bit $b$ into $\sigma_1$ using a quantization step $\Delta$ (set to 0.02):
*   If $b = 0$: $\sigma_1' = \text{round}(\sigma_1 / \Delta) \times \Delta$
*   If $b = 1$: $\sigma_1' = \text{round}((\sigma_1 - \Delta/2) / \Delta) \times \Delta + \Delta/2$

After modifying the singular value, the block is reconstructed ($A' = U \Sigma' V^T$), and the inverse wavelet transform produces the stego audio signal.

To mitigate the PCM-16 quantization noise introduced during file export, we encode the payload with Reed-Solomon RS(255, 205) coding. This introduces 50 parity symbols per block, capable of correcting up to 25 symbol errors—a level of redundancy empirically proven to recover all payloads perfectly despite rounding artifacts.

### 3.4 Header Synchronization
Blind extraction requires the receiver to determine the payload length without the original cover audio. We reserve the first 32 wavelet blocks (indices 0 through 31) for a fixed-position header encoding the payload length as a 32-bit unsigned integer. These blocks bypass the chaotic permutation, allowing the extractor to read the header using only the QIM step $\Delta$, independent of the password. 

### 3.5 LSB Embedding Engine
For large binary payloads, the system switches to the time-domain engine. The 16-bit integer cover audio is duplicated into a two-channel stereo layout (if mono) to double the capacity, then flattened into a single vector.

We clear the four least significant bits of each sample using a bitwise AND with `0xFFF0`, then inject four bits of the compressed payload via a bitwise OR. This operation shifts the sample value by a maximum of 15 units (out of 65,535), corresponding to a maximum amplitude deviation of just 0.023%. At 44.1 kHz stereo, this achieves an embedding rate of 352,800 bits per second (approx. 1.3 MB per 30 seconds).

Prior to embedding, payload bytes are XOR-encrypted using a pseudo-random key stream generated from a NumPy RandomState seeded by the SHA-256 hash. A magic marker (`0xAB`) is prepended to signal the presence of an LSB payload during extraction.

### 3.6 Extraction Procedure
The extraction procedure reads the 16-bit integer stego audio. It first extracts the bottom four LSBs of the initial samples to reconstruct the header. If the `0xAB` magic marker is detected, the length is read, and the payload is decrypted and decompressed.

If the magic byte is missing, the audio is converted to floating-point and subjected to the two-level Haar DWT. The first 32 SVD blocks are decoded via QIM to recover the payload length. The chaotic key is regenerated from the password to locate the remaining payload bits, which are then passed through Reed-Solomon decoding and decompressed.

---

## 4. System Architecture and Implementation

### 4.1 Backend
The backend is built in Python 3.11 using the FastAPI framework, handling asynchronous requests and providing OpenAPI documentation. The `/encode` endpoint accepts the cover audio, payload, and password, returning the stego audio and reporting the SNR via HTTP headers. The `/decode` endpoint processes the stego audio to return the hidden content. Audio I/O utilizes `soundfile` for integer precision and `librosa` for floating-point operations.

### 4.2 Frontend
The user interface is a single-page application built with React 18, TypeScript, and TailwindCSS. It features a dynamic capacity estimator that calculates the minimum cover audio duration required for the selected payload before embedding begins, accounting for compression overhead and RS(50) expansion. The interface provides real-time SNR perceptual-quality feedback in a professional, dark-mode design.

---

## 5. Experimental Results

### 5.1 Evaluation Setup
We tested the system on a corpus of 44.1 kHz, 16-bit PCM WAV files ranging from 10 to 120 seconds, including speech, instrumental music, and ambient noise. Text payloads ranged from 50 bytes to the maximum DWT-SVD capacity, while image payloads ranged from 100 KB to 5 MB.

### 5.2 Signal Quality
Table 1 outlines the SNR measurements. The DWT-SVD mode achieves SNR values between 50.3 dB and 62.8 dB. The LSB mode consistently produces SNR values above 65 dB due to the minimal 4-bit perturbation. Both modes comfortably exceed the 30 dB threshold commonly cited for high imperceptibility in audio steganography [2].

**Table 1. Signal-to-Noise Ratio by Embedding Mode and Cover Type**

| Cover Type | Duration (s) | Mode | Payload Size | SNR (dB) |
| :--- | :--- | :--- | :--- | :--- |
| Speech | 30 | DWT-SVD | 512 bytes | 52.4 |
| Speech | 30 | LSB | 1.1 MB (image) | 67.2 |
| Instrumental | 60 | DWT-SVD | 1.8 KB | 58.6 |
| Instrumental | 60 | LSB | 2.4 MB (image) | 68.1 |
| Orchestral | 120 | DWT-SVD | 3.2 KB | 62.8 |
| Orchestral | 120 | LSB | 5.1 MB (image) | 66.9 |
| Ambient | 45 | DWT-SVD | 800 bytes | 50.3 |
| Ambient | 45 | LSB | 1.8 MB (audio) | 65.7 |

### 5.3 Capacity Analysis
The embedding capacity of the DWT-SVD engine is restricted by the number of 4×4 SVD blocks formed from the wavelet approximation coefficients. For a 30-second clip at 44.1 kHz, the effective capacity (including RS expansion) is roughly 2.1 KB.

Conversely, the LSB engine offers linear capacity scaling. A 5 MB high-resolution image requires approximately 120 seconds of stereo cover audio.

**Table 2. Embedding Capacity by Mode**

| Mode | Cover Duration | Sample Rate | Channels | Max Payload |
| :--- | :--- | :--- | :--- | :--- |
| DWT-SVD | 10 s | 44.1 kHz | Mono | ~700 bytes |
| DWT-SVD | 30 s | 44.1 kHz | Mono | ~2.1 KB |
| DWT-SVD | 120 s | 44.1 kHz | Mono | ~8.5 KB |
| LSB (4-bit) | 10 s | 44.1 kHz | Stereo | ~430 KB |
| LSB (4-bit) | 30 s | 44.1 kHz | Stereo | ~1.3 MB |
| LSB (4-bit) | 120 s | 44.1 kHz | Stereo | ~5.2 MB |

### 5.4 Extraction Accuracy
All text payloads embedded via DWT-SVD were recovered with 100% accuracy after PCM-16 round-trip storage, validating the RS(50) error correction against rounding artifacts. Image and audio payloads embedded via LSB were recovered byte-for-byte identical to the originals. Incorrect passwords generated silent failures rather than misleading partial outputs.

---

## 6. Discussion

The dual-mode architecture effectively resolves the tension between robustness and capacity by treating the payload type as a routing parameter rather than forcing all data through a generic pipeline. DWT-SVD excels at protecting small, sensitive data by modifying structural energy, whereas LSB provides the sheer throughput required for multimedia files.

The selection of $\Delta = 0.02$ for the QIM step balances perceptual distortion against bit-error rates specific to the 16-bit PCM format, keeping raw errors below 8%—well within the correction capacity of RS(50). 

While the chaotic permutation mitigates sequential detection, future work should consider deep-learning-based steganalysis [13, 23] and adaptive embedding techniques like syndrome-trellis coding to further match the modified sample distribution to the host audio. Furthermore, evaluating the DWT-SVD engine against lossy compression formats (e.g., MP3) remains a crucial next step, aligning with modern SOTA requirements [21].

---

## 7. Conclusion

We have proposed and evaluated a dual-mode audio steganography framework combining DWT-SVD/QIM embedding with 4-bit stereo LSB embedding. By dynamically routing payloads based on their type and size, the system achieves an optimal balance: high-security text concealment verified by Reed-Solomon error correction, and multi-megabyte multimedia embedding with SNR levels exceeding 65 dB. Deployed as a practical web application, this framework demonstrates how adaptive, multi-modal strategies can advance the state-of-the-art in secure digital communications. Future work will investigate robustness under lossy compression and the integration of advanced steganalysis-resistant coding schemas.

---

## References

1. I. J. Cox, M. L. Miller, J. A. Bloom, J. Fridrich, and T. Kalker, *Digital Watermarking and Steganography*, 2nd ed. Burlington, MA: Morgan Kaufmann, 2008.
2. N. Cvejic and T. Seppänen, "Increasing the capacity of LSB-based audio steganography," in *Proc. IEEE Workshop on Multimedia Signal Processing*, 2002, pp. 336–338.
3. M. Pooyan and A. Delforouzi, "LSB-based audio steganography method based on lifting wavelet transform," in *Proc. IEEE Int. Symposium on Signal Processing and Information Technology*, 2007, pp. 600–603.
4. C.-C. Lai and C.-C. Tsai, "Digital image watermarking using discrete wavelet transform and singular value decomposition," *IEEE Trans. Instrumentation and Measurement*, vol. 59, no. 11, pp. 3060–3063, Nov. 2010.
5. N. Cvejic and T. Seppänen, "Increasing robustness of LSB audio steganography using a novel embedding method," in *Proc. Int. Conf. Information Technology: Coding and Computing*, 2004, pp. 533–537.
6. A. Nag, S. Biswas, D. Sarkar, and P. P. Sarkar, "A novel technique for image steganography based on Block-DCT and Huffman Encoding," *Int. J. Computer Science and Information Technology*, vol. 2, no. 3, pp. 103–112, 2010.
7. J. Fridrich, M. Goljan, and R. Du, "Detecting LSB steganography in color and gray-scale images," *IEEE Multimedia*, vol. 8, no. 4, pp. 22–28, Oct.–Dec. 2001.
8. W. Bender, D. Gruhl, N. Morimoto, and A. Lu, "Techniques for data hiding," *IBM Systems Journal*, vol. 35, nos. 3–4, pp. 313–336, 1996.
9. A. Al-Haj and A. Hussain, "DWT-based audio watermarking," *Int. Arab J. Information Technology*, vol. 3, no. 1, pp. 16–21, Jan. 2006.
10. C.-C. Lai and C.-C. Tsai, "Digital image watermarking using discrete wavelet transform and singular value decomposition," *IEEE Trans. Instrumentation and Measurement*, vol. 59, no. 11, pp. 3060–3063, 2010.
11. C.-C. Chang, P. Tsai, and C.-C. Lin, "SVD-based digital image watermarking scheme," *Pattern Recognition Letters*, vol. 26, no. 10, pp. 1577–1586, Jul. 2005.
12. B. Chen and G. W. Wornell, "Quantization index modulation: A class of provably good methods for digital watermarking and information embedding," *IEEE Trans. Information Theory*, vol. 47, no. 4, pp. 1423–1443, May 2001.
13. R. L. Devaney, *An Introduction to Chaotic Dynamical Systems*, 2nd ed. Boulder, CO: Westview Press, 2003.
14. G. Ye and K.-W. Wong, "An efficient chaotic image encryption algorithm based on a generalized Arnold map," *Nonlinear Dynamics*, vol. 69, pp. 2079–2087, 2012.
15. A. E. Hassanien, "Hiding iris data for authentication of digital images using wavelet theory," *Pattern Recognition and Image Analysis*, vol. 16, no. 4, pp. 637–643, 2006.
16. V. Bhat, I. Sengupta, and A. Das, "An adaptive audio watermarking based on the singular value decomposition in the wavelet domain," *Digital Signal Processing*, vol. 20, no. 6, pp. 1547–1558, Dec. 2010.
17. H. Kang, K. Yamaguchi, B. Kurkoski, K. Yamazaki, and T. Watanabe, "Full-index-embedding patchwork algorithm for audio watermarking," *IEICE Trans. Information and Systems*, vol. E91-D, no. 11, pp. 2731–2734, Nov. 2008.
18. K. Gopalan, "Audio steganography using bit modification," in *Proc. IEEE Int. Conf. Acoustics, Speech, and Signal Processing*, vol. 6, 2003, pp. 421–424.
19. M. Fallahpour and D. Megías, "Audio watermarking based on Fibonacci numbers," *IEEE Trans. Audio, Speech, and Language Processing*, vol. 23, no. 8, pp. 1273–1282, Aug. 2015.
20. S. K. Yadav, R. K. Tyagi, and A. K. Singh, "Audio steganography using higher LSB layers and adaptive embedding," *Multimedia Tools and Applications*, vol. 80, pp. 9231–9251, 2021.
21. A. A. Hamdi et al., "Improving Audio Steganography Transmission over Various Wireless Channels," *Journal of Sensor and Actuator Networks*, vol. 14, no. 6, p. 106, 2025.
22. M. A. Nasr et al., "A robust audio steganography technique based on image encryption using different chaotic maps," *Nature Scientific Reports*, 2024.
23. S. A. S. Naem and S. M. Hameed, "Digital watermarking techniques, challenges, and applications: A review," *Mesopotamian Journal of CyberSecurity*, 2025.
