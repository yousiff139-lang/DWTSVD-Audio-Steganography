import requests
import numpy as np
import soundfile as sf
import io

# ── Create 30s cover audio at 44100 Hz ──
cover = np.random.uniform(-0.5, 0.5, 44100 * 30).astype(np.float32)
buf = io.BytesIO()
sf.write(buf, cover, 44100, format='WAV', subtype='PCM_16')
wav_bytes = buf.getvalue()
print(f"Cover audio: 30s, {len(wav_bytes)} bytes")

# ============================================================
print("\n" + "="*60)
print("TEST 1: TEXT (DWT-SVD)")
print("="*60)
res = requests.post("http://localhost:8000/encode",
    data={"payload_type": "text", "payload_text": "Hello World! Secret message.", "chaos_key": "key1"},
    files={"cover_audio": ("cover.wav", wav_bytes, "audio/wav")}
)
print(f"  Encode: {res.status_code}")
if res.status_code == 200:
    stego = res.content
    res2 = requests.post("http://localhost:8000/decode",
        data={"chaos_key": "key1"},
        files={"stego_audio": ("stego.wav", stego, "audio/wav")}
    )
    print(f"  Decode: {res2.status_code}")
    if res2.status_code == 200:
        print(f"  Content: {res2.json().get('content')}")
    else:
        print(f"  FAILED: {res2.text}")
else:
    print(f"  FAILED: {res.text}")

# ============================================================
print("\n" + "="*60)
print("TEST 2: IMAGE (LSB) - 100KB JPEG")
print("="*60)
from PIL import Image
# Create a 800x600 image (~100KB JPEG)
pixels = np.random.randint(0, 255, (600, 800, 3), dtype=np.uint8)
img = Image.fromarray(pixels)
img_buf = io.BytesIO()
img.save(img_buf, format='JPEG', quality=85)
img_bytes = img_buf.getvalue()
print(f"  Original image: {len(img_bytes)} bytes ({len(img_bytes)/1024:.1f} KB)")

res = requests.post("http://localhost:8000/encode",
    data={"payload_type": "image", "chaos_key": "key2"},
    files={
        "cover_audio": ("cover.wav", wav_bytes, "audio/wav"),
        "payload_file": ("photo.jpg", img_bytes, "image/jpeg")
    }
)
print(f"  Encode: {res.status_code}")
if res.status_code == 200:
    stego = res.content
    print(f"  Stego size: {len(stego)} bytes")
    res2 = requests.post("http://localhost:8000/decode",
        data={"chaos_key": "key2"},
        files={"stego_audio": ("stego.wav", stego, "audio/wav")}
    )
    print(f"  Decode: {res2.status_code}")
    if res2.status_code == 200:
        extracted = res2.content
        print(f"  Extracted: {len(extracted)} bytes")
        print(f"  EXACT MATCH: {extracted == img_bytes}")
    else:
        print(f"  FAILED: {res2.text}")
else:
    print(f"  FAILED: {res.text}")

# ============================================================
print("\n" + "="*60)
print("TEST 3: AUDIO (LSB) - Short WAV")
print("="*60)
secret_audio = np.sin(2 * np.pi * 440 * np.arange(8000) / 8000).astype(np.float32)
secret_buf = io.BytesIO()
sf.write(secret_buf, secret_audio, 8000, format='WAV', subtype='PCM_16')
secret_bytes = secret_buf.getvalue()
print(f"  Secret audio: {len(secret_bytes)} bytes")

res = requests.post("http://localhost:8000/encode",
    data={"payload_type": "audio", "chaos_key": "key3"},
    files={
        "cover_audio": ("cover.wav", wav_bytes, "audio/wav"),
        "payload_file": ("secret.wav", secret_bytes, "audio/wav")
    }
)
print(f"  Encode: {res.status_code}")
if res.status_code == 200:
    stego = res.content
    res2 = requests.post("http://localhost:8000/decode",
        data={"chaos_key": "key3"},
        files={"stego_audio": ("stego.wav", stego, "audio/wav")}
    )
    print(f"  Decode: {res2.status_code}")
    if res2.status_code == 200:
        extracted = res2.content
        print(f"  Extracted: {len(extracted)} bytes")
        print(f"  EXACT MATCH: {extracted == secret_bytes}")
    else:
        print(f"  FAILED: {res2.text}")
else:
    print(f"  FAILED: {res.text}")

print("\n" + "="*60)
print("ALL TESTS COMPLETE")
print("="*60)
