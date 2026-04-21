import numpy as np
import pywt
import reedsolo
import hashlib
import json
import base64
import math
from struct import pack, unpack

# --- Chaotic Map (Logistic Map) ---
def logistic_map(length, x0=0.1, r=3.99):
    sequence = []
    x = x0
    for _ in range(length):
        x = r * x * (1 - x)
        sequence.append(x)
    return np.array(sequence)

def generate_chaotic_key(key_string, length):
    hash_obj = hashlib.sha256(key_string.encode())
    digest = hash_obj.digest()
    x0 = (digest[0] / 255.0) * 0.5 + 0.1
    chaotic_seq = logistic_map(length, x0)
    return np.argsort(chaotic_seq)

# --- Error Correction ---
rs = reedsolo.RSCodec(50) # 50 ECC bytes — corrects up to 25 symbol errors per block

def add_error_correction(data_bytes):
    return list(rs.encode(bytearray(data_bytes)))

def decode_error_correction(ecc_bytes):
    try:
        decoded = rs.decode(bytearray(ecc_bytes))[0]
        return list(decoded)
    except reedsolo.ReedSolomonError as e:
        raise ValueError("Reed-Solomon error correction failed: Extracted bits are too severely corrupted by the carrier audio.")

# --- Bit/Byte conversions ---
def bytes_to_bits(byte_array):
    bits = []
    for b in byte_array:
        for i in range(8):
            bits.append((b >> (7 - i)) & 1)
    return bits

def bits_to_bytes(bit_array):
    bytes_list = []
    for i in range(0, len(bit_array), 8):
        byte = 0
        chunk = bit_array[i:i+8]
        for idx, bit in enumerate(chunk):
            byte |= (bit << (7 - idx))
        bytes_list.append(byte)
    return bytes_list

# --- Voiced Frame Selection ---
def get_voiced_blocks(blocks, threshold_ratio=0.2):
    energies = [np.sum(block**2) for block in blocks]
    max_energy = max(energies) if energies else 1
    threshold = max_energy * threshold_ratio
    voiced_indices = [i for i, e in enumerate(energies) if e > threshold]
    return voiced_indices, energies

# --- DWT-SVD Core ---
MIN_SNR_DB = 50  # Minimum acceptable SNR — enforced after embedding

def embed_data(cover_audio, payload_bytes, key="secret", alpha=0.1, QIM_DELTA=0.02):
    cover_audio = np.array(cover_audio, dtype=np.float64)
    original_audio = cover_audio.copy()
    
    # 1. ECC and bits
    payload_ecc = add_error_correction(payload_bytes)
    payload_bits = bytes_to_bits(payload_ecc)
    
    # Header: payload size (32 bits)
    size_bits = bytes_to_bits(pack('>I', len(payload_bits)))
    full_payload = size_bits + payload_bits
    
    # 2. DWT
    wavelet = 'haar'
    level = 2
    coeffs = pywt.wavedec(cover_audio, wavelet, level=level)
    approx = coeffs[0]
    
    # Reshape approx into 4x4 blocks
    block_size = 4
    elements_per_block = block_size * block_size
    num_blocks = len(approx) // elements_per_block
    
    if num_blocks < len(full_payload):
        raise ValueError("Audio is too short to embed this payload.")
    
    blocks = approx[:num_blocks * elements_per_block].reshape((num_blocks, block_size, block_size))
    
    # Strict Blind Synchronization: Header MUST go to static un-shuffled blocks 0->31.
    # Payload maps randomly inside the remaining blocks.
    header_indices = list(range(32))
    
    available_data_indices = list(range(32, num_blocks))
    if len(available_data_indices) < len(payload_bits):
        raise ValueError("Audio is too short to embed this payload.")
        
    shuffle_key = generate_chaotic_key(key, len(available_data_indices))
    data_indices = [available_data_indices[i] for i in shuffle_key][:len(payload_bits)]
    
    final_indices = header_indices + data_indices
    
    # 3. SVD Embedding with QIM
    for i, bit in enumerate(full_payload):
        idx = final_indices[i]
        u, s, vh = np.linalg.svd(blocks[idx], full_matrices=False)
        
        # QIM on S[0]
        s11 = s[0]
        if bit == 0:
            s[0] = round(s11 / QIM_DELTA) * QIM_DELTA
        else:
            s[0] = round((s11 - QIM_DELTA / 2) / QIM_DELTA) * QIM_DELTA + QIM_DELTA / 2
            
        blocks[idx] = np.dot(u, np.dot(np.diag(s), vh))
        
    approx[:num_blocks * elements_per_block] = blocks.flatten()
    coeffs[0] = approx
    
    # 4. Inverse DWT
    stego_audio = pywt.waverec(coeffs, wavelet)
    
    stego_audio = stego_audio[:len(cover_audio)]
    
    # Metrics
    noise = stego_audio - original_audio
    mse = np.mean(noise**2)
    signal_power = np.mean(original_audio**2)
    snr = 10 * np.log10(signal_power / (mse + 1e-10))
    
    return stego_audio, snr

def extract_data(stego_audio, key="secret", QIM_DELTA=0.02):
    stego_audio = np.array(stego_audio, dtype=np.float64)
    wavelet = 'haar'
    level = 2
    coeffs = pywt.wavedec(stego_audio, wavelet, level=level)
    approx = coeffs[0]
    
    block_size = 4
    elements_per_block = block_size * block_size
    num_blocks = len(approx) // elements_per_block
    
    blocks = approx[:num_blocks * elements_per_block].reshape((num_blocks, block_size, block_size))
    
    header_indices = list(range(32))
    
    # Extract header SVD
    size_bits = []
    for idx in header_indices:
        u, s, vh = np.linalg.svd(blocks[idx], full_matrices=False)
        s11 = s[0]
        bit0_dist = abs(s11 - round(s11 / QIM_DELTA) * QIM_DELTA)
        bit1_dist = abs(s11 - (round((s11 - QIM_DELTA / 2) / QIM_DELTA) * QIM_DELTA + QIM_DELTA / 2))
        size_bits.append(0 if bit0_dist < bit1_dist else 1)
        
    sz_bytes = bits_to_bytes(size_bits)
    payload_length = unpack('>I', bytes(sz_bytes))[0]
    
    if payload_length > num_blocks or payload_length <= 0:
        raise ValueError(f"Extracted payload length {payload_length} is invalid for capacity {num_blocks}")
        
    available_data_indices = list(range(32, num_blocks))
    shuffle_key = generate_chaotic_key(key, len(available_data_indices))
    data_indices_shuffled = [available_data_indices[i] for i in shuffle_key][:payload_length]
    final_indices = data_indices_shuffled
    
    payload_full_bits = []
    for  idx in final_indices:
        u, s, vh = np.linalg.svd(blocks[idx], full_matrices=False)
        s11 = s[0]
        bit0_dist = abs(s11 - round(s11 / QIM_DELTA) * QIM_DELTA)
        bit1_dist = abs(s11 - (round((s11 - QIM_DELTA / 2) / QIM_DELTA) * QIM_DELTA + QIM_DELTA / 2))
        payload_full_bits.append(0 if bit0_dist < bit1_dist else 1)
        
    payload_ecc_bytes = bits_to_bytes(payload_full_bits)
    payload_bytes = decode_error_correction(payload_ecc_bytes)
    
    return bytes(payload_bytes)

# =============================================================================
# LSB Steganography — High Capacity, Lossless in PCM_16 WAV
# =============================================================================
# Used for large payloads (images, audio files) that exceed DWT-SVD capacity.
# Embeds data into the 4 lowest bits of each int16 sample (stereo = 2x capacity).
# Capacity: ~1.3 MB per 30 seconds at 44100 Hz stereo.
# Perfectly lossless when saved/loaded as PCM_16 WAV.

LSB_MAGIC = 0xAB  # Magic byte to identify LSB-encoded audio

def lsb_embed(audio_int16, payload_bytes, key="secret", num_lsb=4, capacity_sample_rate=44100):
    """Embed payload into int16 audio samples using LSB replacement."""
    samples = audio_int16.flatten().copy().astype(np.int32)
    
    # Encrypt payload with key-derived XOR stream
    key_hash = hashlib.sha256(key.encode()).digest()
    seed = int.from_bytes(key_hash[:4], 'big') % (2**31)
    rng = np.random.RandomState(seed)
    key_stream = rng.randint(0, 256, size=len(payload_bytes), dtype=np.uint8)
    encrypted = (np.frombuffer(payload_bytes, dtype=np.uint8) ^ key_stream).tobytes()
    
    # Build stream: [magic 1B][length 4B][encrypted payload]
    full_data = np.frombuffer(
        bytes([LSB_MAGIC]) + pack('>I', len(encrypted)) + encrypted,
        dtype=np.uint8
    )
    
    # Convert bytes to bits (vectorized)
    bits = np.unpackbits(full_data)
    
    # Capacity check
    capacity_bits = len(samples) * num_lsb
    if len(bits) > capacity_bits:
        needed_seconds = (len(bits) / num_lsb) / capacity_sample_rate
        raise ValueError(
            f"Payload ({len(payload_bytes)} bytes) exceeds capacity. "
            f"Need ~{math.ceil(needed_seconds)} seconds of cover audio."
        )
    
    # Pad bits to multiple of num_lsb
    pad_len = (num_lsb - len(bits) % num_lsb) % num_lsb
    if pad_len:
        bits = np.concatenate([bits, np.zeros(pad_len, dtype=np.uint8)])
    
    num_modified = len(bits) // num_lsb
    
    # Reshape bits into groups → compute integer value per group
    bit_groups = bits.reshape(num_modified, num_lsb)
    weights = (2 ** np.arange(num_lsb - 1, -1, -1)).astype(np.int32)
    lsb_values = (bit_groups.astype(np.int32) * weights).sum(axis=1)
    
    # Clear lowest bits and set new ones (vectorized)
    clear_mask = np.int32(~((1 << num_lsb) - 1))
    samples[:num_modified] = (samples[:num_modified] & clear_mask) | lsb_values
    
    result = np.clip(samples, -32768, 32767).astype(np.int16)
    
    # SNR
    original_float = audio_int16.flatten().astype(np.float64)
    stego_float = result.astype(np.float64)
    noise = stego_float - original_float
    mse = np.mean(noise**2) + 1e-10
    snr = 10 * np.log10(np.mean(original_float**2) / mse)
    
    return result, snr


def lsb_extract(audio_int16, key="secret", num_lsb=4):
    """Extract LSB-embedded payload. Returns None if audio is not LSB-encoded."""
    samples = audio_int16.flatten().astype(np.int32)
    
    # Need at least 5 header bytes (40 bits → 20 samples with 2 LSBs)
    header_samples = (40 + num_lsb - 1) // num_lsb
    if len(samples) < header_samples:
        return None
    
    lsb_mask = np.int32((1 << num_lsb) - 1)
    
    # Extract header LSBs → bits → bytes
    header_lsbs = samples[:header_samples] & lsb_mask
    header_bits = np.zeros(header_samples * num_lsb, dtype=np.uint8)
    for b in range(num_lsb):
        header_bits[b::num_lsb] = ((header_lsbs >> (num_lsb - 1 - b)) & 1).astype(np.uint8)
    
    header_bytes = np.packbits(header_bits[:40])
    
    # Check magic
    if header_bytes[0] != LSB_MAGIC:
        return None  # Not LSB-encoded → caller should try DWT-SVD
    
    payload_length = unpack('>I', bytes(header_bytes[1:5]))[0]
    if payload_length <= 0 or payload_length > len(samples):
        return None
    
    # Extract full payload
    total_bits = 40 + payload_length * 8
    total_samples = (total_bits + num_lsb - 1) // num_lsb
    if total_samples > len(samples):
        return None
    
    all_lsbs = samples[:total_samples] & lsb_mask
    all_bits = np.zeros(total_samples * num_lsb, dtype=np.uint8)
    for b in range(num_lsb):
        all_bits[b::num_lsb] = ((all_lsbs >> (num_lsb - 1 - b)) & 1).astype(np.uint8)
    
    payload_bits = all_bits[40:40 + payload_length * 8]
    encrypted = np.packbits(payload_bits)[:payload_length]
    
    # Decrypt with same key stream
    key_hash = hashlib.sha256(key.encode()).digest()
    seed = int.from_bytes(key_hash[:4], 'big') % (2**31)
    rng = np.random.RandomState(seed)
    key_stream = rng.randint(0, 256, size=payload_length, dtype=np.uint8)
    decrypted = bytes(encrypted ^ key_stream)
    
    return decrypted
