import csv, re

with open("02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv", "r", encoding="utf-8") as f:
    master = list(csv.DictReader(f))

mcq_num = 0
nat_let = 0
for r in master:
    qtype = r.get("question_type")
    ans = r.get("answer", "").strip()
    if qtype == "MCQ" and re.search(r"\d", ans) and ans not in ["Refer to official card", "Refer to official key", "MTA"]:
        mcq_num += 1
    if qtype == "NAT" and ans in ["A", "B", "C", "D"]:
        nat_let += 1

print(f"Remaining MCQs with numeric answer: {mcq_num}")
print(f"Remaining NATs with letter answer: {nat_let}")

