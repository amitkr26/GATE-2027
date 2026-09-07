import csv, re, sys
sys.stdout.reconfigure(encoding='utf-8')

with open('VISUAL_ASSET_MANIFEST.csv', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))

with open('02_MASTER_DATASET/MASTER_QUESTION_DATASET_V7_FORENSIC.csv', encoding='utf-8') as f:
    qdata = {r['question_id']: r for r in csv.DictReader(f)}

manifest_2018 = [r for r in rows if '2018' in r.get('question_id', '') or '2018' in r.get('asset_path', '')]
for r in manifest_2018:
    qid = r['question_id']
    asset = r['asset_path']
    m = re.search(r'MAIN_Q0*(\d+)', asset)
    if m:
        main_q = int(m.group(1))
        true_qid = f'GATE_2018_Q{main_q + 10}'
        curr_txt = qdata.get(qid, {}).get('question_text', '')[:50].replace('\n', ' ')
        true_txt = qdata.get(true_qid, {}).get('question_text', '')[:50].replace('\n', ' ')
        print(f'{asset}:')
        print(f'   Current: {qid} ("{curr_txt}")')
        print(f'   Target : {true_qid} ("{true_txt}")\n')
    else:
        curr_txt = qdata.get(qid, {}).get('question_text', '')[:50].replace('\n', ' ')
        print(f'{asset}: Root asset mapped to {qid} ("{curr_txt}")\n')
