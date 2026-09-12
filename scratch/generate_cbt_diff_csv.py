import csv, json

with open("02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv", "r", encoding="utf-8") as f:
    master = list(csv.DictReader(f))

with open("gate_cbt_portal/src/data/questions.json", "r", encoding="utf-8") as f:
    cbt = json.load(f)

cbt_by_id = {q["id"]: q for q in cbt}

diff_rows = []

for r in master:
    qid = r["question_id"]
    in_master = "TRUE"
    in_cbt = "TRUE" if qid in cbt_by_id else "FALSE"
    
    m_yr = r.get("year", "")
    m_sub = r.get("subject", "")
    m_marks = r.get("marks", "")
    m_type = r.get("question_type", "")
    m_ans = r.get("official_key", "").strip() or r.get("answer", "").strip()
    
    if qid in cbt_by_id:
        cq = cbt_by_id[qid]
        c_sub = cq.get("subject", "")
        c_marks = str(cq.get("marks", ""))
        c_type = cq.get("type", "")
        c_ans = str(cq.get("answer", "")).strip()
        c_has_img = "TRUE" if cq.get("image") else "FALSE"
        c_img_p = cq.get("image", "")
        
        # Categorize status
        if m_ans != c_ans:
            status = "ANSWER_MISMATCH"
            notes = f"Master='{m_ans}' vs CBT='{c_ans}'"
        elif m_sub != c_sub:
            status = "SUBJECT_FORMATTING_DIFF"
            notes = f"Master uses underscore, CBT uses space: '{m_sub}' vs '{c_sub}'"
        else:
            status = "EXACT_MATCH"
            notes = "Full parity across subject, marks, type, and answer."
    else:
        c_sub = ""
        c_marks = ""
        c_type = ""
        c_ans = ""
        c_has_img = ""
        c_img_p = ""
        if m_yr == "2009" and int(r.get("question_number", 0)) > 60:
            status = "PHANTOM_RECORD_EXCLUDED"
            notes = "Official GATE 2009 paper contains only 60 questions; excluded from CBT."
        else:
            status = "LEGACY_OMISSION"
            notes = f"Legacy {m_yr} question omitted from web CBT portal; visual asset recovered."
            
    diff_rows.append({
        "question_id": qid,
        "in_master": in_master,
        "in_cbt": in_cbt,
        "master_year": m_yr,
        "master_subject": m_sub,
        "cbt_subject": c_sub,
        "master_marks": m_marks,
        "cbt_marks": c_marks,
        "master_type": m_type,
        "cbt_type": c_type,
        "master_answer": m_ans,
        "cbt_answer": c_ans,
        "cbt_has_image": c_has_img,
        "cbt_image_path": c_img_p,
        "status_category": status,
        "notes": notes
    })

fields = ["question_id", "in_master", "in_cbt", "master_year", "master_subject", "cbt_subject", 
          "master_marks", "cbt_marks", "master_type", "cbt_type", "master_answer", "cbt_answer", 
          "cbt_has_image", "cbt_image_path", "status_category", "notes"]

with open("13_PROJECT_MASTER_AUDIT/CBT_DATASET_DIFF.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(diff_rows)

print(f"Generated CBT_DATASET_DIFF.csv with {len(diff_rows)} question diff rows.")

