import requests
import numpy as np
import soundfile as sf
import io
import time

cover = np.random.uniform(-1, 1, 44100 * 30).astype(np.float32)
out_buffer = io.BytesIO()
sf.write(out_buffer, cover, 44100, format='WAV', subtype='PCM_16')
wav_bytes = out_buffer.getvalue()

# Create dummy image
from PIL import Image
pixels = np.random.randint(0, 255, (400, 400, 3), dtype=np.uint8)
img = Image.fromarray(pixels)
img_byte_arr = io.BytesIO()
img.save(img_byte_arr, format='JPEG', quality=90)
img_bytes = img_byte_arr.getvalue()

print("Encoding image...")
res = requests.post("http://localhost:8000/encode",
    data={"payload_type": "image", "chaos_key": "123"},
    files={
        "cover_audio": ("cover.wav", wav_bytes, "audio/wav"),
        "payload_file": ("image.jpg", img_bytes, "image/jpeg")
    }
)

if res.status_code != 200:
    print("Encode failed:", res.text)
    exit(1)

stego_audio = res.content
print("Stego Audio Size:", len(stego_audio))

print("Decoding image...")
res = requests.post("http://localhost:8000/decode",
    data={"chaos_key": "123"},
    files={"stego_audio": ("stego.wav", stego_audio, "audio/wav")}
)

print("Decode Status:", res.status_code)
if res.status_code != 200:
    print("Decode failed:", res.text)
else:
    print("MATCH! Returned bytes:", len(res.content))
