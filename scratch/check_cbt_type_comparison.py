import json

with open("gate_cbt_portal/src/data/questions.json", "r", encoding="utf-8") as f:
    cbt = json.load(f)

cbt_by_id = {q["id"]: q for q in cbt}

print("Checking GATE_2014_Q4 in CBT:")
if "GATE_2014_Q4" in cbt_by_id:
    q = cbt_by_id["GATE_2014_Q4"]
    print(f"  type: {q.get('type')}, answer: {q.get('answer')}, options: {len(q.get('options', []))}")

print("Checking GATE_2020_Q11 in CBT:")
if "GATE_2020_Q11" in cbt_by_id:
    q = cbt_by_id["GATE_2020_Q11"]
    print(f"  type: {q.get('type')}, answer: {q.get('answer')}, options: {len(q.get('options', []))}")

# Check overall type mismatch between Master and CBT
with open("02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv", "r", encoding="utf-8") as f:
    import csv
    master = list(csv.DictReader(f))

type_mismatches = []
for r in master:
    qid = r["question_id"]
    if qid in cbt_by_id:
        c_type = cbt_by_id[qid].get("type")
        m_type = r.get("question_type")
        if c_type != m_type:
            type_mismatches.append((qid, m_type, c_type))

print(f"\nTotal type mismatches between Master and CBT: {len(type_mismatches)}")
if type_mismatches:
    print("Sample type mismatches:", type_mismatches[:10])

