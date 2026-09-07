import csv

with open('02_MASTER_DATASET/MASTER_QUESTION_DATASET_V7_FORENSIC.csv', 'r', encoding='utf-8') as f:
    for r in csv.DictReader(f):
        if 'input voltage is sinusoidal' in r['question_text'].lower():
            print(f"Match: {r['question_id']}: Year {r['year']} Q{r['question_number']} - {r['subject']} - {r['topic']}")
