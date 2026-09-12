import json

with open("13_PROJECT_MASTER_AUDIT/BASELINE_AUDIT_MANIFEST.json", "r", encoding="utf-8") as f:
    baseline = json.load(f)

print("Baseline keys:", list(baseline.keys()))
for k in baseline.keys():
    item = baseline[k]
    if isinstance(item, dict):
        print(f"Key {k} is dict with {len(item)} entries. Sample:")
        for subk, subv in list(item.items())[:2]:
            print(f"  {subk} -> {subv}")
    elif isinstance(item, list):
        print(f"Key {k} is list with {len(item)} entries. Sample:")
        for subv in item[:2]:
            print(f"  {subv}")
