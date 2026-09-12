import csv, os

with open("02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv", "r", encoding="utf-8") as f:
    master = list(csv.DictReader(f))

truly_missing = []
multi_paths = 0

for r in master:
    p = r.get("image_path", "").strip()
    if p:
        subpaths = [sp.strip() for sp in p.split(";") if sp.strip()]
        if len(subpaths) > 1:
            multi_paths += 1
        for sp in subpaths:
            if not os.path.exists(sp):
                truly_missing.append((r["question_id"], sp))

print(f"Multi-path entries: {multi_paths}")
print(f"Sub-paths truly missing on disk: {len(truly_missing)}")
if truly_missing:
    print("Sample truly missing:", truly_missing[:10])

