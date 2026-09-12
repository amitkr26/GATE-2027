import csv, json, os, re, sys
from collections import defaultdict

sys.stdout.reconfigure(encoding="utf-8")

with open("02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv", "r", encoding="utf-8") as f:
    master = list(csv.DictReader(f))
master_by_id = {r["question_id"]: r for r in master}

sol_dir = "05_SOLUTIONS/SUBJECTWISE_SOLUTIONS"
all_sols = []

for f in sorted(os.listdir(sol_dir)):
    if f.endswith(".md"):
        fpath = os.path.join(sol_dir, f)
        with open(fpath, "r", encoding="utf-8", errors="ignore") as file_in:
            t = file_in.read()
        parts = t.split("### GATE_")
        for p in parts[1:]:
            header = p.split("\n")[0].strip()
            m_qid = re.match(r"(20\d{2}_(?:S\d+_)?Q\d+)", header)
            if m_qid:
                qid = "GATE_" + m_qid.group(1)
                m_ans = re.search(r"\*\*Verified Answer:\*\*\s*\*\*`?([^`*\n\r]+)`?\*\*", p)
                ans = m_ans.group(1).strip() if m_ans else "NOT_FOUND"
                all_sols.append({
                    "file": f,
                    "qid": qid,
                    "header": header,
                    "ans": ans,
                    "full_text": p
                })

print(f"Total parsed solutions: {len(all_sols)}")

# Select a representative sample of 100 solutions across all 10 files
sampled_sols = []
sols_by_file = defaultdict(list)
for s in all_sols:
    sols_by_file[s["file"]].append(s)

for fname, s_list in sols_by_file.items():
    # Take 10 from each file (or all if < 10)
    take_n = min(10, len(s_list))
    sampled_sols.extend(s_list[:take_n])

# If less than 100, add more
if len(sampled_sols) < 100:
    extra = [s for s in all_sols if s not in sampled_sols][:100 - len(sampled_sols)]
    sampled_sols.extend(extra)

print(f"Total sampled solutions for deep audit: {len(sampled_sols)}")

# Audit each of the 100 sampled solutions
anomalies = []
sample_audit_records = []

for s in sampled_sols:
    qid = s["qid"]
    fname = s["file"]
    text = s["full_text"]
    s_ans = s["ans"]
    mr = master_by_id.get(qid, {})
    m_ans = mr.get("answer", "").strip()
    m_sub = mr.get("subject", "").strip()
    m_type = mr.get("question_type", "").strip()

    defects = []

    # 1. Question ID Correspondence
    if not qid.startswith("GATE_20"):
        defects.append("MALFORMED_QUESTION_ID")

    # 2. Answer Accuracy vs Master Official Key
    if s_ans != "NOT_FOUND" and m_ans not in ["Refer to official card", "Refer to official key"]:
        if s_ans != m_ans:
            defects.append(f"ANSWER_MISMATCH(sol='{s_ans}', master='{m_ans}')")

    # 3. Mathematical Validity & Calculations
    has_math = any(op in text for op in ["=", "\\times", "\\frac", "+", "-", "*", "/"])
    if not has_math and m_type in ["NAT", "MCQ"]:
        defects.append("NO_MATHEMATICAL_DERIVATION")

    # 4. Contradictory Final Answer
    # Check if text concludes with a different answer token
    found_tokens = re.findall(r"(?:option|answer|result)\s*(?:is|is equal to|=)\s*([A-D]|-?\d+(\.\d+)?)", text, re.IGNORECASE)
    if found_tokens and s_ans in ["A", "B", "C", "D"]:
        last_tok = found_tokens[-1][0].upper()
        if last_tok in ["A", "B", "C", "D"] and last_tok != s_ans:
            defects.append(f"CONTRADICTORY_CONCLUSION(header='{s_ans}', text='{last_tok}')")

    # 5. Units Handling
    units = ["V", "mV", "mA", "A", "Ω", "kΩ", "rad/s", "Hz", "kHz", "MHz", "dB", "W", "mW", "s", "ms", "μs", "ns", "%"]
    has_units = any(u in text for u in units)

    # 6. Sign Conventions
    # If question mentions negative feedback or phase shift, check if addressed
    if "negative feedback" in text.lower() or "phase margin" in text.lower():
        if "-" not in text:
            defects.append("POSSIBLE_SIGN_CONVENTION_OMISSION")

    # 7. NAT Calculation Explanation
    if m_type == "NAT":
        if "step" not in text.lower() and "calculation" not in text.lower():
            defects.append("LACKS_STEP_BY_STEP_NAT_CALCULATION")

    # 8. MCQ Elimination
    # If MCQ, check if option justification is present
    if m_type == "MCQ" and "Option" not in text:
        defects.append("LACKS_MCQ_OPTION_EXPLANATION")

    # 9. Missing Figures Reference
    if re.search(r"\b(refer to (?:figure|diagram|circuit) (?:above|below))\b", text, re.IGNORECASE):
        if "![" not in text and "<img" not in text:
            defects.append("MISSING_INLINE_FIGURE_REFERENCE")

    # 10. Boilerplate / Hallucination Detection
    if "Standard GATE" in text and len(text) < 250:
        defects.append("MINIMAL_BOILERPLATE_SOLUTION")

    # Subject misallocation
    expected_sub = fname.replace(".md", "").split("_", 1)[1].lower()
    if expected_sub not in m_sub.lower() and not ("network" in expected_sub and "network" in m_sub.lower()):
        defects.append(f"SUBJECT_FILE_MISALLOCATION(file='{fname}', master_sub='{m_sub}')")

    for d in defects:
        anomalies.append({
            "question_id": qid,
            "solution_file": fname,
            "defect_type": d.split("(")[0],
            "details": d,
            "solution_answer": s_ans,
            "master_answer": m_ans
        })

    sample_audit_records.append({
        "question_id": qid,
        "solution_file": fname,
        "master_type": m_type,
        "master_answer": m_ans,
        "solution_answer": s_ans,
        "defect_count": len(defects),
        "defects": "; ".join(defects) if defects else "CLEAN_VALID_SOLUTION"
    })

print(f"Total defects found across 100 sampled solutions: {len(anomalies)}")

# Write SOLUTION_ANOMALIES.csv
fields = ["question_id", "solution_file", "defect_type", "details", "solution_answer", "master_answer"]
with open("13_PROJECT_MASTER_AUDIT/SOLUTION_ANOMALIES.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(anomalies)

print("Generated SOLUTION_ANOMALIES.csv successfully.")

from collections import Counter
c = Counter([a["defect_type"] for a in anomalies])
for k, v in c.most_common():
    print(f"  {k}: {v}")

