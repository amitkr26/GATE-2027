import csv, re, sys
sys.stdout.reconfigure(encoding='utf-8')

with open('VISUAL_ASSET_MANIFEST.csv', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))

with open('02_MASTER_DATASET/MASTER_QUESTION_DATASET_V7_FORENSIC.csv', encoding='utf-8') as f:
    qdata = {r['question_id']: r for r in csv.DictReader(f)}

years = ['2012', '2013', '2014', '2016', '2020', '2021', '2022', '2023']
for y in years:
    y_rows = [r for r in rows if r['question_id'].startswith(f'GATE_{y}')]
    print(f'Year {y}: {len(y_rows)} assets')
    for r in y_rows[:3]:
        qid = r['question_id']
        txt = qdata.get(qid, {}).get('question_text', '')[:60].replace('\n', ' ')
        print(f"   {qid} -> {r['asset_path']} | text: {txt}")
