import csv
from collections import Counter

with open('VISUAL_ASSET_MANIFEST.csv', 'r', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))

recent_manifest = [r for r in rows if int(r['year']) >= 2020]

# exclude the 16 non-diagrams
with open('02_MASTER_DATASET/MASTER_QUESTION_DATASET_V7_FORENSIC.csv', 'r', encoding='utf-8') as f:
    v7_questions = {r['question_id']: r for r in csv.DictReader(f)}

diagram_keywords = ['shown', 'figure', 'circuit', 'graph', 'diagram', 'plot', 'block', 'schematic', 'table']

has_diagram = []
for r in recent_manifest:
    qid = r['question_id']
    q_text = v7_questions[qid]['question_text'].lower()
    if any(kw in q_text for kw in diagram_keywords):
        has_diagram.append(r)

print(f"Total diagram questions in 2020-2026: {len(has_diagram)}")
cnt = Counter(r['year'] for r in has_diagram)
for yr, c in sorted(cnt.items()):
    print(f"  {yr}: {c}")
