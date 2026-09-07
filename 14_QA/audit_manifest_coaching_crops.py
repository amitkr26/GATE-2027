import csv
import os
import pymupdf
from PIL import Image
import numpy as np

with open('VISUAL_ASSET_MANIFEST.csv', 'r', encoding='utf-8') as f:
    manifest = list(csv.DictReader(f))

print(f"Total entries in VISUAL_ASSET_MANIFEST.csv: {len(manifest)}")

sources = {}
classes = {}
problematic_images = []

for row in manifest:
    qid = row['question_id']
    yr = row['year']
    path = row['asset_path']
    src_pdf = row.get('source_pdf', '')
    vclass = row.get('visual_class', '')

    sources[src_pdf] = sources.get(src_pdf, 0) + 1
    classes[vclass] = classes.get(vclass, 0) + 1

    full_p = path if os.path.isabs(path) else os.path.join(".", path)
    if not os.path.exists(full_p):
        continue

    try:
        im = Image.open(full_p).convert('RGB')
        arr = np.array(im)
        w, h = im.size

        # Check for red header text in top 15%
        top_h = max(10, int(h * 0.15))
        top_region = arr[:top_h, :, :]
        red_mask = (top_region[:, :, 0] > 160) & (top_region[:, :, 1] < 60) & (top_region[:, :, 2] < 60)
        red_count = int(np.sum(red_mask))

        # Check for footer banner (e.g. gateacademy / copyright / colored bar at bottom 15%)
        bot_h = max(10, int(h * 0.15))
        bot_region = arr[-bot_h:, :, :]
        # Cyan / teal banner: gateacademy bar is cyan/teal (R < 100, G > 150, B > 150)
        teal_mask = (bot_region[:, :, 0] < 120) & (bot_region[:, :, 1] > 140) & (bot_region[:, :, 2] > 140)
        teal_count = int(np.sum(teal_mask))

        if red_count > 100 or teal_count > 500 or 'gateacademy' in path.lower():
            problematic_images.append({
                'qid': qid,
                'year': yr,
                'path': path,
                'src_pdf': src_pdf,
                'vclass': vclass,
                'size': (w, h),
                'red_pixels': red_count,
                'teal_pixels': teal_count
            })
    except Exception as e:
        print(f"Error reading {full_p}: {e}")

print("\n--- Source PDFs in Manifest ---")
for s, count in sorted(sources.items()):
    print(f"  {s}: {count}")

print("\n--- Visual Classes in Manifest ---")
for c, count in sorted(classes.items()):
    print(f"  {c}: {count}")

print(f"\n--- Problematic Coaching Images Identified: {len(problematic_images)} ---")
from collections import Counter
prob_by_yr = Counter(p['year'] for p in problematic_images)
for yr, cnt in sorted(prob_by_yr.items()):
    print(f"  {yr}: {cnt} images")

for p in problematic_images[:15]:
    print(f"  {p['qid']} ({p['year']}) | {p['vclass']} | size {p['size']} | red: {p['red_pixels']}, teal: {p['teal_pixels']} | {p['path']}")
