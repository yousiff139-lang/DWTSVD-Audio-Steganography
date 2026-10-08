import os

import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))
import numpy as np
import stego_core

y = np.random.uniform(-0.5, 0.5, 100080).astype(np.float32)
try:
    stego_core.extract_data(y)
except Exception as e:
    print(e)

