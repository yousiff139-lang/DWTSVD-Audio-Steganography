import os
"""
Verification test: Confirm the SNR fix works correctly.
Tests encode→PCM_16→decode roundtrip with multiple audio types.
"""
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

import numpy as np
import librosa
import soundfile as sf
import io
import stego_core
import zlib

print("=" * 70)
print("VERIFICATION: SNR Fix for DWT-SVD Embedding")
print("=" * 70)

# Test payload
payload_text = "Hello World! This is a secret message for testing SNR quality."
compressed = zlib.compress(payload_text.encode('utf-8'))
type_bytes = b'text'
full_payload = bytes([len(type_bytes)]) + type_bytes + compressed
print(f"Payload: {len(full_payload)} bytes")
print()

# Multiple test audio signals
test_audios = {}

# 1. Librosa example (trumpet - realistic audio)
audio_path = librosa.ex('trumpet')
y, sr = librosa.load(audio_path, sr=44100)
y = np.tile(y, int(np.ceil((44100*30) / len(y))))[:44100*30]
test_audios["Trumpet (normal)"] = y

# 2. Quiet sinusoidal (simulates quiet voice)
t = np.linspace(0, 30, 44100*30)
y_quiet = 0.15 * np.sin(2 * np.pi * 200 * t) + 0.05 * np.sin(2 * np.pi * 400 * t)
test_audios["Quiet sine (voice-like)"] = y_quiet.astype(np.float64)

# 3. Very quiet audio (worst case)
y_very_quiet = 0.05 * np.sin(2 * np.pi * 300 * t)
test_audios["Very quiet sine"] = y_very_quiet.astype(np.float64)

# 4. Random noise (stress test)
y_noise = np.random.uniform(-0.5, 0.5, 44100 * 30).astype(np.float64)
test_audios["Random noise"] = y_noise

# 5. Mixed (voice-like dynamics: loud + quiet sections)
y_mixed = np.concatenate([
    0.8 * np.sin(2 * np.pi * 200 * np.linspace(0, 5, 44100*5)),     # loud
    0.02 * np.sin(2 * np.pi * 300 * np.linspace(0, 5, 44100*5)),    # very quiet
    0.5 * np.sin(2 * np.pi * 250 * np.linspace(0, 5, 44100*5)),     # medium
    0.03 * np.random.randn(44100*5),                                  # noise floor
    0.6 * np.sin(2 * np.pi * 400 * np.linspace(0, 5, 44100*5)),     # loud
    0.01 * np.sin(2 * np.pi * 200 * np.linspace(0, 5, 44100*5)),    # whisper
])
test_audios["Mixed dynamics"] = y_mixed.astype(np.float64)

all_passed = True
for name, audio in test_audios.items():
    print(f"--- {name} ---")
    try:
        # Embed (no headroom scaling, using new defaults)
        stego, snr = stego_core.embed_data(audio.copy(), full_payload, key="test123")
        
        # PCM_16 roundtrip
        buf = io.BytesIO()
        sf.write(buf, stego, 44100, format='WAV', subtype='PCM_16')
        buf.seek(0)
        stego_read, _ = sf.read(buf)
        
        # Extract
        try:
            extracted = stego_core.extract_data(stego_read, key="test123")
            # Parse extracted payload
            type_len = extracted[0]
            ptype = extracted[1:1+type_len].decode('utf-8')
            actual_payload = extracted[1+type_len:]
            decoded_text = zlib.decompress(actual_payload).decode('utf-8')
            match = decoded_text == payload_text
            extract_status = f"OK (match={match})"
            if not match:
                extract_status = f"MISMATCH! Got: {decoded_text[:50]}"
                all_passed = False
        except Exception as e:
            extract_status = f"FAIL: {e}"
            all_passed = False
        
        snr_ok = snr >= 30.0
        if not snr_ok:
            all_passed = False
        
        status = "PASS" if (snr_ok and "OK" in extract_status) else "FAIL"
        print(f"  SNR: {snr:.2f} dB {'(>= 30 dB)' if snr_ok else '(< 30 dB FAIL!)'}")
        print(f"  Extract: {extract_status}")
        print(f"  Result: {status}")
        print()
        
    except Exception as e:
        print(f"  ERROR: {e}")
        all_passed = False
        print()

print("=" * 70)
if all_passed:
    print("ALL TESTS PASSED - SNR >= 30 dB and extraction OK for all audio types")
else:
    print("SOME TESTS FAILED - see details above")
print("=" * 70)
