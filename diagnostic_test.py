import os
"""
Diagnostic test: identify the exact root causes of low SNR in the DWT-SVD embedding.
Tests multiple variables systematically: QIM_DELTA, wavelet, headroom scaling, block size.
"""
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

import numpy as np
import librosa
import soundfile as sf
import pywt
import io
import stego_core

# Load a real voice-like audio (librosa example)
audio_path = librosa.ex('trumpet')
y_raw, sr = librosa.load(audio_path, sr=44100)
# Extend to 30s
y_raw = np.tile(y_raw, int(np.ceil((44100*30) / len(y_raw))))[:44100*30]

# Also test with a quiet voice-like signal (sinusoidal, lower amplitude)
t = np.linspace(0, 30, 44100*30)
y_quiet = 0.15 * np.sin(2 * np.pi * 200 * t) + 0.05 * np.sin(2 * np.pi * 400 * t)  # quiet voice-like
y_quiet = y_quiet.astype(np.float64)

# Payload
payload_text = "Hello World! This is a secret message for testing."
import zlib
compressed = zlib.compress(payload_text.encode('utf-8'))
type_bytes = b'text'
full_payload = bytes([len(type_bytes)]) + type_bytes + compressed

print("="*70)
print("DIAGNOSTIC: Root Cause Analysis for Low SNR")
print("="*70)
print(f"Payload: {len(full_payload)} bytes ({len(full_payload)*8} bits after ECC expansion)")
print()

# ──────────────────────────────────────────────────────────────
# TEST 1: Effect of QIM_DELTA on SNR  
# ──────────────────────────────────────────────────────────────
print("─"*70)
print("TEST 1: Effect of QIM_DELTA on SNR (current wavelet=haar, level=2)")
print("─"*70)
for delta in [0.01, 0.02, 0.05, 0.1, 0.15, 0.2, 0.3]:
    for label, audio in [("Normal", y_raw.copy()), ("Quiet", y_quiet.copy())]:
        try:
            audio_scaled = audio * 0.85  # as main.py does
            stego, snr = stego_core.embed_data(audio_scaled, full_payload, key="test", QIM_DELTA=delta)
            
            # Also check round-trip through PCM_16
            buf = io.BytesIO()
            sf.write(buf, stego, sr, format='WAV', subtype='PCM_16')
            buf.seek(0)
            stego_read, _ = sf.read(buf)
            
            # Try extraction
            try:
                extracted = stego_core.extract_data(stego_read, key="test", QIM_DELTA=delta)
                extract_ok = "OK" if extracted else "EMPTY"
            except Exception as e:
                extract_ok = f"FAIL"
            
            print(f"  delta={delta:.2f} | {label:6s} | SNR={snr:6.2f} dB | Extract={extract_ok}")
        except Exception as e:
            print(f"  delta={delta:.2f} | {label:6s} | ERROR: {e}")

# ──────────────────────────────────────────────────────────────
# TEST 2: Effect of headroom scaling  
# ──────────────────────────────────────────────────────────────
print()
print("─"*70)
print("TEST 2: Effect of headroom scaling (delta=0.2, haar)")
print("─"*70)
for scale in [1.0, 0.95, 0.9, 0.85, 0.8, 0.7]:
    audio = y_raw.copy() * scale
    stego, snr = stego_core.embed_data(audio, full_payload, key="test", QIM_DELTA=0.2)
    print(f"  scale={scale:.2f} | SNR={snr:.2f} dB | max_amplitude={np.max(np.abs(stego)):.4f}")

# ──────────────────────────────────────────────────────────────
# TEST 3: Wavelet comparison  
# ──────────────────────────────────────────────────────────────
print()
print("─"*70)
print("TEST 3: Wavelet comparison (delta=0.05, level=2)")
print("─"*70)

# We need to manually test different wavelets since embed_data hardcodes 'haar'
for wavelet_name in ['haar', 'db2', 'db4', 'db6', 'sym4', 'coif2']:
    for label, audio in [("Normal", y_raw.copy() * 0.85), ("Quiet", y_quiet.copy())]:
        try:
            delta = 0.05
            cover = np.array(audio, dtype=np.float64)
            original = cover.copy()
            
            payload_ecc = stego_core.add_error_correction(full_payload)
            payload_bits = stego_core.bytes_to_bits(payload_ecc)
            from struct import pack
            size_bits = stego_core.bytes_to_bits(pack('>I', len(payload_bits)))
            full_bits = size_bits + payload_bits
            
            coeffs = pywt.wavedec(cover, wavelet_name, level=2)
            approx = coeffs[0]
            
            block_size = 4
            elements_per_block = block_size * block_size
            num_blocks = len(approx) // elements_per_block
            
            if num_blocks < len(full_bits):
                print(f"  {wavelet_name:6s} | {label:6s} | NOT ENOUGH BLOCKS ({num_blocks} < {len(full_bits)})")
                continue
            
            blocks = approx[:num_blocks * elements_per_block].reshape((num_blocks, block_size, block_size))
            
            # Embed (same QIM as stego_core)
            header_indices = list(range(32))
            available = list(range(32, num_blocks))
            shuffle_key = stego_core.generate_chaotic_key("test", len(available))
            data_indices = [available[i] for i in shuffle_key][:len(payload_bits)]
            final_indices = header_indices + data_indices
            
            for i, bit in enumerate(full_bits):
                idx = final_indices[i]
                u, s, vh = np.linalg.svd(blocks[idx], full_matrices=False)
                s11 = s[0]
                if bit == 0:
                    s[0] = round(s11 / delta) * delta
                else:
                    s[0] = round((s11 - delta/2) / delta) * delta + delta/2
                blocks[idx] = np.dot(u, np.dot(np.diag(s), vh))
            
            approx[:num_blocks * elements_per_block] = blocks.flatten()
            coeffs[0] = approx
            stego = pywt.waverec(coeffs, wavelet_name)[:len(cover)]
            
            noise = stego - original
            mse = np.mean(noise**2)
            snr = 10 * np.log10(np.mean(original**2) / (mse + 1e-10))
            
            # Measure max singular value for capacity insight
            svs = [np.linalg.svd(blocks[i], compute_uv=False)[0] for i in range(min(100, num_blocks))]
            avg_sv = np.mean(svs)
            min_sv = np.min(svs)
            
            print(f"  {wavelet_name:6s} | {label:6s} | SNR={snr:6.2f} dB | blocks={num_blocks:5d} | avg_S0={avg_sv:.4f} | min_S0={min_sv:.4f}")
        except Exception as e:
            print(f"  {wavelet_name:6s} | {label:6s} | ERROR: {e}")

# ──────────────────────────────────────────────────────────────
# TEST 4: Analyze per-block noise contribution  
# ──────────────────────────────────────────────────────────────
print()
print("─"*70)
print("TEST 4: Per-block S[0] distribution (haar, normal audio)")
print("─"*70)
audio = y_raw.copy() * 0.85
coeffs = pywt.wavedec(audio, 'haar', level=2)
approx = coeffs[0]
num_blocks = len(approx) // 16
blocks = approx[:num_blocks*16].reshape((num_blocks, 4, 4))
svs = [np.linalg.svd(blocks[i], compute_uv=False)[0] for i in range(num_blocks)]
svs = np.array(svs)
print(f"  S[0] stats: min={svs.min():.4f} | p5={np.percentile(svs,5):.4f} | median={np.median(svs):.4f} | p95={np.percentile(svs,95):.4f} | max={svs.max():.4f}")
print(f"  Blocks where S[0] < QIM_DELTA(0.2): {np.sum(svs < 0.2)} / {len(svs)}")
print(f"  Blocks where S[0] < QIM_DELTA(0.1): {np.sum(svs < 0.1)} / {len(svs)}")
print(f"  Blocks where S[0] < QIM_DELTA(0.05): {np.sum(svs < 0.05)} / {len(svs)}")
print(f"  Ratio delta/S[0] at delta=0.2: min={0.2/svs.max():.2%}, median={0.2/np.median(svs):.2%}, max={0.2/svs.min():.2%}")

print()
print("="*70)
print("DIAGNOSTIC COMPLETE")
print("="*70)
