import sys
sys.path.insert(0, 'c:/Users/global-pc/Downloads/DWTSVD.Proj/backend')
import numpy as np
import stego_core

# Try a few different random noises
for i in range(5):
    y = np.random.uniform(-0.5, 0.5, 100080).astype(np.float32)
    try:
        stego_core.extract_data(y)
    except Exception as e:
        print(f"Seed {i}:", e)
