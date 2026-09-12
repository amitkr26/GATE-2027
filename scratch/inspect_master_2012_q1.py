import csv, sys

sys.stdout.reconfigure(encoding="utf-8")

with open("02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv", "r", encoding="utf-8") as f:
    master = list(csv.DictReader(f))

for r in master:
    if r["question_id"] in ["GATE_2012_Q1", "GATE_2013_Q1"]:
        print(f"ID: {r['question_id']}")
        print(f"Text: {r['question_text']}")
        print(f"Answer: {r['answer']}")
        print(f"Image: {r['image_path']}")
        print("-" * 50)
