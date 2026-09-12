import csv

with open('02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv', 'r', encoding='utf-8') as f:
    rows = [r for r in csv.DictReader(f) if r['year'] == '2014']

for r in rows[:25]:
    txt = r['question_text'].replace('\n', ' ')[:60]
    print(f"{r['question_id']:<15} | num={r['question_number']:<2} | {r['subject']:<23} | ans={r['answer']:<10} | {txt}")
