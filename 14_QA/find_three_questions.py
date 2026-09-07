import csv

targets = ['Q-NET-162', 'Q-CTL-052', 'Q-COM-023']

with open('02_MASTER_DATASET/MASTER_QUESTION_DATASET_V7_FORENSIC.csv', 'r', encoding='utf-8', errors='ignore') as f:
    reader = csv.DictReader(f)
    for row in reader:
        q_idx = row.get('question_index') or row.get('index') or ''
        # check if target matches question_id or other fields
        for t in targets:
            if t in str(row.values()):
                print(f"Matched {t}: question_id={row['question_id']}, year={row['year']}, qnum={row['question_number']}, subject={row['subject']}")

print("\nChecking VISUAL_ASSET_MANIFEST.csv:")
with open('VISUAL_ASSET_MANIFEST.csv', 'r', encoding='utf-8', errors='ignore') as f:
    reader = csv.DictReader(f)
    for row in reader:
        for t in ['scratch_xref_863', 'scratch_xref_1844', 'scratch_xref_1952']:
            pass
