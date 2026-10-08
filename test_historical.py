import sys
import gc
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))
import numpy as np
import stego_core
import io
import soundfile as sf
import librosa

def test_mismatch(audio_path, payload):
    y, sr = librosa.load(audio_path, sr=None)
    stego, _ = stego_core.embed_data(y, payload, QIM_DELTA=0.05)
    
    buf = io.BytesIO()
    sf.write(buf, stego, sr, format='WAV', subtype='PCM_16')
    buf.seek(0)
    
    audio_read, _ = sf.read(buf, dtype='float32')
    if audio_read.ndim > 1:
        audio_read = audio_read[:, 0]
        
    try:
        stego_core.extract_data(audio_read, QIM_DELTA=0.02)
    except Exception as e:
        print(f"File {audio_path}:", type(e), e)

payload = b'test'*10
import os
files = [f for f in os.listdir('.') if f.endswith('.wav')]
for f in files:
    test_mismatch(f, payload)
