"""Test psychoacoustic masking: compare SNR with and without masking."""
import sys
import os
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))
from stego_core import embed_data, extract_data

# Generate a 30-second realistic test signal (44.1kHz mono)
sr = 44100
duration = 30
t = np.linspace(0, duration, sr * duration, endpoint=False)

# Mix of frequencies simulating real music
signal = (
    0.3 * np.sin(2 * np.pi * 220 * t) +       # Bass A3
    0.2 * np.sin(2 * np.pi * 440 * t) +       # A4
    0.15 * np.sin(2 * np.pi * 880 * t) +      # A5
    0.1 * np.sin(2 * np.pi * 1760 * t) +      # A6
    0.05 * np.sin(2 * np.pi * 3520 * t) +     # A7
    0.08 * np.sin(2 * np.pi * 330 * t) +      # E4
    0.06 * np.sin(2 * np.pi * 660 * t) +      # E5
    0.04 * np.random.randn(len(t))             # Noise floor
)

# Add amplitude envelope (simulate dynamics)
envelope = np.ones(len(t))
# Quiet section from 10-12 seconds
envelope[sr*10:sr*12] = 0.05
# Loud section from 15-20 seconds
envelope[sr*15:sr*20] = 1.5
signal = signal * envelope

# Normalize to [-0.9, 0.9]
signal = signal / np.max(np.abs(signal)) * 0.9

# Test payload
payload = b'Psychoacoustic masking test payload for DWT-SVD steganography!' * 3

print("=" * 70)
print("PSYCHOACOUSTIC MASKING A/B TEST")
print("=" * 70)
print(f"Audio: {duration}s, {sr}Hz, mono")
print(f"Payload: {len(payload)} bytes")
print()

# Test 1: Without masking (original)
print("--- Test 1: Fixed QIM Delta (no masking) ---")
stego_fixed, snr_fixed = embed_data(signal, payload, key="test123", QIM_DELTA=0.08, use_masking=False)
extracted_fixed = extract_data(stego_fixed, key="test123", QIM_DELTA=0.08)
match_fixed = extracted_fixed == payload
print(f"  SNR:        {snr_fixed:.2f} dB")
print(f"  Extraction: {'PASS' if match_fixed else 'FAIL'}")
print()

# Test 2: With masking
print("--- Test 2: Adaptive QIM Delta (psychoacoustic masking) ---")
stego_masked, snr_masked = embed_data(signal, payload, key="test123", QIM_DELTA=0.08, 
                                       use_masking=True, sample_rate=sr)
extracted_masked = extract_data(stego_masked, key="test123", QIM_DELTA=0.08, use_masking=True)
match_masked = extracted_masked == payload
print(f"  SNR:        {snr_masked:.2f} dB")
print(f"  Extraction: {'PASS' if match_masked else 'FAIL'}")
print()

# Test 3: With masking + smaller base delta
print("--- Test 3: Masking + smaller base delta (QIM_DELTA=0.04) ---")
stego_m2, snr_m2 = embed_data(signal, payload, key="test123", QIM_DELTA=0.04, 
                                use_masking=True, sample_rate=sr)
extracted_m2 = extract_data(stego_m2, key="test123", QIM_DELTA=0.04, use_masking=True)
match_m2 = extracted_m2 == payload
print(f"  SNR:        {snr_m2:.2f} dB")
print(f"  Extraction: {'PASS' if match_m2 else 'FAIL'}")
print()

# Summary
print("=" * 70)
print("SUMMARY")
print("=" * 70)
print(f"{'Method':<45} {'SNR (dB)':<12} {'Extract'}")
print("-" * 70)
print(f"{'Fixed delta (QIM_DELTA=0.08)':<45} {snr_fixed:<12.2f} {'PASS' if match_fixed else 'FAIL'}")
print(f"{'Adaptive masking (QIM_DELTA=0.08)':<45} {snr_masked:<12.2f} {'PASS' if match_masked else 'FAIL'}")
print(f"{'Adaptive masking (QIM_DELTA=0.04)':<45} {snr_m2:<12.2f} {'PASS' if match_m2 else 'FAIL'}")
print()
improvement = snr_masked - snr_fixed
print(f"SNR improvement with masking: {improvement:+.2f} dB")
