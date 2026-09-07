import csv
import os
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('VISUAL_ASSET_MANIFEST.csv', 'r', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))

recent_manifest = [r for r in rows if int(r['year']) >= 2020]
print(f"Total manifest entries for 2020-2026: {len(recent_manifest)}")

with open('02_MASTER_DATASET/MASTER_QUESTION_DATASET_V7_FORENSIC.csv', 'r', encoding='utf-8') as f:
    v7_questions = {r['question_id']: r for r in csv.DictReader(f)}

diagram_keywords = ['shown', 'figure', 'circuit', 'graph', 'diagram', 'plot', 'block', 'schematic', 'table']

has_diagram_kw = []
no_diagram_kw = []

for r in recent_manifest:
    qid = r['question_id']
    q_data = v7_questions.get(qid)
    if not q_data:
        print(f"Missing in V7: {qid}")
        continue
    q_text = q_data['question_text'].lower()
    
    # check if question text refers to a figure/diagram/circuit/graph/shown
    kw_found = [kw for kw in diagram_keywords if kw in q_text]
    if kw_found:
        has_diagram_kw.append((r, kw_found, q_data['question_text'][:80]))
    else:
        no_diagram_kw.append((r, q_data['question_text'][:80]))

print(f"\nQuestions referencing a diagram/circuit/figure ({len(has_diagram_kw)}):")
for r, kws, excerpt in has_diagram_kw[:10]:
    print(f"  {r['question_id']} ({r['year']}) [{','.join(kws)}]: {excerpt.replace('\n', ' ')}")

print(f"\nQuestions with NO diagram reference in text ({len(no_diagram_kw)}):")
for r, excerpt in no_diagram_kw:
    print(f"  {r['question_id']} ({r['year']}): {excerpt.replace('\n', ' ')}")
