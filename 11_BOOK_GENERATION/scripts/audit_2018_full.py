import fitz, csv, os, re, sys
sys.stdout.reconfigure(encoding='utf-8')

doc = fitz.open('../18.pdf')
print(f'Auditing 18.pdf ({len(doc)} pages)...')

# Let's find each Q.xx in the PDF and check if it has images/drawings
with open('02_MASTER_DATASET/MASTER_QUESTION_DATASET_V7_FORENSIC.csv', encoding='utf-8') as f:
    qdata = {r['question_id']: r for r in csv.DictReader(f) if '2018' in r['question_id']}

with open('VISUAL_ASSET_MANIFEST.csv', encoding='utf-8') as f:
    manifest = [r for r in csv.DictReader(f) if '2018' in r['question_id']]

print(f'Total 2018 questions in dataset: {len(qdata)}')
print(f'Total 2018 questions in manifest: {len(manifest)}')

for r in manifest:
    qid = r['question_id']
    asset = r['asset_path']
    print(f"Manifest: {qid} -> {asset}")
