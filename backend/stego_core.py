import numpy as np
import pywt
import reedsolo
import hashlib
import math
import os
from struct import pack, unpack
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend

# --- Cryptography (PBKDF2 + ChaCha20) ---
def derive_key(key_string: str, salt: bytes) -> bytes:
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=600000,
        backend=default_backend()
    )
    return kdf.derive(key_string.encode())

def get_chacha20_keystream(key: bytes, nonce: bytes, length: int) -> bytes:
    cipher = Cipher(algorithms.ChaCha20(key, nonce), mode=None, backend=default_backend())
    encryptor = cipher.encryptor()
    return encryptor.update(bytes(length))
    
def generate_chacha_permutation(key: bytes, nonce: bytes, length: int) -> np.ndarray:
    stream = get_chacha20_keystream(key, nonce, length * 4)
    uint32_array = np.frombuffer(stream, dtype=np.uint32)
    return np.argsort(uint32_array)

def generate_chacha_nonce_xor(nonce: bytes) -> bytes:
    n_array = bytearray(nonce)
    n_array[-1] ^= 1
    return bytes(n_array)

# --- Error Correction ---
rs = reedsolo.RSCodec(50)

def add_error_correction(data_bytes):
    data_bytes = bytes(data_bytes)
    padding_len = (50 - len(data_bytes) % 50) % 50
    padded = data_bytes + b'\x00' * padding_len
    
    encoded = []
    for i in range(0, len(padded), 50):
        chunk = padded[i:i+50]
        encoded.extend(rs.encode(bytearray(chunk)))
    return encoded

def decode_error_correction(ecc_bytes):
    ecc_bytes = bytes(ecc_bytes)
    decoded = []
    try:
        for i in range(0, len(ecc_bytes), 100):
            chunk = ecc_bytes[i:i+100]
            if len(chunk) == 100:
                decoded.extend(rs.decode(bytearray(chunk))[0])
            elif len(chunk) > 0:
                decoded.extend(rs.decode(bytearray(chunk))[0])
        return decoded
    except reedsolo.ReedSolomonError:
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

# --- Psychoacoustic Masking ---
def _hz_to_bark(f):
    """Convert frequency in Hz to Bark scale (Zwicker approximation)."""
    return 13.0 * np.arctan(0.00076 * f) + 3.5 * np.arctan((f / 7500.0) ** 2)

def _spreading_function(dz):
    """MPEG-1 psychoacoustic model spreading function (simplified).
    dz is the distance in Bark between masker and maskee."""
    sf = np.where(dz < 0,
                  27.0 * dz,               # lower slope: 27 dB/Bark
                  np.where(dz < 1,
                           -8.0 * dz,       # near-masker slope
                           -22.0 * dz))     # upper slope
    return sf

def compute_masking_profile(audio_signal, sample_rate=44100, frame_size=1024):
    """Compute a per-sample masking energy profile using bark-scale critical bands.
    
    Returns an array of masking threshold values (linear scale) 
    aligned to the audio signal length.
    """
    n_samples = len(audio_signal)
    n_frames = max(1, n_samples // frame_size)
    
    # Pre-compute bark-scale band edges
    freqs = np.fft.rfftfreq(frame_size, d=1.0/sample_rate)
    bark_values = _hz_to_bark(freqs)
    
    # Define 24 critical bands (standard Bark scale)
    n_bands = 24
    band_edges_bark = np.linspace(0, _hz_to_bark(sample_rate / 2), n_bands + 1)
    
    masking_profile = np.zeros(n_samples)
    
    for frame_idx in range(n_frames):
        start = frame_idx * frame_size
        end = min(start + frame_size, n_samples)
        frame = audio_signal[start:end]
        
        if len(frame) < frame_size:
            frame = np.pad(frame, (0, frame_size - len(frame)))
        
        # Apply Hanning window and compute power spectrum
        windowed = frame * np.hanning(frame_size)
        spectrum = np.abs(np.fft.rfft(windowed)) ** 2
        spectrum = np.maximum(spectrum, 1e-20)  # floor
        
        # Compute energy per critical band
        band_energy = np.zeros(n_bands)
        for b in range(n_bands):
            mask = (bark_values >= band_edges_bark[b]) & (bark_values < band_edges_bark[b + 1])
            if np.any(mask):
                band_energy[b] = np.sum(spectrum[mask])
        
        band_energy_db = 10.0 * np.log10(band_energy + 1e-20)
        
        # Apply spreading function across bands to get masking threshold
        masking_threshold_db = np.full(n_bands, -100.0)
        for b in range(n_bands):
            if band_energy_db[b] < -60:
                continue
            band_center = (band_edges_bark[b] + band_edges_bark[b + 1]) / 2.0
            for t in range(n_bands):
                target_center = (band_edges_bark[t] + band_edges_bark[t + 1]) / 2.0
                dz = target_center - band_center
                spread = band_energy_db[b] + _spreading_function(dz)
                masking_threshold_db[t] = max(masking_threshold_db[t], spread)
        
        # Convert back to linear and assign a single masking value per frame
        global_mask = np.mean(10.0 ** (masking_threshold_db / 10.0))
        masking_profile[start:end] = global_mask
    
    return masking_profile

def compute_block_deltas(cover_audio, blocks, base_delta=0.08, sample_rate=44100,
                         min_scale=0.4, max_scale=1.8):
    """Compute per-block adaptive QIM delta based on psychoacoustic masking.
    
    Blocks in louder/masked regions get larger deltas (more aggressive embedding).
    Blocks in quiet regions get smaller deltas (gentler embedding).
    
    Returns an array of delta values, one per block.
    """
    masking_profile = compute_masking_profile(cover_audio, sample_rate)
    
    n_blocks = len(blocks)
    elements_per_block = blocks.shape[1] * blocks.shape[2]  # 4x4 = 16
    
    block_mask_energy = np.zeros(n_blocks)
    # Each DWT approx coefficient maps to ~4 original samples (level-2 DWT)
    samples_per_block = elements_per_block * 4  # 16 coefficients * 4 samples each
    
    for i in range(n_blocks):
        # Map block index to approximate position in original audio
        start_sample = i * samples_per_block
        end_sample = min(start_sample + samples_per_block, len(masking_profile))
        if start_sample < len(masking_profile):
            block_mask_energy[i] = np.mean(masking_profile[start_sample:end_sample])
        else:
            block_mask_energy[i] = np.mean(masking_profile)
    
    # Normalize to [0, 1] range
    log_energy = np.log10(block_mask_energy + 1e-20)
    e_min, e_max = np.min(log_energy), np.max(log_energy)
    if e_max > e_min:
        normalized = (log_energy - e_min) / (e_max - e_min)
    else:
        normalized = np.full(n_blocks, 0.5)
    
    # Scale factors: quiet blocks get min_scale, loud blocks get max_scale
    scale_factors = min_scale + normalized * (max_scale - min_scale)
    
    return base_delta * scale_factors


def embed_data(cover_audio, payload_bytes, key="secret", salt=None, nonce=None, 
               QIM_DELTA=0.08, use_masking=False, sample_rate=44100):
    if salt is None: salt = b'\x00' * 16
    if nonce is None: nonce = b'\x00' * 16
    
    if cover_audio.ndim > 1:
        # Force mono for DWT-SVD as per original logic, or extract first channel
        cover_audio = cover_audio[:, 0]
    
    cover_audio = np.array(cover_audio, dtype=np.float64)
    original_audio = cover_audio.copy()
    
    k = derive_key(key, salt)
    
    # 1. ECC and bits
    payload_ecc = add_error_correction(payload_bytes)
    payload_bits = bytes_to_bits(payload_ecc)
    
    # Header: payload size in bytes (32 bits)
    size_bits = bytes_to_bits(pack('>I', len(payload_bytes)))
    full_payload = size_bits + payload_bits
    
    # 2. DWT
    wavelet = 'haar'
    level = 2
    coeffs = pywt.wavedec(cover_audio, wavelet, level=level)
    approx = coeffs[0]
    
    block_size = 4
    elements_per_block = block_size * block_size
    num_blocks = len(approx) // elements_per_block
    
    if num_blocks < len(full_payload):
        raise ValueError("Audio is too short to embed this payload.")
    
    blocks = approx[:num_blocks * elements_per_block].reshape((num_blocks, block_size, block_size))
    
    header_indices = list(range(32))
    available_data_indices = list(range(32, num_blocks))
    
    if len(available_data_indices) < len(payload_bits):
        raise ValueError("Audio is too short to embed this payload.")
        
    # ChaCha20 Scattering
    shuffle_indices = generate_chacha_permutation(k, nonce, len(available_data_indices))
    data_indices = [available_data_indices[i] for i in shuffle_indices][:len(payload_bits)]
    
    final_indices = header_indices + data_indices
    
    # 3. Compute per-block adaptive deltas if masking is enabled
    if use_masking:
        block_deltas = compute_block_deltas(original_audio, blocks, 
                                             base_delta=QIM_DELTA,
                                             sample_rate=sample_rate)
    
    # 4. SVD Embedding with QIM (adaptive or fixed delta)
    for i, bit in enumerate(full_payload):
        idx = final_indices[i]
        
        # Select delta: header blocks always use fixed delta for extraction compatibility
        # Only data blocks (after the 32-bit header) use adaptive masking deltas
        if use_masking and i >= 32:
            delta = block_deltas[idx]
        else:
            delta = QIM_DELTA
        
        d_0 = 0.0
        d_1 = delta / 2.0
        
        u, s, vh = np.linalg.svd(blocks[idx], full_matrices=False)
        
        s11 = s[0]
        d_b = d_0 if bit == 0 else d_1
        s[0] = round((s11 - d_b) / delta) * delta + d_b
            
        blocks[idx] = np.dot(u, np.dot(np.diag(s), vh))
        
    approx[:num_blocks * elements_per_block] = blocks.flatten()
    coeffs[0] = approx
    
    stego_audio = pywt.waverec(coeffs, wavelet)
    stego_audio = stego_audio[:len(cover_audio)]
    
    noise = stego_audio - original_audio
    mse = np.mean(noise**2) + 1e-10
    signal_power = np.mean(original_audio**2)
    snr = 10 * np.log10(signal_power / mse)
    
    return stego_audio, snr

def extract_data(stego_audio, key="secret", salt=None, nonce=None, QIM_DELTA=0.08,
                 use_masking=False, sample_rate=44100):
    if salt is None: salt = b'\x00' * 16
    if nonce is None: nonce = b'\x00' * 16
    
    if stego_audio.ndim > 1:
        stego_audio = stego_audio[:, 0]
        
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
    
    # Extract header SVD (always uses fixed base delta)
    d_0 = 0.0
    d_1 = QIM_DELTA / 2.0
    size_bits = []
    for idx in header_indices:
        u, s, vh = np.linalg.svd(blocks[idx], full_matrices=False)
        s11 = s[0]
        q_0 = round((s11 - d_0) / QIM_DELTA) * QIM_DELTA + d_0
        q_1 = round((s11 - d_1) / QIM_DELTA) * QIM_DELTA + d_1
        bit0_dist = abs(s11 - q_0)
        bit1_dist = abs(s11 - q_1)
        size_bits.append(0 if bit0_dist < bit1_dist else 1)
        
    sz_bytes = bits_to_bytes(size_bits)
    payload_len_bytes = unpack('>I', bytes(sz_bytes))[0]
    
    # Calculate the number of blocks and the size of the ECC payload in bits
    num_rs_blocks = math.ceil(payload_len_bytes / 50)
    payload_length_bits = num_rs_blocks * 100 * 8
    
    if payload_length_bits > (num_blocks - 32) or payload_length_bits <= 0:
        raise ValueError(f"Extracted payload length {payload_len_bytes} bytes is invalid for capacity.")
        
    k = derive_key(key, salt)
    
    available_data_indices = list(range(32, num_blocks))
    shuffle_indices = generate_chacha_permutation(k, nonce, len(available_data_indices))
    data_indices_shuffled = [available_data_indices[i] for i in shuffle_indices][:payload_length_bits]
    final_indices = data_indices_shuffled
    
    # Compute adaptive deltas if masking enabled
    if use_masking:
        block_deltas = compute_block_deltas(stego_audio, blocks,
                                             base_delta=QIM_DELTA,
                                             sample_rate=sample_rate)
    
    payload_full_bits = []
    for idx in final_indices:
        # Use adaptive delta for data blocks when masking enabled
        if use_masking:
            delta = block_deltas[idx]
        else:
            delta = QIM_DELTA
        
        d_0 = 0.0
        d_1 = delta / 2.0
        
        u, s, vh = np.linalg.svd(blocks[idx], full_matrices=False)
        s11 = s[0]
        q_0 = round((s11 - d_0) / delta) * delta + d_0
        q_1 = round((s11 - d_1) / delta) * delta + d_1
        bit0_dist = abs(s11 - q_0)
        bit1_dist = abs(s11 - q_1)
        payload_full_bits.append(0 if bit0_dist < bit1_dist else 1)
        
    payload_ecc_bytes = bits_to_bytes(payload_full_bits)
    payload_bytes_padded = decode_error_correction(payload_ecc_bytes)
    
    return bytes(payload_bytes_padded[:payload_len_bytes])

# =============================================================================
# LSB Steganography — Asymmetric Stereo with ChaCha20
# =============================================================================

LSB_MAGIC_ADAPTIVE = 0xAB5A3C7D # 4-byte magic word from Algorithm 1

TIER1_THRESHOLD = 1     
TIER2_THRESHOLD = 16    

def _compute_tier_map(samples_int32):
    msb_abs = np.abs(samples_int32 >> 8).astype(np.int32)
    bits_per_sample = np.full(len(samples_int32), 4, dtype=np.int32)
    bits_per_sample[msb_abs < TIER2_THRESHOLD] = 2
    bits_per_sample[msb_abs < TIER1_THRESHOLD] = 0
    return bits_per_sample

def lsb_embed(audio_int16, payload_bytes, key="secret", salt=None, nonce=None):
    if salt is None: salt = b'\x00' * 16
    if nonce is None: nonce = b'\x00' * 16
    
    if audio_int16.ndim != 2 or audio_int16.shape[1] != 2:
        raise ValueError("Asymmetric Stereo LSB requires exactly 2 channels (Stereo).")
        
    k = derive_key(key, salt)
    
    T_left = audio_int16[:, 0].astype(np.int32)
    T_right = audio_int16[:, 1].astype(np.int32)
    
    S = get_chacha20_keystream(k, nonce, len(T_left) + 8) # Need bytes for XOR
    nonce2 = generate_chacha_nonce_xor(nonce)
    S2 = get_chacha20_keystream(k, nonce2, len(T_right)) # S2 is for right channel XOR masking
    
    header_bytes = pack('>I', LSB_MAGIC_ADAPTIVE) + pack('>I', len(payload_bytes))
    enc_header_bytes = bytes([b ^ S[i] for i, b in enumerate(header_bytes)])
    
    full_payload = enc_header_bytes + payload_bytes
    bits = np.unpackbits(np.frombuffer(full_payload, dtype=np.uint8))
    
    tier_map = _compute_tier_map(T_left)
    
    pi = generate_chacha_permutation(k, nonce, len(T_left))
    
    total_capacity = int(np.sum(tier_map)) - (16 * 4) # 16 header samples
    if len(bits) - 64 > total_capacity:
        raise ValueError(f"Payload exceeds adaptive capacity.")
        
    # Embed header in the first 16 samples of Right channel (4 bits/sample)
    for i in range(16):
        n = 4
        val = 0
        for b in range(n):
            val = (val << 1) | int(bits[i*n + b])
        clear_mask = np.int32(~((1 << n) - 1))
        T_right[i] = (T_right[i] & clear_mask) | val
        
    # Embed payload starting from index 16
    payload_bits = bits[64:]
    bit_idx = 0
    
    for idx in pi:
        if idx < 16:
            continue # Skip header region
            
        n = tier_map[idx]
        if n == 0 or bit_idx >= len(payload_bits):
            continue
            
        remaining = len(payload_bits) - bit_idx
        embed_n = min(n, remaining)
        
        val = 0
        for b in range(embed_n):
            val = (val << 1) | int(payload_bits[bit_idx + b])
        val <<= (n - embed_n)
        
        mask_val = S2[idx] & ((1 << n) - 1)
        val = val ^ mask_val
        
        clear_mask = np.int32(~((1 << n) - 1))
        T_right[idx] = (T_right[idx] & clear_mask) | val
        
        bit_idx += embed_n
        if bit_idx >= len(payload_bits):
            break
            
    stego_int16 = np.column_stack((T_left, T_right)).astype(np.int16)
    
    original_float = audio_int16.astype(np.float64)
    stego_float = stego_int16.astype(np.float64)
    noise = stego_float - original_float
    mse = np.mean(noise**2) + 1e-10
    snr = 10 * np.log10(np.mean(original_float**2) / mse)
    
    return stego_int16, snr

def lsb_extract(audio_int16, key="secret", salt=None, nonce=None):
    if salt is None: salt = b'\x00' * 16
    if nonce is None: nonce = b'\x00' * 16
    
    if audio_int16.ndim != 2 or audio_int16.shape[1] != 2:
        return None
        
    k = derive_key(key, salt)
    
    T_left = audio_int16[:, 0].astype(np.int32)
    T_right = audio_int16[:, 1].astype(np.int32)
    
    S = get_chacha20_keystream(k, nonce, len(T_left) + 8)
    nonce2 = generate_chacha_nonce_xor(nonce)
    S2 = get_chacha20_keystream(k, nonce2, len(T_right))
    
    header_bits = []
    for i in range(16):
        n = 4
        val = T_right[i] & ((1 << n) - 1)
        for b in range(n - 1, -1, -1):
            header_bits.append((val >> b) & 1)
            
    enc_header_bytes = np.packbits(np.array(header_bits, dtype=np.uint8))
    header_bytes = bytes([b ^ S[i] for i, b in enumerate(enc_header_bytes)])
    
    magic = unpack('>I', header_bytes[0:4])[0]
    if magic != LSB_MAGIC_ADAPTIVE:
        return None
        
    payload_length = unpack('>I', header_bytes[4:8])[0]
    if payload_length <= 0 or payload_length > len(T_right):
        return None
        
    tier_map = _compute_tier_map(T_left)
    pi = generate_chacha_permutation(k, nonce, len(T_left))
    
    payload_bits = []
    bit_idx = 0
    total_payload_bits = payload_length * 8
    
    for idx in pi:
        if idx < 16:
            continue
            
        n = tier_map[idx]
        if n == 0:
            continue
            
        val = T_right[idx] & ((1 << n) - 1)
        mask_val = S2[idx] & ((1 << n) - 1)
        val = val ^ mask_val
        
        remaining = total_payload_bits - bit_idx
        embed_n = min(n, remaining)
        
        val >>= (n - embed_n)
        for b in range(embed_n - 1, -1, -1):
            payload_bits.append((val >> b) & 1)
            
        bit_idx += embed_n
        if bit_idx >= total_payload_bits:
            break
            
    if len(payload_bits) < total_payload_bits:
        return None
        
    return np.packbits(np.array(payload_bits, dtype=np.uint8)).tobytes()
