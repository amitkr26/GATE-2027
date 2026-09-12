import os, sys, re, csv

sys.stdout.reconfigure(encoding="utf-8")

with open("02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv", "r", encoding="utf-8") as f:
    master = list(csv.DictReader(f))
master_by_id = {r["question_id"]: r for r in master}

sol_dir = "05_SOLUTIONS/SUBJECTWISE_SOLUTIONS"
sol_questions = []

for f in sorted(os.listdir(sol_dir)):
    if f.endswith(".md"):
        fpath = os.path.join(sol_dir, f)
        with open(fpath, "r", encoding="utf-8", errors="ignore") as file_in:
            text = file_in.read()
        parts = text.split("### GATE_")
        for p in parts[1:]:
            header = p.split("\n")[0].strip()
            m_qid = re.match(r"(20\d{2}_(?:S\d+_)?Q\d+)", header)
            if m_qid:
                raw_id = "GATE_" + m_qid.group(1)
                # extract verified answer
                m_ans = re.search(r"\*\*Verified Answer:\*\*\s*\*\*`?([^`*\n\r]+)`?\*\*", p)
                ans = m_ans.group(1).strip() if m_ans else "NOT_FOUND"
                
                # extract step notes
                has_steps = "Step-by-Step Derivation" in p or "Core Principle" in p
                has_calc = "Mathematical Derivation" in p or "Calculation" in p or "=" in p
                
                sol_questions.append({
                    "solution_file": f,
                    "question_id": raw_id,
                    "header_info": header,
                    "solution_answer": ans,
                    "has_steps": has_steps,
                    "has_calc": has_calc,
                    "raw_text": p[:600]
                })

print(f"Total solution blocks parsed: {len(sol_questions)}")

# Check parity with master dataset
mismatches = []
subject_mismatches = []
missing_in_master = []

for sq in sol_questions:
    qid = sq["question_id"]
    if qid not in master_by_id:
        missing_in_master.append(qid)
        continue
    mr = master_by_id[qid]
    m_ans = mr.get("answer", "").strip()
    m_sub = mr.get("subject", "").strip()
    s_ans = sq["solution_answer"]
    
    # Check answer mismatch
    if s_ans != "NOT_FOUND" and m_ans not in ["Refer to official card", "Refer to official key"]:
        if s_ans != m_ans:
            mismatches.append((qid, sq["solution_file"], m_ans, s_ans))
            
    # Check subject assignment vs file
    # e.g. 01_GENERAL_APTITUDE_SOLUTIONS.md should contain General_Aptitude
    expected_sub_prefix = sq["solution_file"].replace(".md", "").split("_", 1)[1].lower()
    if expected_sub_prefix not in m_sub.lower() and not ("network" in expected_sub_prefix and "network" in m_sub.lower()):
        subject_mismatches.append((qid, sq["solution_file"], m_sub))

print(f"Solutions for questions not in Master: {len(missing_in_master)}")
print(f"Answer mismatches between Solution and Master: {len(mismatches)}")
if mismatches:
    print("Sample answer mismatches:", mismatches[:10])

print(f"Subject misallocations in solution files: {len(subject_mismatches)}")
if subject_mismatches:
    print("Sample subject misallocations:", subject_mismatches[:10])

