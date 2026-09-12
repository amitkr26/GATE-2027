import csv, os

with open("02_MASTER_DATASET/QUESTION_IMAGE_MAP.csv", "r", encoding="utf-8") as f:
    img_map = list(csv.DictReader(f))

print(f"Total rows in QUESTION_IMAGE_MAP.csv: {len(img_map)}")
print("Header fields:", list(img_map[0].keys()) if img_map else [])

missing_on_disk = []
for r in img_map:
    p = r.get("image_path", "")
    if not os.path.exists(p):
        missing_on_disk.append((r.get("question_id"), p))

print(f"Image paths missing on disk: {len(missing_on_disk)}")
if missing_on_disk:
    print("Sample missing:", missing_on_disk[:5])

# Check all PNGs in 08_VISUAL_ASSETS
all_pngs = []
for root, dirs, files in os.walk("08_VISUAL_ASSETS"):
    for file in files:
        if file.lower().endswith(".png"):
            norm_p = os.path.normpath(os.path.join(root, file))
            all_pngs.append(norm_p)

print(f"Total PNG files on disk in 08_VISUAL_ASSETS: {len(all_pngs)}")

# Check if every disk PNG is accounted for in QUESTION_IMAGE_MAP
map_paths = {os.path.normpath(r.get("image_path", "")) for r in img_map}
unmapped_disk_pngs = [p for p in all_pngs if p not in map_paths]
print(f"Disk PNGs not in QUESTION_IMAGE_MAP: {len(unmapped_disk_pngs)}")
if unmapped_disk_pngs:
    print("Sample unmapped disk PNGs:", unmapped_disk_pngs[:5])

