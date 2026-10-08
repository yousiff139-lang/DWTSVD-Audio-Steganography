import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'Source_Code')))
import numpy as np
import stego_core
import soundfile as sf
import io

# Exact capacity 6255 means 210000 samples
y = np.random.uniform(-0.8, 0.8, 210000).astype(np.float32)
payload_bytes = b'test payload for 9314 error check' * 5 

stego, snr = stego_core.embed_data(y, payload_bytes)
print("Stego generated. SNR:", snr)

buf = io.BytesIO()
sf.write(buf, stego, 44100, format='WAV', subtype='PCM_16')
buf.seek(0)
audio_float, sr = sf.read(buf, dtype='float32')

print("Extracting...")
try:
    ext = stego_core.extract_data(audio_float)
    print("Match:", ext == payload_bytes)
except Exception as e:
    import traceback
    traceback.print_exc()
