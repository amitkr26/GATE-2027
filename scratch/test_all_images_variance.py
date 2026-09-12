import os
from PIL import Image
import numpy as np

img_dir = "08_VISUAL_ASSETS"
all_pngs = []
for root, dirs, files in os.walk(img_dir):
    for f in files:
        if f.lower().endswith(".png"):
            all_pngs.append(os.path.join(root, f))

print(f"Total PNGs found: {len(all_pngs)}")

corrupted = []
low_variance = []
zero_dimension = []

for p in all_pngs:
    is_2017_white = "08_VISUAL_ASSETS\\2017" in p or "08_VISUAL_ASSETS/2017" in p
    try:
        with Image.open(p) as img:
            w, h = img.size
            if w <= 0 or h <= 0:
                zero_dimension.append((p, w, h))
                continue
            
            # check variance
            arr = np.array(img.convert("L"))
            var = float(np.var(arr))
            if var < 5.0 and not is_2017_white:
                low_variance.append((p, var, w, h))
    except Exception as e:
        corrupted.append((p, str(e)))

print(f"Corrupted images: {len(corrupted)}")
print(f"Zero dimension images: {len(zero_dimension)}")
print(f"Low variance images (non-2017): {len(low_variance)}")
if low_variance:
    print("Sample low variance:", low_variance[:5])

