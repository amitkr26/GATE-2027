import csv, sys
sys.stdout.reconfigure(encoding='utf-8')

with open('VISUAL_ASSET_MANIFEST.csv', encoding='utf-8') as f:
    for r in csv.DictReader(f):
        if '2018' in r['question_id']:
            qid = r['question_id']
            p = r['source_page']
            path = r['asset_path']
            notes = r['notes']
            print(f"{qid} | Page {p} | {path} | {notes}")
