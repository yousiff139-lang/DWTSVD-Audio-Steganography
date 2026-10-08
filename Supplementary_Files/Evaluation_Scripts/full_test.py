import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'Source_Code')))
from stego_core import embed_data, extract_data
import soundfile as sf
import io
import numpy as np

# dummy payload: [type_len=4][text][payload=helloworld] (total 15 bytes)
payload = bytes([4]) + b"text" + b"helloworld"

cover = np.random.uniform(-1, 1, 88200).astype(np.float64)

stego, snr = embed_data(cover, payload, key="secret")

out_buffer = io.BytesIO()
sf.write(out_buffer, stego, 44100, format='WAV', subtype='PCM_16')
out_buffer.seek(0)
stego_read, _ = sf.read(out_buffer)

extracted = extract_data(stego_read, key="secret")

print("Original payload:", payload)
print("Extracted payload:", extracted)
if extracted == payload:
    print("MATCH!")
else:
    print("FAILED extraction")
