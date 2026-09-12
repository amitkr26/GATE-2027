import csv, json, re, os, sys
import pymupdf as fitz

sys.stdout.reconfigure(encoding="utf-8")

with open("02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv", "r", encoding="utf-8") as f:
    master = list(csv.DictReader(f))
master_by_id = {r["question_id"]: r for r in master}

with open("gate_cbt_portal/src/data/questions.json", "r", encoding="utf-8") as f:
    cbt = json.load(f)
cbt_by_id = {q["id"]: q for q in cbt}

# Select 80 questions (20 per era, 4 per year)
eras = {
    "2007-2011": ["2007", "2008", "2009", "2010", "2011"],
    "2012-2016": ["2012", "2013", "2014", "2015", "2016"],
    "2017-2021": ["2017", "2018", "2019", "2020", "2021"],
    "2022-2026": ["2022", "2023", "2024", "2025", "2026"]
}

sample_qids = []
for era_name, years in eras.items():
    for yr in years:
        candidates = [r for r in master if r["year"] == yr and r.get("visual_required") in ["True", "true", "1", True]]
        # Prefer 2-mark questions
        candidates_2m = [r for r in candidates if r.get("marks") == "2"]
        chosen = candidates_2m[:4] if len(candidates_2m) >= 4 else (candidates_2m + candidates)[:4]
        for c in chosen:
            sample_qids.append(c["question_id"])

print(f"Total sampled questions: {len(sample_qids)}")

# Load all solutions text once
sol_texts = {}
sol_dir = "05_SOLUTIONS/SUBJECTWISE_SOLUTIONS"
for f in os.listdir(sol_dir):
    if f.endswith(".md"):
        with open(os.path.join(sol_dir, f), "r", encoding="utf-8", errors="ignore") as file_in:
            t = file_in.read()
        parts = t.split("### GATE_")
        for p in parts[1:]:
            header = p.split("\n")[0].strip()
            m_qid = re.match(r"(20\d{2}_(?:S\d+_)?Q\d+)", header)
            if m_qid:
                qid = "GATE_" + m_qid.group(1)
                sol_texts[qid] = p[:500]

# Load Question Bank text
qb_texts = {}
qb_dir = "04_QUESTION_BANK/YEARWISE"
for f in os.listdir(qb_dir):
    if f.endswith(".md"):
        with open(os.path.join(qb_dir, f), "r", encoding="utf-8", errors="ignore") as file_in:
            t = file_in.read()
        # Find Question blocks
        blocks = re.split(r"(?=###\s*Question\s*\d+)", t)
        m_yr = re.search(r"GATE_(20\d{2})", f)
        yr = m_yr.group(1) if m_yr else "2000"
        for b in blocks[1:]:
            m_qn = re.search(r"###\s*Question\s*(\d+)", b)
            if m_qn:
                qid = f"GATE_{yr}_Q{m_qn.group(1)}"
                qb_texts[qid] = b[:500]

# Now perform 5-way trace for all 80 questions
verification_records = []
discrepancies_count = 0

for qid in sample_qids:
    r = master_by_id[qid]
    yr = r["year"]
    qnum = r["question_number"]
    m_sub = r.get("subject", "")
    m_topic = r.get("topic", "")
    m_marks = r.get("marks", "")
    m_type = r.get("question_type", "")
    m_ans = r.get("answer", "")
    m_img = r.get("image_path", "")
    m_text = r.get("question_text", "")
    
    # CBT data
    in_cbt = qid in cbt_by_id
    cq = cbt_by_id.get(qid, {})
    c_ans = cq.get("answer", "N/A")
    c_type = cq.get("type", "N/A")
    c_img = cq.get("image", "N/A")
    
    # QB data
    in_qb = qid in qb_texts
    qb_snippet = qb_texts.get(qid, "NOT_IN_QB")
    
    # Solution data
    in_sol = qid in sol_texts
    sol_snippet = sol_texts.get(qid, "NOT_IN_SOL")
    
    # PDF Source Check
    src_file = r.get("source_file", "")
    pdf_exists = os.path.exists(src_file) if src_file else False
    
    # Identify discrepancies
    issues = []
    if m_ans in ["Refer to official card", "Refer to official key"]:
        issues.append("MASTER_PLACEHOLDER_ANSWER")
    if "Official Scanned Paper" in m_text:
        issues.append("MASTER_PLACEHOLDER_TEXT")
    if not in_cbt:
        issues.append("MISSING_IN_CBT")
    elif c_ans != m_ans and m_ans not in ["Refer to official card", "Refer to official key"]:
        issues.append(f"CBT_ANS_MISMATCH(M={m_ans},C={c_ans})")
    if m_type == "NAT" and m_ans in ["A", "B", "C", "D"]:
        issues.append("TYPE_INVERSION_NAT_HAS_LETTER_ANS")
    if m_type == "MCQ" and re.search(r"\d", m_ans) and m_ans not in ["Refer to official card", "Refer to official key"]:
        issues.append("TYPE_INVERSION_MCQ_HAS_NUMERIC_ANS")
    if not in_sol:
        issues.append("NO_DETAILED_SOLUTION_IN_SUBJECTWISE")
        
    status = "VERIFIED_CLEAN" if len(issues) == 0 else "DISCREPANCY_FOUND"
    if status == "DISCREPANCY_FOUND":
        discrepancies_count += 1
        
    verification_records.append({
        "question_id": qid,
        "year": yr,
        "qnum": qnum,
        "subject": m_sub,
        "topic": m_topic,
        "marks": m_marks,
        "type": m_type,
        "master_answer": m_ans,
        "cbt_answer": c_ans,
        "has_cbt_image": "YES" if c_img != "N/A" and c_img else "NO",
        "has_qb": "YES" if in_qb else "NO",
        "has_solution": "YES" if in_sol else "NO",
        "pdf_source_exists": "YES" if pdf_exists else "NO",
        "status": status,
        "discrepancies": "; ".join(issues) if issues else "None"
    })

print(f"Sampling verification complete: {len(verification_records)} sampled, {discrepancies_count} with discrepancies.")

# Write SOURCE_VERIFICATION_SAMPLE_80.csv
fields = ["question_id", "year", "qnum", "subject", "topic", "marks", "type", "master_answer", "cbt_answer", 
          "has_cbt_image", "has_qb", "has_solution", "pdf_source_exists", "status", "discrepancies"]
with open("13_PROJECT_MASTER_AUDIT/SOURCE_VERIFICATION_SAMPLE_80.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(verification_records)

print("Generated SOURCE_VERIFICATION_SAMPLE_80.csv successfully.")

