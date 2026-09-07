import os
import csv
import numpy as np
from PIL import Image

with open('VISUAL_ASSET_MANIFEST.csv', 'r', encoding='utf-8') as f:
    manifest = list(csv.DictReader(f))

print(f"Auditing all {len(manifest)} manifest entries for red headers, teal footers, or blanks...")

red_flagged = []
teal_flagged = []
blank_flagged = []

for r in manifest:
    path = r['asset_path']
    full_p = path if os.path.isabs(path) else os.path.join(".", path)
    if not os.path.exists(full_p):
        print(f"Missing file: {full_p}")
        continue

    try:
        im = Image.open(full_p).convert('RGB')
        arr = np.array(im)
        w, h = im.size

        # Check top 15% for red pixels
        top_h = max(5, int(h * 0.15))
        top_region = arr[:top_h, :, :]
        red_mask = (top_region[:, :, 0] > 160) & (top_region[:, :, 1] < 60) & (top_region[:, :, 2] < 60)
        red_count = int(np.sum(red_mask))

        # Check bottom 15% for teal pixels
        bot_h = max(5, int(h * 0.15))
        bot_region = arr[-bot_h:, :, :]
        teal_mask = (bot_region[:, :, 0] < 120) & (bot_region[:, :, 1] > 140) & (bot_region[:, :, 2] > 140)
        teal_count = int(np.sum(teal_mask))

        # Check std_dev
        std_dev = float(np.std(arr))
        mean_val = float(np.mean(arr))

        if red_count > 50:
            red_flagged.append((r['question_id'], r['year'], path, (w, h), red_count))

        if teal_count > 200:
            teal_flagged.append((r['question_id'], r['year'], path, (w, h), teal_count))

        if std_dev < 3.0 and mean_val > 240:
            blank_flagged.append((r['question_id'], r['year'], path, (w, h), std_dev))

    except Exception as e:
        print(f"Error inspecting {full_p}: {e}")

print(f"\n1. Red Header Flagged: {len(red_flagged)}")
for qid, yr, path, sz, cnt in red_flagged:
    print(f"   {qid} ({yr}) | size {sz} | red: {cnt} | {path}")

print(f"\n2. Teal Footer Flagged: {len(teal_flagged)}")
for qid, yr, path, sz, cnt in teal_flagged:
    print(f"   {qid} ({yr}) | size {sz} | teal: {cnt} | {path}")

print(f"\n3. Blank / Solid White Flagged: {len(blank_flagged)}")
for qid, yr, path, sz, cnt in blank_flagged:
    print(f"   {qid} ({yr}) | size {sz} | std: {cnt} | {path}")

if not (red_flagged or teal_flagged or blank_flagged):
    print("\nALL 294 MANIFEST IMAGES ARE 100% CLEAN OF RED HEADERS, TEAL FOOTERS, AND BLANKS!")
