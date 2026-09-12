import json, csv

with open("02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv", "r", encoding="utf-8") as f:
    master = list(csv.DictReader(f))

with open("gate_cbt_portal/src/data/questions.json", "r", encoding="utf-8") as f:
    cbt = json.load(f)

cbt_ids = {q["id"] for q in cbt}
in_master_not_cbt = [r["question_id"] for r in master if r["question_id"] not in cbt_ids]
print("Sample missing IDs:", in_master_not_cbt[:20])

# check years for these records in master
by_year = {}
for r in master:
    if r["question_id"] in in_master_not_cbt:
        yr = r.get("year")
        by_year[yr] = by_year.get(yr, 0) + 1
print("Missing from CBT by year field:", sorted(by_year.items()))

