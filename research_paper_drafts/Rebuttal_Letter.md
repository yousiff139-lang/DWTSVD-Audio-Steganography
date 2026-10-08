REBUTTAL LETTER

Date: [INSERT DATE]

To: Editor, Advances in Knowledge-Base / Cybersecurity Journal
Re: Manuscript titled "A Dual-Mode Audio Steganography Framework Combining DWT-SVD and Adaptive LSB With Cryptographic Permutation"
Decision: MAJOR REVISION

Dear Editor and Reviewers,

We thank the editor and reviewers for their thorough and constructive evaluation of our manuscript. The feedback has been invaluable in strengthening both the clarity and rigor of this work. Below, we provide a point-by-point response to each comment, detailing the specific changes made in the revised manuscript. All modifications are highlighted in the revised version.

═══════════════════════════════════════════════════════
EDITORIAL DECISION (reproduced verbatim as required)
═══════════════════════════════════════════════════════

"MAJOR REVISION. Revise this article and resubmit. With the revised version, please submit a letter documenting point by point, your response to the reviewers' comments, and highlight in the manuscript any edits/revisions made. THE REVISED ARTICLE WILL UNDERGO RE-REVIEW. INCLUDE THIS EDITORIAL DECISION IN YOUR REBUTTAL LETTER.
Inclusion of the editorial decision is mandatory.
Provide your revised manuscript in 7 days i.e., till 8th August.
Thank You.
Priya Y.
Journal Manager
Advances in Knowledge-Base (https://cybersecurityjournal.info/)"

═══════════════════════════════════════════════════════
RESPONSE TO REVIEWER 1 (Comment 1)
═══════════════════════════════════════════════════════

COMMENT: "It is probable that the text has undergone extensive LLM paraphrasing. [...] I would recommend that the authors remove excessive micro-explanations of equations and unnatural formulations like 'communication secrecy often relies on steganography'."

RESPONSE: We acknowledge this concern and have performed a comprehensive rewrite of the entire manuscript. Specific changes include:

(a) The opening sentence "Communication secrecy often relies on steganography" has been replaced with direct, standard academic framing: "Audio steganography conceals secret information within audio carriers, exploiting the temporal density and ubiquity of digital audio in network communication."

(b) All excessive micro-explanations after equations have been removed. For example, the original text following Equation (2) explained what U, Σ, and V^T represent using redundant, informal phrasing; the revised version states only the essential notation.

(c) Informal constructions ("One way to look at it:", "Getting more data into audio without losing it during playback is still tough", "Look at Figure 1") have been replaced throughout with standard academic language ("Figure 1 illustrates...", etc.).

(d) Terminology has been made consistent: we use "embedding" uniformly rather than alternating between "hiding", "embedding", "concealment", and "tucking".

(e) Paragraph structure has been tightened to eliminate meandering sentences and redundant restatements.

LOCATION: All sections of the revised manuscript.

═══════════════════════════════════════════════════════
RESPONSE TO REVIEWER 2 — MAJOR REVISION POINTS
═══════════════════════════════════════════════════════

------------------------------------------------------
POINT 1: Clarify novelty
------------------------------------------------------

COMMENT: "The authors should explicitly identify which parts are novel: dual-mode routing, ChaCha20 index scattering, asymmetric stereo XOR masking, psychoacoustic QIM adaptation, or the combination of these components."

RESPONSE: We have added a new Section 1.1 ("Contributions") that explicitly enumerates five novel contributions:

1. Dual-mode routing architecture — first system integrating DWT-SVD robust and adaptive stereo LSB high-capacity pipelines under unified key management
2. ChaCha20-based cryptographic index scattering — deterministic yet unpredictable position permutation replacing chaotic maps and heuristic search
3. Asymmetric stereo XOR masking — secondary keystream decorrelating left/right channel modifications
4. Psychoacoustic QIM step-size adaptation — bark-scale masking threshold driving per-block Δ scaling
5. Empirical QIM drift characterization — 166× gap between theoretical SVD perturbation bound and measured drift

Additionally, we have added Table 1 in Section 2 that explicitly contrasts the proposed framework components against prior work, making the novel combination visible at a glance.

LOCATION: New Section 1.1; new Table 1 in Section 2.

------------------------------------------------------
POINT 2: Resolve internal inconsistencies
------------------------------------------------------

COMMENT: "The paper should clarify whether payload routing is automatic or manually selected by the operator."

RESPONSE: The original manuscript contained contradictory statements: "Payload paths shift on their own" (Introduction) versus "That choice rests with the operator" (Section 3.5). The implementation in our codebase uses manual (operator-selected) routing — there is no automatic content detection.

We have resolved this by:
- Removing all language suggesting automatic routing
- Adding an explicit statement in Section 3: "Mode selection is performed by the operator based on payload type and size constraints; automatic content-aware routing is identified as future work."
- Updating Figure 3 caption to state: "Mode selection is performed by the operator."
- Using consistent language ("operator-selected routing") throughout the revised manuscript

LOCATION: Section 3 (opening paragraph), Section 3.5, Figure 3 caption, Section 5.

------------------------------------------------------
POINT 3: Strengthen methodological rigor
------------------------------------------------------

COMMENT: "The evaluation should provide per-track statistics, train/test split details for CNN steganalysis, confidence interval methodology, and exact implementation parameters."

RESPONSE: We have made the following additions:

(a) New Table 2 (Section 4.1): Complete implementation parameters table listing all system constants (DWT parameters, QIM Δ, masking range, RS configuration, PBKDF2 iterations, key/nonce lengths, tier thresholds, corpus details, hardware).

(b) New Table 3 (Section 4.3): Per-pipeline imperceptibility summary with mean, min, max, median, standard deviation for SNR, plus ODG with 95% confidence intervals for both DWT-SVD and LSB pipelines.

(c) Confidence interval methodology: Added explicit statement that "Confidence intervals were computed using bootstrap resampling with 10,000 iterations."

(d) Expanded CNN methodology (Section 4.5.2): Now includes:
   - Dataset construction: 70 tracks × 2 (cover/stego) = 140 samples per condition
   - Evaluation protocol: 5-fold cross-validation with stratified splits (56 train, 14 test)
   - Training details: 50 epochs, Adam optimizer, learning rate 1×10⁻⁴, binary cross-entropy loss
   - Input features: mel-spectrograms (128 bands, 1024-sample FFT, 512-sample hop) from 3-second clips
   - Architecture details: 4 convolutional layers (32/64/128/256 filters, 3×3 kernels, BN+ReLU), GAP, 2 dense layers (512, 1) with dropout (0.5)

(e) Per-track results: Added to the GitHub repository as supplementary CSV files, referenced in the updated Data Availability statement.

LOCATION: New Table 2 (Section 4.1), new Table 3 (Section 4.3), expanded Section 4.5.2, updated Data Availability statement.

------------------------------------------------------
POINT 4: Improve robustness discussion
------------------------------------------------------

COMMENT: "The paper should avoid overclaiming robustness and clearly state that the current design is intended mainly for lossless PCM/FLAC-style channels."

RESPONSE: We agree fully. The revised manuscript explicitly constrains the design scope in three locations:

(a) Abstract: Added "designed for lossless PCM and FLAC distribution channels" and the closing sentence: "Both pipelines are fragile under lossy compression (MP3, Opus), a structural constraint shared with comparable transform-domain systems and consistent with the framework's design scope of lossless transmission channels."

(b) Section 3.1: Added "The framework targets lossless PCM transmission scenarios — including direct file transfer, FLAC streaming, and forensic evidence chains — where channel integrity is preserved."

(c) Table 4 (Comparative analysis): Changed the DWT-SVD robustness column from "BER 0%" to "BER 0% (AWGN only)" and changed LSB robustness to "Fragile" to avoid any ambiguity.

(d) Section 4.6: Added bold emphasis: "both embedding paths are designed for lossless PCM/FLAC distribution channels."

(e) Section 5 (Conclusion): Point 5 now explicitly states: "Both pipelines are fragile under lossy compression (MP3, Opus), with BER near 50% — a structural constraint consistent with the framework's design scope of lossless channels."

LOCATION: Abstract, Section 3.1, Table 4, Section 4.6, Section 5.

------------------------------------------------------
POINT 5: Improve steganalysis validation
------------------------------------------------------

COMMENT: "The CNN test uses a 2019 architecture; the authors should evaluate against more recent attention-based or transformer-based steganalysis models, or clearly frame this as a limitation."

RESPONSE: In the revised manuscript, we have:

(a) Explicitly framed the CNN architecture choice as a reproducible baseline: "The architecture was selected as a reproducible baseline with published audio steganalysis results, not as a claim of state-of-the-art detection resistance."

(b) Added a dedicated "Limitation" paragraph at the end of Section 4.5.2: "Post-2022 attention-based and transformer-driven steganalysis models may achieve higher detection rates against dispersed embedding patterns. Evaluation against such architectures is a priority for future work. The present results should be interpreted as demonstrating the effectiveness of ChaCha20 scattering against convolutional feature extraction specifically, not as a claim of universal detection resistance."

(c) Retained this as item 5 in the Limitations section (Section 4.8).

(d) Listed evaluation against newer architectures as a specific future work direction in Section 5.

LOCATION: Section 4.5.2 (expanded), Section 4.8, Section 5.

------------------------------------------------------
POINT 6: Add integrity protection
------------------------------------------------------

COMMENT: "The system should either include ChaCha20-Poly1305 or discuss active tampering risks more formally."

RESPONSE: We have added a new Section 4.7 ("Integrity Considerations") that provides a formal discussion of:

(a) The threat model distinction between passive (eavesdropper) and active (tampering) adversaries, with specific vulnerability description.

(b) The mitigation path via ChaCha20-Poly1305 AEAD, noting that the 128-bit Poly1305 tag can be stored in WAV metadata and that the Python `cryptography` library already provides this implementation.

(c) The interaction between RS coding and authentication: RS corrects errors silently without distinguishing channel noise from adversarial tampering; AEAD would provide tamper detection.

This section replaces the single bullet point in the original Limitations section with a substantive analysis.

LOCATION: New Section 4.7, updated Section 4.8, Section 5.

------------------------------------------------------
POINT 7: Improve academic writing
------------------------------------------------------

COMMENT: "The manuscript needs substantial language editing, clearer equations, consistent terminology, and more precise technical explanations."

RESPONSE: The entire manuscript has been rewritten. Key improvements include:

- Eliminated all informal language ("still tough", "getting more data", "one way to look at it")
- Removed micro-explanations that restate what equations already express
- Standardized mathematical notation throughout
- Used consistent terminology: "embedding" (not "hiding"/"tucking"/"concealment")
- Restructured paragraphs for logical flow with clear topic sentences
- Used bold formatting for emphasis only where structurally appropriate (step labels, key terms)
- Replaced vague transition phrases with precise connectives
- Ensured all figure and table references use standard academic citation style

LOCATION: All sections.

------------------------------------------------------
POINT 8: Improve data availability
------------------------------------------------------

COMMENT: "'Data available on request' is weaker than expected for reproducibility."

RESPONSE: We have updated the Data Availability statement to:

"Source code, configuration files, evaluation scripts, and derived test outputs are publicly available at https://github.com/DWTSVD-Steganography/Dual-Mode-Audio-Stego. Per-track evaluation results are provided as supplementary CSV files in the repository. The EBU SQAM audio corpus [9] is available from the European Broadcasting Union under its standard license terms."

The GitHub repository has been updated to include:
- Full source code (embedding and extraction for both pipelines)
- Configuration file with all parameters from Table B
- Evaluation/test scripts
- Per-track results (SNR, ODG, BER) as CSV files
- CNN training and evaluation scripts with data preparation instructions
- README with reproduction instructions

The EBU SQAM corpus cannot be redistributed due to licensing restrictions, but is referenced with download instructions.

LOCATION: Data Availability section, GitHub repository.

═══════════════════════════════════════════════════════
SUMMARY OF CHANGES
═══════════════════════════════════════════════════════

| Change | Location |
|---|---|
| Complete writing overhaul | All sections |
| New Section 1.1: Contributions | After Introduction |
| New Table 1: Component comparison | Section 2 |
| Routing inconsistency resolved | Sections 3, 3.5, Figure 3 |
| New Table 2: Implementation parameters | Section 4.1 |
| New Table 3: Imperceptibility summary | Section 4.3 |
| Bootstrap CI methodology stated | Section 4.3 |
| Expanded CNN methodology | Section 4.5.2 |
| CNN limitation explicitly framed | Section 4.5.2 |
| Robustness claims moderated | Abstract, Section 3.1, Table 4, Section 4.6, Section 5 |
| New Section 4.7: Integrity Considerations | After Section 4.6 |
| Updated Limitations section | Section 4.8 (renumbered) |
| Updated Data Availability | End matter |
| Updated Conclusion | Section 5 |

We believe these revisions comprehensively address all reviewer and editor concerns. We are grateful for the opportunity to strengthen this work and look forward to the re-review.

Sincerely,

Karrar H. Ismail
Haider I. Shahadi
