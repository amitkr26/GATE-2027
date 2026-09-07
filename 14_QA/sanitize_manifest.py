import csv
import os

with open('VISUAL_ASSET_MANIFEST.csv', 'r', encoding='utf-8') as f:
    manifest = list(csv.DictReader(f))

# The non-diagram / pure-text questions identified in our deep audit
# plus any CLASS_V3_MATH_EXPRESSION that is purely text/matrix/equation that already exists in question text
purge_qids = {
    # 2022 pure text / MSQ
    'GATE_2022_Q28', 'GATE_2022_Q37', 'GATE_2022_Q40', 'GATE_2022_Q47',
    # 2023 pure text / formulas
    'GATE_2023_Q15', 'GATE_2023_Q16', 'GATE_2023_Q17', 'GATE_2023_Q38', 'GATE_2023_Q56', 'GATE_2023_Q61',
    # 2024 pure text / matrices / formulas
    'GATE_2024_Q14', 'GATE_2024_Q52', 'GATE_2024_Q55', 'GATE_2024_Q65',
    # 2025 pure text / matrices
    'GATE_2025_Q11', 'GATE_2025_Q14', 'GATE_2025_Q30', 'GATE_2025_Q33',
    # 2026 pure text / matrices
    'GATE_2026_Q11', 'GATE_2026_Q22', 'GATE_2026_Q26', 'GATE_2026_Q35',
    # 2016 pure math expressions
    'GATE_2016_Q11', 'GATE_2016_Q19',
    # 2014 pure math expressions
    'GATE_2014_Q14', 'GATE_2014_Q39',
    # 2013 pure math expressions
    'GATE_2013_Q19', 'GATE_2013_Q27'
}

# Also check 2019: in 2019, all questions are rendered via screenshot_path (08_VISUAL_ASSETS/GATE_2019_Single_Session_Q*.png)
# and the old entries in 08_VISUAL_ASSETS/2019/Single_Session/ were multi-question crops.
# So we purge any 2019 entries that point to the old 08_VISUAL_ASSETS/2019/Single_Session/ directory.

new_manifest = []
purged_count = 0

for r in manifest:
    qid = r['question_id']
    path = r.get('asset_path', '')
    
    if qid in purge_qids:
        purged_count += 1
        print(f"Purging pure-text/non-diagram entry: {qid} ({path})")
        continue
        
    if r['year'] == '2019' and 'Single_Session/GATE_2019' in path:
        purged_count += 1
        print(f"Purging legacy multi-question 2019 entry: {qid} ({path})")
        continue
        
    # Check if file exists and has reasonable size
    full_p = os.path.join(".", path)
    if not os.path.exists(full_p):
        purged_count += 1
        print(f"Purging missing file entry: {qid} ({path})")
        continue

    new_manifest.append(r)

print(f"\nOriginal manifest rows: {len(manifest)}")
print(f"Purged rows: {purged_count}")
print(f"New manifest rows: {len(new_manifest)}")

with open('VISUAL_ASSET_MANIFEST.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=list(manifest[0].keys()))
    writer.writeheader()
    writer.writerows(new_manifest)

print("VISUAL_ASSET_MANIFEST.csv successfully updated!")
