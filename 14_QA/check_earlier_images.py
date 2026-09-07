import os
import csv
import numpy as np
from PIL import Image

with open('VISUAL_ASSET_MANIFEST.csv', 'r', encoding='utf-8') as f:
    manifest = list(csv.DictReader(f))

earlier_images = [r for r in manifest if int(r['year']) <= 2019]
print(f"Total images from <= 2019: {len(earlier_images)}")

flagged = []
for r in earlier_images:
    p = r['asset_path']
    full_p = p if os.path.isabs(p) else os.path.join(".", p)
    if not os.path.exists(full_p):
        print(f"Missing file: {full_p}")
        continue
    im = Image.open(full_p).convert('RGB')
    arr = np.array(im)
    w, h = im.size

    # Check top red
    top_h = max(10, int(h * 0.15))
    top_region = arr[:top_h, :, :]
    red_mask = (top_region[:, :, 0] > 160) & (top_region[:, :, 1] < 60) & (top_region[:, :, 2] < 60)
    red_count = int(np.sum(red_mask))

    # Check bottom teal
    bot_h = max(10, int(h * 0.15))
    bot_region = arr[-bot_h:, :, :]
    teal_mask = (bot_region[:, :, 0] < 120) & (bot_region[:, :, 1] > 140) & (bot_region[:, :, 2] > 140)
    teal_count = int(np.sum(teal_mask))

    # Check variance / blank
    std_dev = float(np.std(arr))

    if red_count > 50 or teal_count > 200 or std_dev < 5.0:
        flagged.append((r, red_count, teal_count, std_dev))

print(f"Flagged earlier images: {len(flagged)}")
for r, red, teal, std in flagged:
    print(f"  {r['question_id']} ({r['year']}) | src: {r.get('source_pdf')} | red: {red}, teal: {teal}, std: {std:.1f} | {r['asset_path']}")
