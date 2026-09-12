import json, csv

with open("02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv", "r", encoding="utf-8") as f:
    master = list(csv.DictReader(f))

with open("gate_cbt_portal/src/data/questions.json", "r", encoding="utf-8") as f:
    cbt = json.load(f)

cbt_by_id = {q["id"]: q for q in cbt}

diff_counts = {}
sample_diffs = {}

for r in master:
    qid = r["question_id"]
    if qid in cbt_by_id:
        cq = cbt_by_id[qid]
        # Check fields:
        # subject
        s_m = r.get("subject", "").strip()
        s_c = cq.get("subject", "").strip()
        if s_m != s_c:
            diff_counts["subject"] = diff_counts.get("subject", 0) + 1
            if "subject" not in sample_diffs:
                sample_diffs["subject"] = (qid, s_m, s_c)
        
        # marks
        m_m = str(r.get("marks", "")).strip()
        m_c = str(cq.get("marks", "")).strip()
        if m_m != m_c:
            diff_counts["marks"] = diff_counts.get("marks", 0) + 1
            if "marks" not in sample_diffs:
                sample_diffs["marks"] = (qid, m_m, m_c)
        
        # answer / official_answer / key
        a_m = r.get("official_key", "").strip() or r.get("answer", "").strip()
        a_c = str(cq.get("answer", "")).strip()
        if a_m != a_c:
            diff_counts["answer"] = diff_counts.get("answer", 0) + 1
            if len(sample_diffs.get("answer", [])) < 5:
                if "answer" not in sample_diffs:
                    sample_diffs["answer"] = []
                sample_diffs["answer"].append((qid, a_m, a_c))

        # question_type
        qt_m = r.get("question_type", "").strip()
        qt_c = cq.get("type", "").strip()
        if qt_m != qt_c:
            diff_counts["type"] = diff_counts.get("type", 0) + 1
            if "type" not in sample_diffs:
                sample_diffs["type"] = (qid, qt_m, qt_c)

print("Diff counts by field:", diff_counts)
print("Sample diffs:")
for k, v in sample_diffs.items():
    print(f"  {k}: {v}")

