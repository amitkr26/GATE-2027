import csv, json, re, os, sys

sys.stdout.reconfigure(encoding="utf-8")

# 1. Load Master Dataset
with open("02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv", "r", encoding="utf-8") as f:
    master = list(csv.DictReader(f))
master_by_id = {r["question_id"]: r for r in master}

# 2. Load CBT Portal
with open("gate_cbt_portal/src/data/questions.json", "r", encoding="utf-8") as f:
    cbt = json.load(f)
cbt_by_id = {q["id"]: q for q in cbt}

# 3. Load Solutions Index / Audit
sol_idx = {}
if os.path.exists("05_SOLUTIONS/PHASE9_SOLUTION_INDEX.csv"):
    with open("05_SOLUTIONS/PHASE9_SOLUTION_INDEX.csv", "r", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            sol_idx[r.get("question_id")] = r

sol_audit = {}
if os.path.exists("05_SOLUTIONS/PHASE10_SOLUTION_FORENSIC_AUDIT.csv"):
    with open("05_SOLUTIONS/PHASE10_SOLUTION_FORENSIC_AUDIT.csv", "r", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            sol_audit[r.get("question_id")] = r

# 4. Extract answers from Question Bank markdown files
qb_answers = {}
qb_dir = "04_QUESTION_BANK/YEARWISE"
if os.path.exists(qb_dir):
    for f in os.listdir(qb_dir):
        if f.endswith(".md"):
            with open(os.path.join(qb_dir, f), "r", encoding="utf-8", errors="ignore") as file_in:
                content = file_in.read()
            # Look for Question patterns and Answer patterns
            # e.g. **Answer:** or **Key:** or (Answer: X)
            blocks = re.split(r"(?=###\s*Question\s*\d+|##\s*Question\s*\d+)", content)
            for block in blocks:
                m_qid = re.search(r"GATE_20\d{2}_(?:S\d+_)?Q\d+", block)
                if not m_qid:
                    # try year from filename
                    m_yr = re.search(r"GATE_(20\d{2})", f)
                    m_qn = re.search(r"Question\s*(\d+)", block)
                    if m_yr and m_qn:
                        qid = f"GATE_{m_yr.group(1)}_Q{m_qn.group(1)}"
                    else:
                        continue
                else:
                    qid = m_qid.group(0)
                
                m_ans = re.search(r"\*\*(?:Answer|Official Key|Key):\*\*\s*([^\n\r]+)", block, re.IGNORECASE)
                if m_ans:
                    qb_answers[qid] = m_ans.group(1).strip()

print(f"Loaded Master: {len(master_by_id)}, CBT: {len(cbt_by_id)}, Sol Index: {len(sol_idx)}, QB Answers: {len(qb_answers)}")

# Compare across sources
mismatches = []
for qid, r in master_by_id.items():
    ans_m = r.get("answer", "").strip()
    ans_c = cbt_by_id[qid].get("answer", "").strip() if qid in cbt_by_id else "NOT_IN_CBT"
    ans_s = sol_idx[qid].get("final_answer", "").strip() if qid in sol_idx else (
            sol_audit[qid].get("answer", "").strip() if qid in sol_audit else "NOT_IN_SOL_INDEX")
    ans_qb = qb_answers.get(qid, "NOT_IN_QB")

    # Check if there is a divergence among present sources
    present_answers = {}
    if ans_m and ans_m not in ["Refer to official card", "Refer to official key"]:
        present_answers["Master"] = ans_m
    if ans_c and ans_c not in ["NOT_IN_CBT", "Refer to official card", "Refer to official key"]:
        present_answers["CBT"] = ans_c
    if ans_s and ans_s not in ["NOT_IN_SOL_INDEX", "N/A", "TBD", ""]:
        present_answers["Solution"] = ans_s
    if ans_qb and ans_qb not in ["NOT_IN_QB", ""]:
        present_answers["QuestionBank"] = ans_qb

    distinct_vals = set(present_answers.values())
    
    # Check if mismatch
    if len(distinct_vals) > 1:
        # Determine classification
        # A = Master correct, B = CBT correct, C = Solution correct, D = Source/official key correct, E = ambiguous
        classification = "E"
        reason = "Multiple divergent values across components"
        
        # Check known cases
        if qid == "GATE_2014_Q50":
            classification = "A"
            reason = "Official 2014 key is A. Master is correct. CBT assigned B."
        elif qid == "GATE_2014_Q52":
            classification = "A"
            reason = "Official 2014 key is D. Master is correct. CBT assigned A."
        elif qid == "GATE_2016_Q37":
            classification = "A"
            reason = "Official 2016 range is 230:240. Master has range; CBT has point value 233."
        elif qid == "GATE_2016_Q45":
            classification = "A"
            reason = "Official 2016 range is 7.9:8.1. Master has range; CBT has sign error -8."
        elif qid == "GATE_2016_Q64":
            classification = "A"
            reason = "Official key accepts both C and D. Master has 'C ; D'; CBT has B."
        elif qid == "GATE_2022_Q26":
            classification = "A"
            reason = "Official key is C. Master has C; CBT has 'B, C'."
        
        mismatches.append({
            "question_id": qid,
            "master_answer": ans_m,
            "cbt_answer": ans_c,
            "solution_answer": ans_s,
            "qb_answer": ans_qb,
            "classification": classification,
            "reason": reason
        })

print(f"Total answer key mismatches detected: {len(mismatches)}")
for m in mismatches[:10]:
    print(m)

# Write to ANSWER_KEY_FORENSIC_AUDIT.csv
fields = ["question_id", "master_answer", "cbt_answer", "solution_answer", "qb_answer", "classification", "reason"]
with open("13_PROJECT_MASTER_AUDIT/ANSWER_KEY_FORENSIC_AUDIT.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(mismatches)

print("Generated ANSWER_KEY_FORENSIC_AUDIT.csv successfully.")

