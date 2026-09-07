import os
import csv
import numpy as np
from PIL import Image

with open('VISUAL_ASSET_MANIFEST.csv', 'r', encoding='utf-8') as f:
    manifest = list(csv.DictReader(f))

coaching_images = []
for r in manifest:
    p = r['asset_path']
    full_p = p if os.path.isabs(p) else os.path.join(".", p)
    if not os.path.exists(full_p):
        continue
    # check if from 2020, 2022, 2023, 2024, 2025, 2026 or 2019
    if r['year'] in ['2019', '2020', '2022', '2023', '2024', '2025', '2026']:
        im = Image.open(full_p).convert('RGB')
        arr = np.array(im)
        w, h = im.size
        # Check top red
        top_h = max(10, int(h * 0.15))
        top_region = arr[:top_h, :, :]
        red_mask = (top_region[:, :, 0] > 160) & (top_region[:, :, 1] < 60) & (top_region[:, :, 2] < 60)
        red_count = int(np.sum(red_mask))

        # Check bot teal
        bot_h = max(10, int(h * 0.15))
        bot_region = arr[-bot_h:, :, :]
        teal_mask = (bot_region[:, :, 0] < 120) & (bot_region[:, :, 1] > 140) & (bot_region[:, :, 2] > 140)
        teal_count = int(np.sum(teal_mask))

        if red_count > 50 or teal_count > 200 or r['visual_class'] == 'CLASS_V3_MATH_EXPRESSION':
            coaching_images.append((r, w, h, red_count, teal_count))

print(f"Identified {len(coaching_images)} coaching images to analyze.")

# Analyze by visual_class
class_counts = {}
for r, w, h, red, teal in coaching_images:
    vc = r['visual_class']
    class_counts[vc] = class_counts.get(vc, 0) + 1

print("\nBy visual class:")
for vc, cnt in class_counts.items():
    print(f"  {vc}: {cnt}")
