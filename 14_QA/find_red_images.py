import io
import re
import csv
import numpy as np
from PIL import Image
import pymupdf

doc = pymupdf.open("GATE_EC_2027_COMPLETE_PREPARATION_GUIDE.pdf")
print(f"Total pages: {len(doc)}")

with open("VISUAL_ASSET_MANIFEST.csv", "r", encoding="utf-8") as f:
    manifest_rows = list(csv.DictReader(f))

# Map filename or size or check page text
red_images_info = []
seen_xrefs = set()

for pno in range(len(doc)):
    page = doc[pno]
    p_text = page.get_text()
    # Find question tag or year on page
    q_matches = re.findall(r'\[(Q-[A-Z]+-\d+)\]\s*GATE EC (\d{4})[^\n]*Q\.(\d+)', p_text)
    
    images = page.get_images(full=True)
    for img_info in images:
        xref = img_info[0]
        if xref in seen_xrefs:
            continue
        seen_xrefs.add(xref)
        base = doc.extract_image(xref)
        im = Image.open(io.BytesIO(base["image"])).convert("RGB")
        arr = np.array(im)
        w, h = im.size
        top_h = max(10, int(h * 0.15))
        top_region = arr[:top_h, :, :]
        red_mask = (top_region[:, :, 0] > 160) & (top_region[:, :, 1] < 60) & (top_region[:, :, 2] < 60)
        red_count = int(np.sum(red_mask))
        if red_count > 150:
            red_images_info.append({
                "page": pno + 1,
                "xref": xref,
                "size": (w, h),
                "red_pixels": red_count,
                "q_matches": q_matches
            })

print(f"Found {len(red_images_info)} images with red header pixels.")
from collections import Counter
year_counter = Counter()
for item in red_images_info:
    yrs = [m[1] for m in item["q_matches"]]
    for y in set(yrs):
        year_counter[y] += 1
    print(f"Page {item['page']}, xref {item['xref']}, size {item['size']}, red: {item['red_pixels']}, Qs: {item['q_matches']}")

print("\nDistribution across years on those pages:")
for y, c in year_counter.most_common():
    print(f"  {y}: {c}")
