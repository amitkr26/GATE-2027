import csv

with open("02_MASTER_DATASET/MASTER_VERIFIED_ANSWER_KEY.csv", "r", encoding="utf-8") as f:
    key_rows = list(csv.DictReader(f))

print(f"Total rows in MASTER_VERIFIED_ANSWER_KEY.csv: {len(key_rows)}")
print("Header:", list(key_rows[0].keys()) if key_rows else [])
print("Sample row 0:", key_rows[0] if key_rows else None)

# check 2007-2011 coverage
by_yr = {}
for r in key_rows:
    yr = r.get("year") or r.get("question_id", "").split("_")[1]
    by_yr[yr] = by_yr.get(yr, 0) + 1
print("Key counts by year:", sorted(by_yr.items()))

# check sample 2007 answers
s07 = [r for r in key_rows if "2007" in r.get("question_id", "")]
print("Sample 2007 keys:", s07[:5])

