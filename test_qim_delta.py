import sys
sys.path.insert(0, 'c:/Users/global-pc/Downloads/DWTSVD.Proj/backend')
import stego_core
import librosa
import numpy as np
import io
import soundfile as sf
import pywt

audio_path = librosa.ex('trumpet')
y, sr = librosa.load(audio_path, sr=44100)
y = np.tile(y, int(np.ceil((44100*30) / len(y))))[:44100*30]
y = y * 0.85 # Headroom

# Fake payload of random bytes (400 bytes)
import random
payload_bytes = bytes(random.choices(range(256), k=400))
key = "123"

for test_delta in [0.05, 0.1, 0.15, 0.2, 0.3]:
    stego_core.embed_data.__defaults__ = ("secret", 0.1, test_delta)
    stego_core.extract_data.__defaults__ = ("secret", test_delta)
    
    stego, snr = stego_core.embed_data(y.copy(), payload_bytes, key=key, QIM_DELTA=test_delta)
    
    out_buffer = io.BytesIO()
    sf.write(out_buffer, stego, 44100, format='WAV', subtype='PCM_16')
    out_buffer.seek(0)
    stego_read, _ = sf.read(out_buffer)
    
    try:
        # Extract RAW bits without RS error correction
        # We need to copy exactly what extract_data does internally
        stego_audio = np.array(stego_read, dtype=np.float64)
        coeffs = pywt.wavedec(stego_audio, 'haar', level=2)
        approx = coeffs[0]
        elements_per_block = 16
        num_blocks = len(approx) // elements_per_block
        blocks = approx[:num_blocks * elements_per_block].reshape((num_blocks, 4, 4))
        
        header_indices = list(range(32))
        size_bits = []
        for idx in header_indices:
            u, s, vh = np.linalg.svd(blocks[idx], full_matrices=False)
            s11 = s[0]
            b0 = abs(s11 - round(s11 / test_delta) * test_delta)
            b1 = abs(s11 - (round((s11 - test_delta / 2) / test_delta) * test_delta + test_delta / 2))
            size_bits.append(0 if b0 < b1 else 1)
            
        import struct
        sz_bytes = []
        for i in range(0, len(size_bits), 8):
            byte_val = 0
            for j in range(8):
                byte_val = (byte_val << 1) | size_bits[i+j]
            sz_bytes.append(byte_val)
        payload_length = struct.unpack('>I', bytes(sz_bytes))[0]
        
        # Calculate original payload length
        import reedsolo
        rs = reedsolo.RSCodec(10)
        # padding payload out just like embed_data
        
        expected_len = len(stego_core.bytes_to_bits(stego_core.add_error_correction(payload_bytes)))
        if payload_length != expected_len:
            print(f"DELTA {test_delta}: FAILED HEADER. length {payload_length} vs expected {expected_len}")
        else:
            print(f"DELTA {test_delta}: HEADER PASSED! Testing PAYLOAD BER...")
            available_data_indices = list(range(32, num_blocks))
            shuffle_key = stego_core.generate_chaotic_key(key, len(available_data_indices))
            data_indices_shuffled = [available_data_indices[i] for i in shuffle_key][:payload_length]
            
            payload_full_bits = []
            for idx in data_indices_shuffled:
                u, s, vh = np.linalg.svd(blocks[idx], full_matrices=False)
                s11 = s[0]
                b0 = abs(s11 - round(s11 / test_delta) * test_delta)
                b1 = abs(s11 - (round((s11 - test_delta / 2) / test_delta) * test_delta + test_delta / 2))
                payload_full_bits.append(0 if b0 < b1 else 1)
                
            original_ecc = stego_core.add_error_correction(payload_bytes)
            original_bits = stego_core.bytes_to_bits(original_ecc)
            
            errors = sum([1 for x, y in zip(payload_full_bits, original_bits) if x != y])
            ber = errors / payload_length
            print(f"DELTA {test_delta}: Errors={errors}/{payload_length} (BER={ber:.4f})")
            
    except Exception as e:
        print(f"DELTA {test_delta}: EXCEPTION {e}")
