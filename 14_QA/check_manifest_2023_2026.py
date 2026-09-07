import csv
from collections import Counter

with open('VISUAL_ASSET_MANIFEST.csv', 'r', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))

print(f"Total rows: {len(rows)}")
for r in rows:
    if r['year'] in ['2023', '2026']:
        print(f"{r['question_id']}: {r['asset_path']} | src: {r.get('source_pdf', '')}")
