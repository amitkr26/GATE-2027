import csv
import os
import pymupdf
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('VISUAL_ASSET_MANIFEST.csv', 'r', encoding='utf-8') as f:
    manifest = list(csv.DictReader(f))

with open('02_MASTER_DATASET/MASTER_QUESTION_DATASET_V7_FORENSIC.csv', 'r', encoding='utf-8') as f:
    v7_questions = {r['question_id']: r for r in csv.DictReader(f)}

print(f"Total manifest entries: {len(manifest)}")

for yr in ['2020', '2021', '2022', '2023', '2024', '2025', '2026']:
    yr_entries = [r for r in manifest if r['year'] == yr]
    print(f"\n=== Year {yr}: {len(yr_entries)} entries ===")
    for r in yr_entries:
        qid = r['question_id']
        qnum = r['question_number']
        vclass = r['visual_class']
        q_data = v7_questions.get(qid, {})
        q_text = q_data.get('question_text', '').replace('\n', ' ')[:60]
        print(f"  {qid} (Q.{qnum}): {vclass} | text: {q_text}")
