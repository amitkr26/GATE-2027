import json, csv

with open("02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv", "r", encoding="utf-8") as f:
    master = list(csv.DictReader(f))

with open("gate_cbt_portal/src/data/questions.json", "r", encoding="utf-8") as f:
    cbt = json.load(f)

cbt_by_id = {q["id"]: q for q in cbt}

for r in master:
    qid = r["question_id"]
    if qid in cbt_by_id:
        cq = cbt_by_id[qid]
        a_m = r.get("official_key", "").strip() or r.get("answer", "").strip()
        a_c = str(cq.get("answer", "")).strip()
        if a_m != a_c:
            print(f"QID: {qid} | Master official_key: '{r.get('official_key')}' | Master answer: '{r.get('answer')}' | CBT: '{a_c}' | Question Type: '{r.get('question_type')}'")
