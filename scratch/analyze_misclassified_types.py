import csv, sys, re

sys.stdout.reconfigure(encoding="utf-8")

with open("02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv", "r", encoding="utf-8") as f:
    master = list(csv.DictReader(f))

# 1. MCQ with numeric answer
mcq_numeric = []
for r in master:
    if r.get("question_type") == "MCQ":
        ans = r.get("answer", "").strip()
        if re.search(r"\d", ans) and ans not in ["Refer to official card", "Refer to official key", "MTA"]:
            mcq_numeric.append((r["question_id"], r["year"], r["question_number"], ans, r["options"][:50]))

print(f"MCQ with numeric answer (misclassified NAT): {len(mcq_numeric)}")
print("Sample:", mcq_numeric[:5])

# 2. NAT with letter answer
nat_letter = []
for r in master:
    if r.get("question_type") == "NAT":
        ans = r.get("answer", "").strip()
        if ans in ["A", "B", "C", "D"] or ";" in ans and any(c in ans for c in "ABCD"):
            nat_letter.append((r["question_id"], r["year"], r["question_number"], ans))

print(f"\nNAT with letter answer (misclassified MCQ): {len(nat_letter)}")
print("Sample:", nat_letter[:5])

# 3. Unicode minus signs in answers
unicode_minus = []
for r in master:
    ans = r.get("answer", "")
    for uchar in ["\u2010", "\u2011", "\u2012", "\u2013", "\u2014", "\u2212"]:
        if uchar in ans:
            unicode_minus.append((r["question_id"], ans, repr(uchar)))
            break

print(f"\nAnswers with Unicode minus/dash characters: {len(unicode_minus)}")
print("Sample:", unicode_minus[:5])

