import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'Source_Code')))
import numpy as np
import stego_core

# 9.07 sec audio
y = np.random.uniform(-0.5, 0.5, 400320).astype(np.float32)

# Simulate what user might have done: encode with 0.05, text payload (like "test")
payload = bytes([4]) + b"text" + b"x" * 20 

# Encode with 0.05
stego, _ = stego_core.embed_data(y, payload, QIM_DELTA=0.05)

# Extract with 0.02
try:
    stego_core.extract_data(stego, QIM_DELTA=0.02)
except Exception as e:
    print("Mismatched delta 0.05 -> 0.02 Extraction Failed:", type(e), e)
