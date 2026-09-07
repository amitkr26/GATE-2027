import csv

with open('VISUAL_ASSET_MANIFEST.csv', 'r', encoding='utf-8') as f:
    manifest = list(csv.DictReader(f))

with open('02_MASTER_DATASET/MASTER_QUESTION_DATASET_V7_FORENSIC.csv', 'r', encoding='utf-8') as f:
    v7 = {r['question_id']: r for r in csv.DictReader(f)}

print(f"Total manifest rows: {len(manifest)}")

diagram_kws = ['shown', 'figure', 'circuit', 'graph', 'diagram', 'plot', 'block', 'schematic', 'table', 'network', 'curve']

no_kw_manifest = []
for r in manifest:
    qid = r['question_id']
    q_data = v7.get(qid)
    if not q_data:
        continue
    txt = q_data['question_text'].lower()
    if not any(kw in txt for kw in diagram_kws):
        no_kw_manifest.append(r)

print(f"Manifest rows with NO diagram keyword in question text: {len(no_kw_manifest)}")
for r in no_kw_manifest:
    print(f"  {r['question_id']} ({r['year']}) | class: {r['visual_class']} | path: {r['asset_path']}")
