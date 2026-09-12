import json, hashlib, os

with open("13_PROJECT_MASTER_AUDIT/BASELINE_AUDIT_MANIFEST.json", "r", encoding="utf-8") as f:
    baseline = json.load(f)

def get_sha256(filepath):
    h = hashlib.sha256()
    with open(filepath, "rb") as f:
        while chunk := f.read(65536):
            h.update(chunk)
    return h.hexdigest()

# 1. Source PDFs
source_pdfs = baseline.get("source_pdfs", {})
print(f"Verifying {len(source_pdfs)} source PDFs...")
pdf_mismatches = []
for filename, meta in source_pdfs.items():
    filepath = os.path.join("EC_SOURCE", filename)
    expected_hash = meta["sha256"]
    if not os.path.exists(filepath):
        pdf_mismatches.append((filepath, "MISSING", expected_hash))
    else:
        actual_hash = get_sha256(filepath)
        if actual_hash != expected_hash:
            pdf_mismatches.append((filepath, actual_hash, expected_hash))

print(f"Source PDF mismatches: {len(pdf_mismatches)}")

# 2. Baseline Visual Assets
visual_assets = baseline.get("visual_assets", {})
print(f"Verifying {len(visual_assets)} baseline visual assets...")
asset_mismatches = []
for rel_path, meta in visual_assets.items():
    norm_path = os.path.normpath(rel_path)
    expected_hash = meta["sha256"]
    if not os.path.exists(norm_path):
        asset_mismatches.append((rel_path, "MISSING", expected_hash))
    else:
        actual_hash = get_sha256(norm_path)
        if actual_hash != expected_hash:
            asset_mismatches.append((rel_path, actual_hash, expected_hash))

print(f"Baseline visual asset mismatches: {len(asset_mismatches)}")

