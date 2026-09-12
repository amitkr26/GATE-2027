import csv, os

with open("02_MASTER_DATASET/QUESTION_IMAGE_MAP.csv", "r", encoding="utf-8") as f:
    img_map = list(csv.DictReader(f))

missing_on_disk = []
for r in img_map:
    p = r.get("relative_path", "")
    if not os.path.exists(p):
        missing_on_disk.append((r.get("question_id"), p))

print(f"Total rows in QUESTION_IMAGE_MAP: {len(img_map)}")
print(f"Missing on disk with relative_path: {len(missing_on_disk)}")

all_pngs = []
for root, dirs, files in os.walk("08_VISUAL_ASSETS"):
    for file in files:
        if file.lower().endswith(".png"):
            norm_p = os.path.normpath(os.path.join(root, file))
            all_pngs.append(norm_p)

map_paths = {os.path.normpath(r.get("relative_path", "")) for r in img_map}
unmapped_disk_pngs = [p for p in all_pngs if p not in map_paths]
print(f"Disk PNGs not in QUESTION_IMAGE_MAP: {len(unmapped_disk_pngs)}")
