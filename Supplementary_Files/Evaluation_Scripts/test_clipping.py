import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'Source_Code')))
import numpy as np
import stego_core
import soundfile as sf
import io

print('Test: Peak = 1.0 Audio without headroom')
y = np.random.uniform(-1.0, 1.0, 44100*3).astype(np.float32) # full scale
y = y / np.max(np.abs(y)) # ensure exactly 1.0 peak
payload_bytes = b'x' * 100

print(f'Original max: {np.max(np.abs(y)):.4f}')
stego, snr = stego_core.embed_data(y, payload_bytes)
print(f'Stego max before write: {np.max(np.abs(stego)):.4f}')

buf = io.BytesIO()
sf.write(buf, stego, 44100, format='WAV', subtype='PCM_16')
buf.seek(0)
stego_read, sr = sf.read(buf, dtype='float32')

try:
    ext = stego_core.extract_data(stego_read)
    print('Extraction length:', len(ext))
    print('Match:', ext == payload_bytes)
except Exception as e:
    print('EXTRACTION FAILED:', type(e), e)
