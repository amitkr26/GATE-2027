#!/usr/bin/env python
"""
03_validate_visuals.py - Automated Visual Asset Quality Audit
Validates all recovered visual assets for format, dimensions, resolution,
and non-blank status.
"""

import os
import sys
import csv
import json
from PIL import Image, ImageStat

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
MANIFEST_PATH = os.path.join(PROJECT_ROOT, "VISUAL_ASSET_MANIFEST.csv")
OUT_JSON = os.path.join(PROJECT_ROOT, "11_BOOK_GENERATION", "validation", "visual_validation_report.json")

def validate_visuals():
    print("=" * 70)
    print("STEP 3: VISUAL ASSET QUALITY VALIDATION")
    print("=" * 70)

    if not os.path.exists(MANIFEST_PATH):
        raise FileNotFoundError(f"Missing manifest: {MANIFEST_PATH}")

    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        records = list(csv.DictReader(f))

    total = len(records)
    recovered = [r for r in records if r["asset_path"].strip()]
    pending = [r for r in records if not r["asset_path"].strip()]

    print(f"Total Visual Questions Manifested: {total}")
    print(f"Recovered Assets to Validate:     {len(recovered)}")
    print(f"Pending Manual Review Assets:     {len(pending)}")

    verified_pass = 0
    size_issues = 0
    blank_issues = 0
    missing_files = 0

    for r in recovered:
        p = os.path.join(PROJECT_ROOT, r["asset_path"])
        if not os.path.exists(p):
            missing_files += 1
            continue

        try:
            im = Image.open(p)
            w, h = im.size
            if w < 100 or h < 50:
                size_issues += 1
                continue

            stat = ImageStat.Stat(im.convert("L"))
            var = stat.var[0] if stat.var else 0.0
            if var < 2.0:
                blank_issues += 1
                continue

            verified_pass += 1
        except Exception as e:
            print(f"Error inspecting {p}: {e}")
            missing_files += 1

    print("\nQuality Audit Results:")
    print(f"  - Verified Pass (High Quality):  {verified_pass}")
    print(f"  - Size Issues (<100x50):         {size_issues}")
    print(f"  - Blank / Low Variance (<2.0):   {blank_issues}")
    print(f"  - Missing On Disk:               {missing_files}")

    report = {
        "status": "PASS" if missing_files == 0 and blank_issues == 0 else "WARNING",
        "total_manifest_records": total,
        "recovered_count": len(recovered),
        "pending_count": len(pending),
        "verified_pass": verified_pass,
        "size_issues": size_issues,
        "blank_issues": blank_issues,
        "missing_files": missing_files
    }

    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

    print(f"\nSaved report to: {OUT_JSON}")
    print("=" * 70)
    print("VISUAL ASSET AUDIT COMPLETED")
    print("=" * 70)
    return report

if __name__ == "__main__":
    validate_visuals()
