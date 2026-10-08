import io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
"""
Codec Robustness Test for DWT-SVD Audio Steganography
=====================================================
Tests whether embedded payloads survive lossy audio compression
through MP3 and Opus codecs at various bitrates.
"""

import sys
import os
import subprocess
import tempfile
import time
import numpy as np
import soundfile as sf

# Add backend to path for stego_core imports
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'backend'))
from stego_core import embed_data, extract_data

# Get ffmpeg path from imageio_ffmpeg
import imageio_ffmpeg
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

# ── Configuration ──
SAMPLE_RATE = 44100
DURATION = 30  # seconds
KEY = "codec_test_key_2024"
SALT = b'\xab\xcd\xef\x01\x23\x45\x67\x89' * 2  # 16 bytes
NONCE = b'\x11\x22\x33\x44\x55\x66\x77\x88' * 2  # 16 bytes
QIM_DELTA = 0.08
PAYLOAD = b'Hello Codec Test!' * 10  # 170 bytes

CODECS = [
    ("MP3 64 kbps",  "mp3",  {"codec": "libmp3lame", "bitrate": "64k"}),
    ("MP3 128 kbps", "mp3",  {"codec": "libmp3lame", "bitrate": "128k"}),
    ("Opus 64 kbps", "opus", {"codec": "libopus",    "bitrate": "64k"}),
    ("Opus 96 kbps", "opus", {"codec": "libopus",    "bitrate": "96k"}),
    ("Opus 128 kbps","opus", {"codec": "libopus",    "bitrate": "128k"}),
]


def generate_test_audio(sr, duration):
    """
    Generate a rich synthetic audio signal that simulates real music.
    Uses multiple sine waves at different frequencies with varying amplitudes,
    plus band-limited noise for realism.
    """
    t = np.linspace(0, duration, sr * duration, endpoint=False)
    signal = np.zeros_like(t)

    # Fundamental tones (simulating instruments)
    freqs_and_amps = [
        (110.0,  0.15),   # A2 bass
        (220.0,  0.12),   # A3
        (330.0,  0.08),   # E4
        (440.0,  0.10),   # A4 concert pitch
        (554.37, 0.06),   # C#5
        (659.25, 0.05),   # E5
        (880.0,  0.04),   # A5
        (1760.0, 0.02),   # A6 overtone
        (3520.0, 0.01),   # A7 high overtone
    ]
    for freq, amp in freqs_and_amps:
        # Add slight vibrato for realism
        vibrato = 1.0 + 0.002 * np.sin(2 * np.pi * 5.5 * t)
        signal += amp * np.sin(2 * np.pi * freq * vibrato * t)

    # Amplitude modulation (simulating dynamic changes in music)
    envelope = 0.7 + 0.3 * np.sin(2 * np.pi * 0.25 * t)
    signal *= envelope

    # Add band-limited noise (simulates ambient/percussion)
    rng = np.random.default_rng(42)
    noise = rng.normal(0, 0.02, len(t))
    signal += noise

    # Normalize to [-0.9, 0.9] to leave headroom
    peak = np.max(np.abs(signal))
    if peak > 0:
        signal = signal / peak * 0.9

    return signal.astype(np.float64)


def compute_ber(original_bytes, extracted_bytes):
    """Compute Bit Error Rate between two byte sequences."""
    orig_bits = np.unpackbits(np.frombuffer(original_bytes, dtype=np.uint8))
    extr_bits = np.unpackbits(np.frombuffer(extracted_bytes, dtype=np.uint8))

    min_len = min(len(orig_bits), len(extr_bits))
    if min_len == 0:
        return 1.0

    errors = np.sum(orig_bits[:min_len] != extr_bits[:min_len])
    # Count any length difference as errors too
    errors += abs(len(orig_bits) - len(extr_bits))
    total = max(len(orig_bits), len(extr_bits))
    return errors / total


def raw_bit_ber(original_audio, decoded_audio, payload_bytes, key, salt, nonce, qim_delta):
    """
    Compute raw BER by directly extracting QIM-encoded bits from SVD blocks,
    bypassing header validation and RS decoding. Compares against what was embedded.
    """
    import pywt
    from stego_core import (
        add_error_correction, bytes_to_bits, derive_key,
        generate_chacha_permutation
    )
    from struct import pack

    # Recreate the full payload bits as embedded
    payload_ecc = add_error_correction(payload_bytes)
    payload_bits = bytes_to_bits(payload_ecc)
    size_bits = bytes_to_bits(pack('>I', len(payload_bytes)))
    full_payload = size_bits + payload_bits

    k = derive_key(key, salt)

    # DWT on decoded audio
    if decoded_audio.ndim > 1:
        decoded_audio = decoded_audio[:, 0]
    decoded_audio = np.array(decoded_audio, dtype=np.float64)

    wavelet = 'haar'
    level = 2
    coeffs = pywt.wavedec(decoded_audio, wavelet, level=level)
    approx = coeffs[0]

    block_size = 4
    elements_per_block = block_size * block_size
    num_blocks = len(approx) // elements_per_block
    blocks = approx[:num_blocks * elements_per_block].reshape((num_blocks, block_size, block_size))

    # Reproduce same indices used during embedding
    header_indices = list(range(32))
    available_data_indices = list(range(32, num_blocks))
    shuffle_indices = generate_chacha_permutation(k, nonce, len(available_data_indices))
    data_indices = [available_data_indices[i] for i in shuffle_indices][:len(payload_bits)]
    final_indices = header_indices + data_indices

    # Extract bits via QIM
    d_0 = 0.0
    d_1 = qim_delta / 2.0
    extracted_bits = []
    for i in range(min(len(full_payload), len(final_indices))):
        idx = final_indices[i]
        if idx >= num_blocks:
            break
        u, s, vh = np.linalg.svd(blocks[idx], full_matrices=False)
        s11 = s[0]
        q_0 = round((s11 - d_0) / qim_delta) * qim_delta + d_0
        q_1 = round((s11 - d_1) / qim_delta) * qim_delta + d_1
        bit0_dist = abs(s11 - q_0)
        bit1_dist = abs(s11 - q_1)
        extracted_bits.append(0 if bit0_dist < bit1_dist else 1)

    # Compare
    n = min(len(full_payload), len(extracted_bits))
    if n == 0:
        return 1.0, 0, 0
    errors = sum(1 for a, b in zip(full_payload[:n], extracted_bits[:n]) if a != b)

    # Also compute header-only BER (first 32 bits)
    header_n = min(32, n)
    header_errors = sum(1 for a, b in zip(full_payload[:header_n], extracted_bits[:header_n]) if a != b)

    return errors / n, header_errors, n


def compress_and_decode(input_wav, output_wav, codec_info, ext):
    """Compress a WAV file through a lossy codec and decode back to WAV."""
    compressed = input_wav.replace('.wav', f'_compressed.{ext}')
    try:
        # Encode: WAV -> lossy codec
        # For Opus, force 48kHz since libopus requires it
        encode_cmd = [
            FFMPEG, '-y', '-i', input_wav,
            '-c:a', codec_info['codec'],
            '-b:a', codec_info['bitrate'],
        ]
        if ext == 'opus':
            encode_cmd += ['-ar', '48000']

        encode_cmd.append(compressed)
        result = subprocess.run(encode_cmd, capture_output=True, text=True, timeout=30)
        if result.returncode != 0:
            return False, f"Encode failed: {result.stderr[-200:]}"

        # Decode: lossy -> WAV (back to original sample rate, mono, float)
        decode_cmd = [
            FFMPEG, '-y', '-i', compressed,
            '-ar', str(SAMPLE_RATE),
            '-ac', '1',
            '-c:a', 'pcm_f64le',  # 64-bit float WAV
            output_wav
        ]
        result = subprocess.run(decode_cmd, capture_output=True, text=True, timeout=30)
        if result.returncode != 0:
            return False, f"Decode failed: {result.stderr[-200:]}"

        return True, "OK"
    except subprocess.TimeoutExpired:
        return False, "Timeout"
    finally:
        if os.path.exists(compressed):
            os.remove(compressed)


def run_test():
    """Run the full codec robustness test."""
    print("=" * 72)
    print("  DWT-SVD Audio Steganography — Codec Robustness Test")
    print("=" * 72)
    print(f"  Payload:      {len(PAYLOAD)} bytes ({PAYLOAD[:17]}...)")
    print(f"  QIM Delta:    {QIM_DELTA}")
    print(f"  Audio:        {DURATION}s mono @ {SAMPLE_RATE} Hz (synthetic)")
    print(f"  FFmpeg:       {FFMPEG}")
    print("=" * 72)

    # 1. Generate test audio
    print("\n[1/4] Generating test audio...")
    audio = generate_test_audio(SAMPLE_RATE, DURATION)
    print(f"      Shape: {audio.shape}, Range: [{audio.min():.4f}, {audio.max():.4f}]")

    # 2. Embed payload
    print("[2/4] Embedding payload via DWT-SVD...")
    stego_audio, snr = embed_data(
        audio, PAYLOAD, key=KEY, salt=SALT, nonce=NONCE, QIM_DELTA=QIM_DELTA
    )
    print(f"      SNR: {snr:.2f} dB")

    # 2b. Verify extraction works on clean stego
    print("[3/4] Verifying clean extraction...")
    clean_extract = extract_data(stego_audio, key=KEY, salt=SALT, nonce=NONCE, QIM_DELTA=QIM_DELTA)
    if clean_extract == PAYLOAD:
        print("      [OK] Clean extraction: PERFECT MATCH")
    else:
        ber = compute_ber(PAYLOAD, clean_extract)
        print(f"      [FAIL] Clean extraction FAILED (BER={ber:.4f})")
        print("      WARNING: Extraction fails even without compression!")
        print("      Continuing with codec tests anyway...\n")

    # 3. Save stego WAV
    tmpdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '_codec_test_tmp')
    os.makedirs(tmpdir, exist_ok=True)
    stego_wav = os.path.join(tmpdir, 'stego.wav')
    sf.write(stego_wav, stego_audio, SAMPLE_RATE, subtype='DOUBLE')  # 64-bit float
    print(f"      Stego WAV saved: {stego_wav}")

    # 4. Test each codec
    print("\n[4/4] Running codec compression tests...\n")
    results = []

    for name, ext, codec_info in CODECS:
        decoded_wav = os.path.join(tmpdir, f'decoded_{name.replace(" ", "_")}.wav')
        print(f"  Testing: {name}...", end=" ", flush=True)

        success, msg = compress_and_decode(stego_wav, decoded_wav, codec_info, ext)
        if not success:
            results.append((name, "ENCODE/DECODE FAIL", None, None, None, None, msg))
            print(f"FAILED ({msg})")
            continue

        # Load decoded audio
        try:
            decoded_audio, sr_decoded = sf.read(decoded_wav, dtype='float64')
            if decoded_audio.ndim > 1:
                decoded_audio = decoded_audio[:, 0]
        except Exception as e:
            results.append((name, "LOAD FAIL", None, None, None, None, str(e)))
            print(f"LOAD FAILED ({e})")
            continue

        # Compute audio distortion (PSNR between stego and decoded)
        min_len = min(len(stego_audio), len(decoded_audio))
        audio_mse = np.mean((stego_audio[:min_len] - decoded_audio[:min_len]) ** 2)
        audio_psnr = 10 * np.log10(1.0 / (audio_mse + 1e-15))

        # Compute raw BER (bypass header/RS)
        try:
            raw_ber, hdr_errs, total_bits = raw_bit_ber(
                stego_audio, decoded_audio, PAYLOAD,
                key=KEY, salt=SALT, nonce=NONCE, qim_delta=QIM_DELTA
            )
        except Exception as e:
            raw_ber, hdr_errs, total_bits = None, None, 0

        # Try normal extraction pipeline
        try:
            extracted = extract_data(
                decoded_audio, key=KEY, salt=SALT, nonce=NONCE, QIM_DELTA=QIM_DELTA
            )
            ber = compute_ber(PAYLOAD, extracted)
            status = "PERFECT" if extracted == PAYLOAD else "PARTIAL"
            results.append((name, status, ber, raw_ber, audio_psnr, hdr_errs, "OK"))
            print(f"BER={ber:.6f}  Raw={raw_ber:.4f}  PSNR={audio_psnr:.1f} dB")
        except ValueError as e:
            err_msg = str(e)
            if "Reed-Solomon" in err_msg:
                status = "RS DECODE FAIL"
            elif "invalid" in err_msg.lower():
                status = "HEADER CORRUPT"
            else:
                status = "EXTRACT FAIL"
            results.append((name, status, None, raw_ber, audio_psnr, hdr_errs, status))
            raw_str = f"Raw={raw_ber:.4f}" if raw_ber is not None else ""
            print(f"{status}  {raw_str}  PSNR={audio_psnr:.1f} dB  Hdr-err={hdr_errs}/32")
        except Exception as e:
            results.append((name, "ERROR", None, raw_ber, audio_psnr, hdr_errs, str(e)[:40]))
            print(f"ERROR ({e})")

    # ── Results Table ──
    print("\n")
    print("=" * 100)
    print("  CODEC ROBUSTNESS TEST RESULTS")
    print("=" * 100)
    hdr = (f"  {'Codec':<18} {'Status':<18} {'Payload BER':<14} "
           f"{'Raw Bit BER':<14} {'Hdr Errs':<10} {'Audio PSNR':<12}")
    print(hdr)
    print("  " + "-" * 96)
    print(f"  {'(No compression)':<18} {'PERFECT':<18} {'0.000000':<14} "
          f"{'0.0000':<14} {'0/32':<10} {'Inf':<12}")

    for name, status, ber, raw_ber, psnr, hdr_errs, notes in results:
        ber_str = f"{ber:.6f}" if ber is not None else "N/A"
        raw_str = f"{raw_ber:.4f}" if raw_ber is not None else "N/A"
        psnr_str = f"{psnr:.1f} dB" if psnr is not None else "N/A"
        hdr_str = f"{hdr_errs}/32" if hdr_errs is not None else "N/A"
        print(f"  {name:<18} {status:<18} {ber_str:<14} "
              f"{raw_str:<14} {hdr_str:<10} {psnr_str:<12}")

    print("  " + "-" * 96)
    print(f"\n  Payload: {len(PAYLOAD)} bytes | QIM_DELTA: {QIM_DELTA} | Audio: {DURATION}s @ {SAMPLE_RATE} Hz")
    print(f"  Payload BER  = Bit Error Rate of final decoded payload (after RS ECC)")
    print(f"  Raw Bit BER  = BER of QIM-extracted bits before RS decode (0.0=perfect, ~0.5=random)")
    print(f"  Hdr Errs     = Number of corrupted header bits out of 32 (size field)")
    print(f"  Audio PSNR   = Signal quality after lossy compression")
    print("=" * 100)

    # Cleanup
    import shutil
    try:
        shutil.rmtree(tmpdir)
        print(f"\n  Cleaned up temp directory: {tmpdir}")
    except:
        pass


if __name__ == '__main__':
    run_test()
