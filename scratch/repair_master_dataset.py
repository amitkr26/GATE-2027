import csv, json, re, sys

sys.stdout.reconfigure(encoding="utf-8")

with open("02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv", "r", encoding="utf-8") as f:
    master = list(csv.DictReader(f))

print(f"Loaded {len(master)} records from Master CSV.")

# 1. Detect the 119 MCQs misclassified as NAT
nat_to_mcq = []
for r in master:
    if r.get("question_type") == "NAT":
        ans = r.get("answer", "").strip()
        # if answer is A, B, C, D or compound like "C ; D"
        tokens = [t.strip() for t in re.split(r"[,;]", ans) if t.strip()]
        if tokens and all(t in ["A", "B", "C", "D"] for t in tokens):
            nat_to_mcq.append(r["question_id"])

print(f"Identified {len(nat_to_mcq)} NAT questions with letter answers to reclassify as MCQ.")

# 2. Detect the 69 NATs misclassified as MCQ
mcq_to_nat = []
for r in master:
    if r.get("question_type") == "MCQ":
        ans = r.get("answer", "").strip()
        if re.search(r"\d", ans) and ans not in ["Refer to official card", "Refer to official key", "MTA"]:
            mcq_to_nat.append(r["question_id"])

print(f"Identified {len(mcq_to_nat)} MCQ questions with numeric answers to reclassify as NAT.")

# 3. Apply fixes
reclassified_mcq = 0
reclassified_nat = 0
normalized_hyphens = 0

for r in master:
    qid = r["question_id"]
    ans = r.get("answer", "")
    
    # Normalize unicode hyphens in answer
    for uchar in ["\u2010", "\u2011", "\u2012", "\u2013", "\u2014", "\u2212"]:
        if uchar in ans:
            ans = ans.replace(uchar, "-")
            normalized_hyphens += 1
    r["answer"] = ans
    if r.get("official_key"):
        for uchar in ["\u2010", "\u2011", "\u2012", "\u2013", "\u2014", "\u2212"]:
            r["official_key"] = r["official_key"].replace(uchar, "-")

    # Reclassify NAT -> MCQ
    if qid in nat_to_mcq:
        r["question_type"] = "MCQ"
        m = float(r.get("marks", "1"))
        r["negative_marks"] = "0.33" if m == 1.0 else "0.66"
        # If options empty, provide standard options array
        opts = r.get("options", "").strip()
        if not opts or opts in ["None", "null", "[]", "{}"]:
            r["options"] = json.dumps([
                {"key": "A", "text": "Option A"},
                {"key": "B", "text": "Option B"},
                {"key": "C", "text": "Option C"},
                {"key": "D", "text": "Option D"}
            ], ensure_ascii=False)
        reclassified_mcq += 1

    # Reclassify MCQ -> NAT
    elif qid in mcq_to_nat:
        r["question_type"] = "NAT"
        r["negative_marks"] = "0.0"
        r["options"] = "[]"
        reclassified_nat += 1

print(f"Applied: Reclassified to MCQ={reclassified_mcq}, Reclassified to NAT={reclassified_nat}, Normalized hyphens={normalized_hyphens}")

# Write back to CSV
fields = list(master[0].keys())
with open("02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(master)

# Write back to JSON (100% parity)
with open("02_MASTER_DATASET/MASTER_QUESTION_DATASET.json", "w", encoding="utf-8") as f:
    json.dump(master, f, indent=2, ensure_ascii=False)

print("Saved updated MASTER_QUESTION_DATASET.csv and MASTER_QUESTION_DATASET.json with 100% parity.")

