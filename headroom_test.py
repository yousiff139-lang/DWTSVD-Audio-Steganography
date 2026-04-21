import numpy as np
import pywt
import soundfile as sf
import io

QIM_DELTA = 0.05
# Hide 400 bits, representing a larger payload which creates clipping pressure
bits_to_hide = [0, 1, 1, 0, 1, 0, 1, 1] * 50 

cover_audio = np.random.uniform(-1, 1, 44100).astype(np.float64)

# THE FIX: Scale cover_audio slightly to provide headroom 
cover_audio = cover_audio * 0.85

coeffs = pywt.wavedec(cover_audio, 'haar', level=2)
approx = coeffs[0]
num_blocks = len(approx) // 16
blocks = approx[:num_blocks*16].reshape((num_blocks, 4, 4))
header_indices = list(range(400))

for i, bit in enumerate(bits_to_hide):
    idx = header_indices[i]
    u, s, vh = np.linalg.svd(blocks[idx], full_matrices=False)
    
    s11 = s[0]
    if bit == 0:
        s[0] = round(s11 / QIM_DELTA) * QIM_DELTA
    else:
        s[0] = round((s11 - QIM_DELTA / 2) / QIM_DELTA) * QIM_DELTA + QIM_DELTA / 2
        
    blocks[idx] = np.dot(u, np.dot(np.diag(s), vh))

approx[:num_blocks*16] = blocks.flatten()
coeffs[0] = approx
stego_audio = pywt.waverec(coeffs, 'haar')
print("Max stego amplitude AFTER HEADROOM:", np.max(np.abs(stego_audio)))

out_buffer = io.BytesIO()
sf.write(out_buffer, stego_audio, 44100, format='WAV', subtype='PCM_16')
out_buffer.seek(0)
stego_read, _ = sf.read(out_buffer) 

# Extract
coeffs = pywt.wavedec(stego_read, 'haar', level=2)
approx = coeffs[0]
blocks = approx[:num_blocks*16].reshape((num_blocks, 4, 4))

extracted_bits = []
for idx in header_indices:
    u, s, vh = np.linalg.svd(blocks[idx], full_matrices=False)
    s11 = s[0]
    bit0_dist = abs(s11 - round(s11 / QIM_DELTA) * QIM_DELTA)
    bit1_dist = abs(s11 - (round((s11 - QIM_DELTA / 2) / QIM_DELTA) * QIM_DELTA + QIM_DELTA / 2))
    extracted_bits.append(0 if bit0_dist < bit1_dist else 1)

print("Match?", bits_to_hide == extracted_bits)
