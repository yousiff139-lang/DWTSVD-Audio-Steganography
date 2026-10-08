import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'Source_Code')))
import numpy as np
import stego_core
import soundfile as sf
import io

def test_peak(headroom):
    # Audio with peak exactly at 1.0
    y = np.random.uniform(-1.0, 1.0, 100080).astype(np.float32)
    y = y / np.max(np.abs(y)) 
    
    # Apply headroom
    y = y * headroom
    
    payload_bytes = b'hello world, this is a secret!'
    stego, snr = stego_core.embed_data(y, payload_bytes)
    
    buf = io.BytesIO()
    sf.write(buf, stego, 44100, format='WAV', subtype='PCM_16')
    buf.seek(0)
    
    audio_read, _ = sf.read(buf, dtype='float32')
    try:
        ext = stego_core.extract_data(audio_read)
        if ext == payload_bytes:
            print(f"Headroom {headroom}: PASS")
        else:
            print(f"Headroom {headroom}: FAIL (Corrupted extracted bytes)")
    except Exception as e:
        print(f"Headroom {headroom}: FAILED with", type(e), e)

for h in [1.0, 0.98, 0.95, 0.90, 0.85]:
    test_peak(h)
