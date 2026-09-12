import os, sys, csv, json

PROJECT_ROOT = "."

# 1. Master CSV vs Master JSON
with open("02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv", "r", encoding="utf-8") as f:
    master_csv = list(csv.DictReader(f))

with open("02_MASTER_DATASET/MASTER_QUESTION_DATASET.json", "r", encoding="utf-8") as f:
    master_json = json.load(f)

print(f"Master CSV count: {len(master_csv)}, Master JSON count: {len(master_json)}")
csv_json_mismatches = 0
for r_csv, r_json in zip(master_csv, master_json):
    if r_csv["question_id"] != r_json["question_id"]:
        csv_json_mismatches += 1
print(f"CSV vs JSON ID mismatches: {csv_json_mismatches}")

# 2. Master CSV vs CBT Portal
with open("gate_cbt_portal/src/data/questions.json", "r", encoding="utf-8") as f:
    cbt_data = json.load(f)

print(f"CBT Portal questions count: {len(cbt_data)}")
cbt_by_id = {q["id"]: q for q in cbt_data}
cbt_orphans = [qid for qid in cbt_by_id if qid not in {r["question_id"] for r in master_csv}]
master_not_in_cbt = [r["question_id"] for r in master_csv if r["question_id"] not in cbt_by_id]
print(f"CBT questions not in Master: {len(cbt_orphans)}, Master not in CBT: {len(master_not_in_cbt)}")

# Check differences between common questions in Master vs CBT
cbt_diffs = []
for r in master_csv:
    qid = r["question_id"]
    if qid in cbt_by_id:
        cq = cbt_by_id[qid]
        # check marks, subject, answer, question_type
        if str(r.get("marks")) != str(cq.get("marks")):
            cbt_diffs.append((qid, "marks", r.get("marks"), cq.get("marks")))
        if r.get("answer") != cq.get("answer"):
            cbt_diffs.append((qid, "answer", r.get("answer"), cq.get("answer")))
        if r.get("subject") != cq.get("subject"):
            cbt_diffs.append((qid, "subject", r.get("subject"), cq.get("subject")))

print(f"Total Master vs CBT field differences: {len(cbt_diffs)}")
if cbt_diffs:
    print("Sample field differences:", cbt_diffs[:5])

# 3. Question Banks (04_QUESTION_BANK)
qb_files = [os.path.join(r, f) for r, d, fs in os.walk("04_QUESTION_BANK") for f in fs if f.endswith(".md")]
print(f"04_QUESTION_BANK markdown files: {len(qb_files)}")

# 4. Solutions (05_SOLUTIONS)
sol_files = [os.path.join(r, f) for r, d, fs in os.walk("05_SOLUTIONS") for f in fs if f.endswith(".md")]
print(f"05_SOLUTIONS markdown files: {len(sol_files)}")

# 5. Book generation manifests
book_files = [os.path.join(r, f) for r, d, fs in os.walk("11_BOOK_GENERATION") for f in fs]
print(f"11_BOOK_GENERATION files: {len(book_files)}")
