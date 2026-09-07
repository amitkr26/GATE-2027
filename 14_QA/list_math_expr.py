import csv

with open('VISUAL_ASSET_MANIFEST.csv', 'r', encoding='utf-8') as f:
    for r in csv.DictReader(f):
        if r['visual_class'] in ['CLASS_V3_MATH_EXPRESSION', 'CLASS_V2_DATA_TABLE']:
            print(f"{r['question_id']} ({r['year']}): {r['visual_class']} | {r['asset_path']}")
