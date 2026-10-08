import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))
from stego_core import lsb_embed, lsb_extract
import soundfile as sf
import io
import numpy as np

# dummy payload: [type_len=4][text][payload=helloworld] (total 15 bytes)
payload = bytes([4]) + b"text" + b"helloworld12345"

# Create a dummy stereo 16-bit audio
cover_left = np.random.randint(-30000, 30000, 44100, dtype=np.int16)
cover_right = np.random.randint(-30000, 30000, 44100, dtype=np.int16)
cover = np.column_stack((cover_left, cover_right))

stego, snr = lsb_embed(cover, payload, key="supersecret")

# Verify that the left channel is absolutely untouched (read-only derivation anchor)
if np.array_equal(stego[:, 0], cover[:, 0]):
    print("Stereo Asymmetry VERIFIED: Left channel is pristine.")
else:
    print("ERROR: Left channel was modified!")

out_buffer = io.BytesIO()
sf.write(out_buffer, stego, 44100, format='WAV', subtype='PCM_16')
out_buffer.seek(0)
stego_read, _ = sf.read(out_buffer, dtype='int16')

extracted = lsb_extract(stego_read, key="supersecret")

print("Original payload:", payload)
print("Extracted payload:", extracted)
if extracted == payload:
    print("MATCH!")
else:
    print("FAILED extraction")
