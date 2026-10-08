# Supplementary Materials

This archive contains the supplementary materials for the manuscript:
"A Dual-Mode Audio Steganography Framework Combining DWT-SVD and Adaptive LSB with Cryptographic Permutation"

## Contents:

1. **Source_Code/** 
   Contains the Python implementation of the proposed Dual-Mode Framework.
   - `stego_core.py`: The core algorithmic implementation containing the DWT-SVD and LSB embedding/extraction routines, Psychoacoustic Model (PAM) calculations, and ChaCha20 cryptographic permutation.
   - `main.py`: The API interface showing how the core algorithm is invoked.
   - `requirements.txt`: Python library dependencies required to run the code.

2. **High_Resolution_Figures/**
   Contains high-resolution lossless (PNG) versions of all the figures used in the manuscript, provided for clear zooming and detailed inspection by the reviewers and editors.

## Reproducibility
We provide this source code to guarantee the reproducibility of our reported Signal-to-Noise Ratio (SNR), Objective Difference Grade (ODG), and robustness metrics under MP3/AWGN channel attacks. Reviewers are encouraged to inspect the mathematical formulation within `stego_core.py` which aligns perfectly with the manuscript's descriptions.

3. **Evaluation_Scripts/**
   Contains the scripts used to generate the experimental results and metrics reported in the paper (e.g., SNR, capacity, codec robustness, headroom tests, and QIM deltas).

4. **Sample_Audio/**
   Contains a sample 	est.wav file to allow reviewers to immediately run and test the algorithms without needing to source their own audio files.
