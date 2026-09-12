import csv

with open("02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv", "r", encoding="utf-8") as f:
    master = list(csv.DictReader(f))

for r in master:
    if r["question_id"] in ["GATE_2013_Q56", "GATE_2013_Q63", "GATE_2013_Q64"]:
        print(r["question_id"], "answer:", r.get("answer"), "options:", r.get("options")[:100])
