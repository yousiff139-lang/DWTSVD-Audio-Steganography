from fastapi import FastAPI, UploadFile, Form, File, Response, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from stego_core import embed_data, extract_data, lsb_embed, lsb_extract
import uvicorn
import librosa
import soundfile as sf
import numpy as np
import io

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["X-SNR", "X-Payload-Type"]
)

@app.post("/encode")
async def encode(
    cover_audio: UploadFile = File(...),
    payload_type: str = Form(...), # "text", "image", "audio"
    payload_text: str = Form(None),
    payload_file: UploadFile = File(None),
    chaos_key: str = Form("secret")
):
    audio_bytes = await cover_audio.read()
    type_bytes = payload_type.encode('utf-8')

    if payload_type == "text":
        # ── Text: DWT-SVD embedding (small payload, frequency-domain) ──
        import zlib
        y, sr = librosa.load(io.BytesIO(audio_bytes), sr=None)
        
        # Add 5% headroom to prevent DWT overshoot from clipping during PCM_16 write
        y = y * 0.95

        compressed = zlib.compress(payload_text.encode('utf-8'))
        full_payload = bytes([len(type_bytes)]) + type_bytes + compressed

        # Capacity check (DWT-SVD)
        approx_len = len(y) // 4
        num_blocks = approx_len // 16
        avail_bits = max(0, num_blocks - 32)
        avail_raw = avail_bits // 8
        capacity = int(avail_raw * (205 / 255)) - len(type_bytes) - 1
        if len(compressed) > capacity:
            raise HTTPException(
                status_code=400,
                detail=f"Text payload ({len(compressed)} bytes) exceeds DWT-SVD capacity (~{capacity} bytes). Record longer audio."
            )

        try:
            stego_audio, snr = embed_data(y, full_payload, key=chaos_key)
        except ValueError as e:
            raise HTTPException(status_code=400, detail=str(e))

        out_buffer = io.BytesIO()
        sf.write(out_buffer, stego_audio, sr, format='WAV', subtype='PCM_16')
        out_buffer.seek(0)

    elif payload_type in ("image", "audio"):
        # ── Image/Audio: LSB embedding (large payload, lossless) ──
        import zlib
        raw_bytes = await payload_file.read()
        # Compress payload (huge savings for PNGs/BMPs, modest for JPEGs)
        compressed = zlib.compress(raw_bytes, level=9)
        print(f"[LSB] Original: {len(raw_bytes)} -> Compressed: {len(compressed)} ({100*len(compressed)//len(raw_bytes)}%)")
        full_payload = bytes([len(type_bytes)]) + type_bytes + compressed

        # Read audio as int16 (required for lossless LSB)
        audio_int16, sr = sf.read(io.BytesIO(audio_bytes), dtype='int16')
        
        # Force STEREO for 2x capacity: duplicate mono → stereo
        if audio_int16.ndim == 1:
            audio_int16 = np.column_stack([audio_int16, audio_int16])
        
        # Flatten all channels into one long sample array for max capacity
        flat_samples = audio_int16.flatten()

        try:
            effective_sr = sr * audio_int16.shape[1]
            stego_flat, snr = lsb_embed(flat_samples, full_payload, key=chaos_key, capacity_sample_rate=effective_sr)
        except ValueError as e:
            raise HTTPException(status_code=400, detail=str(e))

        # Reshape back to stereo
        stego_int16 = stego_flat.reshape(-1, audio_int16.shape[1])
        
        out_buffer = io.BytesIO()
        sf.write(out_buffer, stego_int16, sr, format='WAV', subtype='PCM_16')
        out_buffer.seek(0)

    else:
        raise HTTPException(status_code=400, detail="Invalid payload type")

    return Response(
        content=out_buffer.read(),
        media_type="audio/wav",
        headers={
            "Content-Disposition": f'attachment; filename="stego_{cover_audio.filename}.wav"',
            "X-SNR": f"{snr:.2f}"
        }
    )

@app.post("/decode")
async def decode(
    stego_audio: UploadFile = File(...),
    chaos_key: str = Form("secret")
):
    audio_bytes = await stego_audio.read()

    try:
        # Read as int16 (needed for both LSB check and DWT-SVD fallback)
        audio_int16, sr = sf.read(io.BytesIO(audio_bytes), dtype='int16')
        
        # Flatten stereo to match how we embedded (all channels as one stream)
        flat_for_lsb = audio_int16.flatten()

        # ── Try LSB extraction first (image/audio payloads) ──
        lsb_result = lsb_extract(flat_for_lsb, key=chaos_key)

        if lsb_result is not None:
            type_len = lsb_result[0]
            payload_type = lsb_result[1:1+type_len].decode('utf-8')
            compressed_payload = lsb_result[1+type_len:]
            
            # Decompress the payload
            import zlib
            actual_payload = zlib.decompress(compressed_payload)

            if payload_type == "image":
                # Detect MIME type from file magic bytes
                mime = 'image/jpeg'
                if actual_payload[:8] == b'\x89PNG\r\n\x1a\n':
                    mime = 'image/png'
                elif actual_payload[:4] == b'RIFF':
                    mime = 'image/webp'
                elif actual_payload[:4] == b'GIF8':
                    mime = 'image/gif'
                return Response(
                    content=actual_payload,
                    media_type=mime,
                    headers={"X-Payload-Type": "image"}
                )

            elif payload_type == "audio":
                return Response(
                    content=actual_payload,
                    media_type="audio/wav",
                    headers={"X-Payload-Type": "audio"}
                )

            elif payload_type == "text":
                import zlib
                text = zlib.decompress(actual_payload).decode('utf-8', errors='ignore')
                return {"payload_type": "text", "content": text}

            else:
                raise HTTPException(status_code=400, detail=f"Unknown payload type: {payload_type}")

        # ── Fallback: DWT-SVD extraction (text payloads) ──
        # Read as float to match librosa.load() normalization used during encoding
        audio_float, sr2 = sf.read(io.BytesIO(audio_bytes), dtype='float32')
        if audio_float.ndim > 1:
            y = audio_float[:, 0]  # mono: take first channel
        else:
            y = audio_float
        extracted = extract_data(y, key=chaos_key)

        if not extracted:
            raise HTTPException(status_code=400, detail="Extraction failed — wrong key or unsupported file.")

        type_len = extracted[0]
        payload_type = extracted[1:1+type_len].decode('utf-8')
        actual_payload = extracted[1+type_len:]

        if payload_type == "text":
            import zlib
            return {
                "payload_type": "text",
                "content": zlib.decompress(actual_payload).decode('utf-8', errors='ignore')
            }
        else:
            raise HTTPException(status_code=400, detail="Extraction failed — wrong key or corrupted file.")

    except HTTPException:
        raise
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=400, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
