import csv

with open("14_QA/answer_key_evidence_audit.csv", "r", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

print(f"Total rows in 14_QA/answer_key_evidence_audit.csv: {len(rows)}")
print("Header:", list(rows[0].keys()) if rows else [])
print("Sample row 0:", rows[0] if rows else None)

by_yr = {}
for r in rows:
    yr = r.get("year") or r.get("question_id", "").split("_")[1]
    by_yr[yr] = by_yr.get(yr, 0) + 1
print("Counts by year:", sorted(by_yr.items()))

