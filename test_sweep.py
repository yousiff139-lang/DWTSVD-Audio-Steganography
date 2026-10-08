"""Sweep masking parameters to find optimal configuration."""
import sys, os, numpy as np
sys.path.insert(0, 'backend')
from stego_core import embed_data, extract_data

sr = 44100; duration = 30
t = np.linspace(0, duration, sr * duration, endpoint=False)
signal = (0.3*np.sin(2*np.pi*220*t) + 0.2*np.sin(2*np.pi*440*t) + 
          0.15*np.sin(2*np.pi*880*t) + 0.1*np.sin(2*np.pi*1760*t) +
          0.05*np.sin(2*np.pi*3520*t) + 0.08*np.sin(2*np.pi*330*t) +
          0.04*np.random.randn(len(t)))
envelope = np.ones(len(t))
envelope[sr*10:sr*12] = 0.05
envelope[sr*15:sr*20] = 1.5
signal = signal * envelope
signal = signal / np.max(np.abs(signal)) * 0.9

payload = b'Psychoacoustic masking test!' * 3

# Baseline: fixed delta
stego_f, snr_f = embed_data(signal.copy(), payload, key='test', QIM_DELTA=0.08, use_masking=False)
ext_f = extract_data(stego_f, key='test', QIM_DELTA=0.08)
print(f"Fixed delta=0.08:   SNR={snr_f:.2f} dB  Extract={'PASS' if ext_f == payload else 'FAIL'}")

# Masking with different base deltas
for delta in [0.08, 0.06, 0.04, 0.02, 0.01]:
    try:
        stego_m, snr_m = embed_data(signal.copy(), payload, key='test', QIM_DELTA=delta,
                                     use_masking=True, sample_rate=sr)
        ext_m = extract_data(stego_m, key='test', QIM_DELTA=delta, use_masking=True)
        ok = "PASS" if ext_m == payload else "FAIL"
        improvement = snr_m - snr_f
        print(f"Masking delta={delta:.2f}:  SNR={snr_m:.2f} dB  Extract={ok}  Improvement={improvement:+.2f} dB")
    except Exception as e:
        print(f"Masking delta={delta:.2f}:  ERROR: {e}")

# Also test: fixed delta with smaller value (no masking)
for delta in [0.06, 0.04, 0.02]:
    stego_s, snr_s = embed_data(signal.copy(), payload, key='test', QIM_DELTA=delta, use_masking=False)
    ext_s = extract_data(stego_s, key='test', QIM_DELTA=delta)
    ok = "PASS" if ext_s == payload else "FAIL"
    print(f"Fixed delta={delta:.2f}:    SNR={snr_s:.2f} dB  Extract={ok}")
