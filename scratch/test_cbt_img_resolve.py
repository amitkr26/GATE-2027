import json, os

with open("gate_cbt_portal/src/data/questions.json", "r", encoding="utf-8") as f:
    cbt = json.load(f)

img_patterns = {}
diag_dir = "gate_cbt_portal/public/assets/diagrams"
diag_files = set(os.listdir(diag_dir)) if os.path.exists(diag_dir) else set()

resolves = 0
fails = 0
failed_samples = []

for q in cbt:
    img = q.get("image")
    if img:
        # Check if file exists directly or by filename
        # e.g. /assets/diagrams/Q006.png -> public/assets/diagrams/Q006.png
        # or public + img
        rel = img.lstrip("/")
        full_path = os.path.join("gate_cbt_portal", "public", rel)
        if os.path.exists(full_path):
            resolves += 1
        else:
            fails += 1
            if len(failed_samples) < 10:
                failed_samples.append((q["id"], img, full_path))

print(f"CBT questions with image: {resolves + fails}, resolves: {resolves}, fails: {fails}")
print("Sample failures:", failed_samples)
