import zlib
import io
from PIL import Image
import numpy as np

# 1. Create a dummy 5MB image
# 2000x2000 random pixels
pixels = np.random.randint(0, 255, (2000, 2000, 3), dtype=np.uint8)
img = Image.fromarray(pixels)
img_byte_arr = io.BytesIO()
img.save(img_byte_arr, format='JPEG', quality=95)
print("Original size:", len(img_byte_arr.getvalue()))

# 2. Simulate encode payload processing
img_stream = io.BytesIO(img_byte_arr.getvalue())
loaded_img = Image.open(img_stream).convert('L')
loaded_img.thumbnail((64, 64))
compressed_byte_arr = io.BytesIO()
loaded_img.save(compressed_byte_arr, format='JPEG', quality=30)
compressed_bytes = compressed_byte_arr.getvalue()
payload_bytes = zlib.compress(compressed_bytes)

print("Payload size:", len(payload_bytes))

# 3. Simulate decode
decomp_payload = zlib.decompress(payload_bytes)
print("Decompressed size:", len(decomp_payload))
