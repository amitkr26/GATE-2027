import csv, sys

sys.stdout.reconfigure(encoding="utf-8")

with open("13_PROJECT_MASTER_AUDIT/PHASE2_DATASET_ANOMALIES.csv", "r", encoding="utf-8") as f:
    anomalies = list(csv.DictReader(f))

invalid_mcq = [a for a in anomalies if a["check_name"] == "INVALID_MCQ_ANSWER"]
print(f"Total INVALID_MCQ_ANSWER: {len(invalid_mcq)}")
print("Sample INVALID_MCQ_ANSWER:")
for a in invalid_mcq[:15]:
    print(f"  {a['question_id']}: current='{a['current_value']}' | notes='{a['notes']}'")

nat_syntax = [a for a in anomalies if a["check_name"] == "NAT_ANSWER_SYNTAX"]
print(f"\nTotal NAT_ANSWER_SYNTAX: {len(nat_syntax)}")
print("Sample NAT_ANSWER_SYNTAX:")
for a in nat_syntax[:15]:
    print(f"  {a['question_id']}: current='{a['current_value']}' | notes='{a['notes']}'")

