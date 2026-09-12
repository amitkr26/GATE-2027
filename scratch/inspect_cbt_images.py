import json, os

with open("gate_cbt_portal/src/data/questions.json", "r", encoding="utf-8") as f:
    cbt = json.load(f)

has_img = [q for q in cbt if q.get("image") or q.get("has_image") or q.get("image_path")]
print(f"CBT questions with image fields: {len(has_img)}")
sample = [(q["id"], q.get("image"), q.get("image_path"), q.get("has_image")) for q in has_img[:10]]
for s in sample:
    print(s)

# check where images reside in gate_cbt_portal
cbt_dirs = [os.path.join(r, d) for r, ds, fs in os.walk("gate_cbt_portal") for d in ds]
print("CBT directories:", [d for d in cbt_dirs if "image" in d.lower() or "asset" in d.lower() or "public" in d.lower()])
