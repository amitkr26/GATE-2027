import json, os

with open("13_PROJECT_MASTER_AUDIT/BASELINE_AUDIT_MANIFEST.json", "r", encoding="utf-8") as f:
    baseline = json.load(f)

baseline_assets = baseline.get("visual_assets", {})
low_var_files = [
    '08_VISUAL_ASSETS\\2015\\Network_Theory\\S3_Q025_diagram.png',
    '08_VISUAL_ASSETS\\2021\\Analog_Circuits\\Q013.png',
    '08_VISUAL_ASSETS\\2021\\Analog_Circuits\\Q015.png',
    '08_VISUAL_ASSETS\\2021\\Network_Theory\\Q027.png'
]

for p in low_var_files:
    norm_p = p.replace("\\", "/")
    in_baseline = norm_p in baseline_assets
    print(f"File: {norm_p} | In baseline: {in_baseline}")

