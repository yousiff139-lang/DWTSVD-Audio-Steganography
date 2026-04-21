import requests
import numpy as np
import io
import soundfile as sf

# generate dummy wav
audio_data = np.random.uniform(-1, 1, 44100).astype(np.float32)
buf = io.BytesIO()
sf.write(buf, audio_data, 44100, format='WAV', subtype='PCM_16')
wav_bytes = buf.getvalue()

res = requests.post("http://localhost:8000/encode",
    data={"payload_type": "text", "payload_text": "hello", "chaos_key": "123"},
    files={"cover_audio": ("test.wav", wav_bytes, "audio/wav")}
)

print('status:', res.status_code)
print('content type:', res.headers.get('content-type'))
print('snr:', res.headers.get('X-SNR'))
print('size:', len(res.content))
if isinstance(res.content, bytes) and res.content.startswith(b'{'):
    print(res.content)
