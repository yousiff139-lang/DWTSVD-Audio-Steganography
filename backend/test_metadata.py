import numpy as np
import soundfile as sf
import os

def test():
    data = np.zeros((100, 2), dtype=np.int16)
    sf.write('test.wav', data, 44100, format='WAV', subtype='PCM_16')
    
    with open('test.wav', 'ab') as f:
        f.write(b'SALT123456789012' + b'NONCE1234567') # 16 + 12 = 28 bytes
        
    try:
        data2, sr = sf.read('test.wav')
        print(f"Read successful. Shape: {data2.shape}")
        with open('test.wav', 'rb') as f:
            f.seek(-28, os.SEEK_END)
            metadata = f.read(28)
            print(f"Extracted metadata: {metadata}")
    except Exception as e:
        print(f"Failed: {e}")

if __name__ == '__main__':
    test()
