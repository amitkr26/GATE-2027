import csv, json, sys

# Set output encoding to utf-8
sys.stdout.reconfigure(encoding="utf-8")

with open("02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv", "r", encoding="utf-8") as f:
    master = list(csv.DictReader(f))

# Analyze answer values
answer_counts = {}
for r in master:
    ans = r.get("answer", "")
    answer_counts[ans] = answer_counts.get(ans, 0) + 1

print("Top 20 answer values:")
for a, c in sorted(answer_counts.items(), key=lambda x: x[1], reverse=True)[:20]:
    print(f"  {repr(a)}: {c}")

# Check how many have "Refer to official card"
refer_card = [r for r in master if "Refer to official card" in r.get("answer", "")]
print(f"\nTotal with 'Refer to official card' as answer: {len(refer_card)}")
by_yr = {}
for r in refer_card:
    yr = r.get("year", "Unknown")
    by_yr[yr] = by_yr.get(yr, 0) + 1
print("Refer to official card by year:", sorted(by_yr.items()))

# Check question_text patterns
placeholder_text = [r for r in master if "Official Scanned Paper" in r.get("question_text", "")]
print(f"\nTotal with 'Official Scanned Paper' in question_text: {len(placeholder_text)}")
by_yr_text = {}
for r in placeholder_text:
    yr = r.get("year", "Unknown")
    by_yr_text[yr] = by_yr_text.get(yr, 0) + 1
print("Placeholder question text by year:", sorted(by_yr_text.items()))

# Check options: how many have [{"key": "A", "text": "Option A"}...]
placeholder_opts = [r for r in master if '"Option A"' in r.get("options", "") or "'Option A'" in r.get("options", "")]
print(f"\nTotal with placeholder Option A in options: {len(placeholder_opts)}")
by_yr_opts = {}
for r in placeholder_opts:
    yr = r.get("year", "Unknown")
    by_yr_opts[yr] = by_yr_opts.get(yr, 0) + 1
print("Placeholder options by year:", sorted(by_yr_opts.items()))

