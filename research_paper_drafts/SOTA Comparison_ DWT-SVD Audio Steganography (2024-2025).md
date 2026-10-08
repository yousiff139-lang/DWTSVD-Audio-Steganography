## SOTA Comparison: DWT-SVD Audio Steganography (2024-2025)

**Recent Trends and State-of-the-Art (SOTA):**
*   **Hybrid Models:** Modern research increasingly focuses on hybrid models that combine multiple techniques (e.g., DWT, SVD, LSB, QIM) to balance capacity, robustness, and imperceptibility. The user's "dual-mode" framework aligns perfectly with this trend [11] [12].
*   **Multimedia Payload Concealment:** There's a shift from embedding single types of data (e.g., just text) to multi-modal payloads (text, images, audio). The user's framework addresses this by incorporating both a DWT-SVD engine for text and an LSB engine for large binary files (images/audio) [11].
*   **Robustness against Noise and Attacks:** Recent studies emphasize robustness against wireless channel noise (AWGN, fading) and common signal processing attacks. The user's use of Reed-Solomon coding and chaotic maps directly addresses these concerns, especially the quantization noise issue in PCM-16 files [11] [12].
*   **Security and Encryption:** Integrating encryption (e.g., chaotic maps like Henon, Baker, Arnold) with steganography is a key trend for enhancing security. The user's use of a chaotic logistic map driven by SHA-256 key derivation is a strong, modern approach [12].
*   **Real-time and Web-based Applications:** Deploying steganography systems as full-stack applications with real-time metrics is an emerging practical trend. The user's implementation with FastAPI and React is highly relevant and demonstrates practical utility [12].

**Comparison with User's Paper:**
The user's paper is highly competitive and addresses several key SOTA trends:
1.  **Dual-Mode Strategy:** Directly addresses the robustness-capacity trade-off, which is a significant focus in recent literature [11].
2.  **Quantization Noise Mitigation:** The paper's specific focus on SVD-PCM quantization noise and its mitigation via Reed-Solomon coding is a novel and valuable contribution, as this specific interaction is often overlooked [11].
3.  **Chaotic Key Derivation:** The use of SHA-256 and logistic maps for pseudo-random distribution is robust and aligns with modern security practices [12] [13].
4.  **Multi-Modal Payload:** The ability to handle diverse payload types (text, images, audio) is a significant advantage over many single-mode systems [11].
5.  **Practical Deployment:** The inclusion of a full-stack web application adds a layer of practical validation often missing in purely theoretical papers [12].

**Areas for Potential Strengthening:**
*   **Deep Learning Comparisons:** While the paper focuses on traditional techniques (which are still very relevant and often more efficient), mentioning or comparing with deep learning-based steganography (e.g., GANs) could provide a more comprehensive context [13].
*   **Broader Attack Evaluation:** While signal quality and recovery accuracy are tested, explicitly testing against a wider range of attacks (e.g., MP3 compression, filtering, cropping) would further strengthen the robustness claims.
*   **Comparison with Very Recent 2024-2025 Works:** Citing specific 2024 and 2025 papers (like the MDPI and Nature Scientific Reports papers found) would enhance the paper's "up-to-date" feel for journal reviewers.

**Conclusion on Academic Validity:**
The paper is academically sound, addresses relevant gaps, and aligns with current SOTA trends in audio steganography. It has high potential for publication in a Scopus-indexed journal if refined and "humanized" effectively.

## References
11. [Hamdi, A. A., et al. (2025). *Improving Audio Steganography Transmission over Various Wireless Channels*. Journal of Sensor and Actuator Networks.](https://www.mdpi.com/2224-2708/14/6/106)
12. [Nasr, M. A., et al. (2024). *A robust audio steganography technique based on image encryption using different chaotic maps*. Nature Scientific Reports.](https://www.nature.com/articles/s41598-024-70940-3)
13. [Naem, S. A. S., & Hameed, S. M. (2025). *Digital watermarking techniques, challenges, and applications: A review*. Mesopotamian Journal of CyberSecurity.](https://mesopotamian.press/journals/index.php/CyberSecurity/article/view/815)
