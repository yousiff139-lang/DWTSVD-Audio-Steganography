import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))
import numpy as np
import stego_core
import soundfile as sf
import librosa
import io

# Simulate 9 seconds of audio
audio_length = 400320 
y = np.random.uniform(-0.5, 0.5, audio_length).astype(np.float32)

payload_bytes = b'this is a secret test string!' * 2

stego, snr = stego_core.embed_data(y.copy(), payload_bytes, key="secret")
print("Stego generated. SNR:", snr)

buf = io.BytesIO()
sf.write(buf, stego, 44100, format='WAV', subtype='PCM_16')

# 1. Read back with librosa
buf.seek(0)
y_librosa, _ = librosa.load(buf, sr=None)
print("Librosa extraction match:", stego_core.extract_data(y_librosa, key="secret") == payload_bytes)

# 2. Read back with soundfile float32
buf.seek(0)
y_sf, _ = sf.read(buf, dtype='float32')
if y_sf.ndim > 1:
    y_sf = y_sf[:, 0]
print("Soundfile extraction match:", stego_core.extract_data(y_sf, key="secret") == payload_bytes)

# Print any differences in reading
diff = np.max(np.abs(y_librosa - y_sf))
print(f"Max diff between librosa and soundfile: {diff:.10f}")
