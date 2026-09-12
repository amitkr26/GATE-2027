import json, csv

with open("02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv", "r", encoding="utf-8") as f:
    master = list(csv.DictReader(f))

with open("gate_cbt_portal/src/data/questions.json", "r", encoding="utf-8") as f:
    cbt = json.load(f)

print(f"Master total: {len(master)}, CBT total: {len(cbt)}")
master_ids = {r["question_id"] for r in master}
cbt_ids = {q["id"] for q in cbt}

in_master_not_cbt = [r["question_id"] for r in master if r["question_id"] not in cbt_ids]
in_cbt_not_master = [qid for qid in cbt_ids if qid not in master_ids]

print(f"In Master but not CBT: {len(in_master_not_cbt)}")
print(f"In CBT but not Master: {len(in_cbt_not_master)}")

# Group in_master_not_cbt by year
by_year = {}
for qid in in_master_not_cbt:
    yr = qid.split("_")[0].replace("EC", "").replace("GATE", "")
    by_year[yr] = by_year.get(yr, 0) + 1
print("Missing from CBT by year:", sorted(by_year.items()))

