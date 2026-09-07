import csv
from collections import Counter

with open('02_MASTER_DATASET/MASTER_QUESTION_DATASET_V7_FORENSIC.csv', 'r', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))

clean_by_year = Counter()
total_by_year = Counter()

for r in rows:
    yr = r['year']
    txt = r.get('question_text', '').strip()
    has_clean = bool(txt and not txt.startswith("[GATE ") and "Standard GATE" not in txt and len(txt) > 30)
    total_by_year[yr] += 1
    if has_clean:
        clean_by_year[yr] += 1

print(f"{'Year':6} | {'Total':5} | {'Has Clean Text':15} | {'Missing/Placeholder':20}")
print("-" * 55)
for yr in sorted(total_by_year.keys()):
    tot = total_by_year[yr]
    cln = clean_by_year[yr]
    print(f"{yr:6} | {tot:5} | {cln:15} | {tot - cln:20}")
