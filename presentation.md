# Project Presentation: Multi-Modal Audio Steganography

---

## Slide 1: Project Vision & Origin
### The Goal: Invisible Multi-Modal Steganography

**The "Why":**
Standard steganography often fails when trying to hide large files (like 4K images) or when audio is slightly processed. This project was born from the need for a **Dual-Mode** system that treats different data types with optimized mathematical tools.

**Key Features:**
*   **Multi-Modal**: Supports Text, High-Res Images, and Audio payloads.
*   **Dual-Engine**: Automatically switches between frequency-domain (DWT-SVD) and time-domain (LSB) embedding.
*   **Chaotic Security**: Uses a Logistic Map to scatter data, making it invisible to statistical analysis.

---

## Slide 2: Why Wavelets (DWT) instead of FFT?
### Choosing Structural Robustness over Frequency Shifts

**The Choice:**
While Fast Fourier Transform (FFT) is great for analyzing static frequencies, the **Discrete Wavelet Transform (DWT)** is superior for steganography.

**Technical Reasons:**
1.  **Time-Frequency Localization**: DWT preserves both time and frequency info, meaning we don't "smear" the audio signal.
2.  **Energy Isolation**: DWT allows us to isolate the "Approximation" (cA) coefficients—the deep structural energy of the sound—where data can be hidden more robustly.
3.  **Resistance to Noise**: FFT-based methods are easily destroyed by basic audio filtering; DWT-SVD survives because it modifies the *relationship* between values, not just the values themselves.

---

## Slide 3: Method Selection (SVD vs QIM vs LSB)
### The Right Tool for the Right Payload

**DWT-SVD (For Text/Security)**
*   **Why SVD?** Singular Value Decomposition captures the "matrix energy." By modifying the largest singular value, we change the block's structure, which is incredibly hard to remove without destroying the audio.
*   **Why QIM?** Quantization Index Modulation (QIM) ensures the data extraction is "blind"—you don't need the original audio to get the text back.

**LSB (For Images/Audio)**
*   **Why LSB?** SVD is too "heavy" for 5MB images. We use **4-Bit Stereo LSB** to inject massive data into the noise floor, achieving a 0.02% amplitude shift that is mathematically imperceptible.

---

## Slide 4: Code Activation (DWT-SVD)
### Where the Math comes alive in `stego_core.py`

**The Wavelet Activation:**
*   **Line 81**: `coeffs = pywt.wavedec(cover_audio, wavelet, level=level)`
    *   This decomposes the sound into frequency sub-bands.

**The SVD Activation:**
*   **Line 110**: `u, s, vh = np.linalg.svd(blocks[idx], full_matrices=False)`
    *   This breaks each 4x4 audio block into its singular components.

**The QIM Activation:**
*   **Lines 112-117**: `s[0] = round(s11 / QIM_DELTA) * QIM_DELTA`
    *   This is the exact logic that "quantizes" the energy to hide a `0` or `1`.

---

## Slide 5: Code Activation (LSB & Security)
### Powering the High-Capacity Engine

**The LSB Activation:**
*   **Line 238**: `samples[:num_modified] = (samples[:num_modified] & clear_mask) | lsb_values`
    *   One single vectorized line that wipes the bottom 4 bits and injects the payload bits across the stereo field.

**The Chaotic Map Activation:**
*   **Line 11**: `def logistic_map(length, x0=0.1, r=3.99):`
*   **Line 102**: `shuffle_key = generate_chaotic_key(key, ...)`
    *   This generates the "random" sequence that ensures your data isn't in a straight line, making it look like white noise.

---

## Slide 6: Overcoming the Quantization Crisis
### Robustness via Error Correction

**The Problem:**
Saving the modified DWT-SVD audio to 16-bit PCM format causes minor float rounding errors. This "quantization noise" subtly corrupts our hidden singular values, garbling the extracted text.

**The Fix:**
1. **Refined QIM Step**: We optimized the QIM $\Delta$ levels (dialing from broader steps like `0.05` down to high-fidelity steps like `0.01` or `0.02`) to perfectly balance an SNR > 50dB with noise-floor penetration.
2. **Reed-Solomon $RS(50)$**: We wrapped the payload in a heavy Reed-Solomon error-correction layer. Even if the PCM rounding corrupts multiple symbols per block, the Reed-Solomon decoder mathematically regenerates the lost text perfectly.

---

## Slide 7: The User Experience
### Premium Design for Complex Engineering

**Project Visuals:**
*   **Vibrant Dark Mode**: Sleek Slate-900 palette with Indigo/Cyan highlights.
*   **Real-time Metrics**: Displays **SNR (Signal-to-Noise Ratio)** in dB, giving users immediate feedback on how "invisible" their file is.
*   **Dynamic UI**: The "Capacity Predictor" calculates exactly how many seconds of audio you need before you even hit upload.

**The Result:** 
A state-of-the-art steganography suite that feels like a professional toolkit rather than a simple script.
