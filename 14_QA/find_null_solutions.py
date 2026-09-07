import csv

v7_path = "02_MASTER_DATASET/MASTER_QUESTION_DATASET_V7_FORENSIC.csv"
null_questions = []

with open(v7_path, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        sol = row.get("solution", "")
        if "to obtain NULL" in sol or "NULL" in sol:
            null_questions.append((row["question_id"], row["year"], row["question_number"], row["subject"], row["answer"], sol[:120]))

print(f"Total questions in V7 dataset with NULL in solution: {len(null_questions)}")
for q in null_questions[:10]:
    print(f"  {q[0]} ({q[1]} Q{q[2]} - {q[3]}): Ans='{q[4]}' | Sol='{q[5]}...'")
