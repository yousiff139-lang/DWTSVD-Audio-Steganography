import librosa
import numpy as np
import soundfile as sf
import io
import requests

print("Loading organic audio...")
# load real sound
audio_path = librosa.ex('trumpet')
y, sr = librosa.load(audio_path, sr=44100)
# Make it longer (loop it) to hit 30s
y = np.tile(y, int(np.ceil((44100*30) / len(y))))[:44100*30]

print("Saving to WAV...")
out_buffer = io.BytesIO()
sf.write(out_buffer, y, 44100, format='WAV', subtype='PCM_16')
wav_bytes = out_buffer.getvalue()

# Image 
from PIL import Image
pixels = np.random.randint(0, 255, (400, 400, 3), dtype=np.uint8)
img = Image.fromarray(pixels)
img_byte_arr = io.BytesIO()
img.save(img_byte_arr, format='JPEG', quality=90)
img_bytes = img_byte_arr.getvalue()

print("Encoding image payload into real audio...")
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

print("Decoding image from stego audio...")
res = requests.post("http://localhost:8000/decode",
    data={"chaos_key": "123"},
    files={"stego_audio": ("stego.wav", stego_audio, "audio/wav")}
)

print("Decode Status:", res.status_code)
if res.status_code != 200:
    print("Decode failed:", res.text)
else:
    print("MATCH! Returned bytes:", len(res.content))
