import csv, os

with open("02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv", "r", encoding="utf-8") as f:
    master = list(csv.DictReader(f))

print("Master headers:", list(master[0].keys()))

has_img_records = [r for r in master if r.get("has_image") in ["True", "true", "1", True] or r.get("image_path")]
print(f"Master records with has_image or image_path: {len(has_img_records)}")

missing_master_images = []
for r in has_img_records:
    p = r.get("image_path", "")
    if p and not os.path.exists(p):
        missing_master_images.append((r["question_id"], p))

print(f"Master image paths missing on disk: {len(missing_master_images)}")
if missing_master_images:
    print("Sample missing from master:", missing_master_images[:5])

