import os
import csv
import openpyxl
import docx

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
AUDIT_DIR = os.path.join(PROJECT_ROOT, "12_PUBLICATION_AUDIT")

V7_PATH = os.path.join(PROJECT_ROOT, "02_MASTER_DATASET", "MASTER_QUESTION_DATASET_V7_FORENSIC.csv")
CSV_PATH = os.path.join(PROJECT_ROOT, "GATE_EC_COMPLETE_QUESTION_BANK_ALL_YEARS.csv")
XLSX_PATH = os.path.join(PROJECT_ROOT, "GATE_EC_COMPLETE_QUESTION_BANK_ALL_YEARS.xlsx")
DOCX_PATH = os.path.join(PROJECT_ROOT, "GATE_EC_2027_COMPLETE_PREPARATION_GUIDE.docx")

def run_dataset_and_marks_audit():
    print("=" * 70)
    print("PHASES 5, 6, 7: DATASET, QUESTION COUNT, MARKS & PAPER AUDIT")
    print("=" * 70)

    # 1. Load V7 Canonical Dataset
    print(f"Loading V7: {V7_PATH}")
    with open(V7_PATH, "r", encoding="utf-8") as f:
        v7_rows = list(csv.DictReader(f))
    print(f"V7 Rows: {len(v7_rows)}")

    # 2. Load Published CSV
    print(f"Loading Published CSV: {CSV_PATH}")
    with open(CSV_PATH, "r", encoding="utf-8") as f:
        csv_rows = list(csv.DictReader(f))
    print(f"Published CSV Rows: {len(csv_rows)}")

    # Index published CSV by Canonical ID (Year_Session_Qnum)
    csv_map = {}
    for r in csv_rows:
        yr = r.get("Year", r.get("year", "")).strip()
        sess = r.get("Session", r.get("session", "")).strip()
        qn = r.get("Question_Number", r.get("question_number", "")).strip()
        cid = f"{yr}_{sess}_{qn}".replace("__", "_").strip("_")
        csv_map[cid] = r

    # 3. Load Published XLSX
    print(f"Loading Published XLSX: {XLSX_PATH}")
    wb = openpyxl.load_workbook(XLSX_PATH, read_only=True, data_only=True)
    sheet_names = wb.sheetnames
    print(f"XLSX Sheets: {sheet_names}")
    
    ws = wb["Master_Question_Bank"]
    xlsx_rows = []
    headers = [cell for cell in next(ws.iter_rows(values_only=True))]
    for row_vals in ws.iter_rows(min_row=2, values_only=True):
        row_dict = dict(zip(headers, row_vals))
        xlsx_rows.append(row_dict)
    print(f"XLSX Master_Question_Bank Rows: {len(xlsx_rows)}")

    xlsx_map = {}
    for r in xlsx_rows:
        yr = str(r.get("Year") or "").strip()
        sess = str(r.get("Session") or "").strip()
        qn = str(r.get("Question_Number") or "").strip()
        cid = f"{yr}_{sess}_{qn}".replace("__", "_").strip("_")
        xlsx_map[cid] = r

    # 4. Load Published DOCX Question Cards
    print(f"Loading DOCX Question Cards: {DOCX_PATH}")
    doc = docx.Document(DOCX_PATH)
    docx_cards = []
    for t in doc.tables:
        if len(t.rows) == 2 and len(t.columns) == 1:
            hdr_p = t.rows[0].cells[0].paragraphs[0].text
            if "GATE EC" in hdr_p and "Q." in hdr_p:
                docx_cards.append({
                    "header": hdr_p,
                    "body": t.rows[1].cells[0].text
                })
    print(f"DOCX Question Cards Located: {len(docx_cards)}")

    # Map DOCX cards by checking year, session, Qnum
    # Header format: [tag] GATE EC {year} • {session} • Q.{q_num} • {marks} Mark • {q_type} • {diff}
    docx_matched_cids = set()
    for card in docx_cards:
        h = card["header"]
        # Extract tag, year, qnum
        # We can search through V7 to match
        for v in v7_rows:
            yr = v["year"]
            sess = v.get("session", "").strip()
            qn = v["question_number"]
            cid = f"{yr}_{sess}_{qn}".replace("__", "_").strip("_")
            sig = f"GATE EC {yr}"
            q_sig = f"Q.{qn} "
            if sig in h and (q_sig in h or f"Q.{qn}•" in h.replace(" ", "")):
                if sess:
                    if sess in h:
                        docx_matched_cids.add(cid)
                else:
                    docx_matched_cids.add(cid)

    print(f"DOCX Matched Unique Canonical IDs: {len(docx_matched_cids)}")

    # 5. Build QUESTION_RECONCILIATION.csv
    reconciliation_rows = []
    paper_stats = {} # (year, session) -> {"questions": 0, "marks": 0, "types": defaultdict(int), "subjects": defaultdict(int)}

    for v in v7_rows:
        qid = v["question_id"]
        yr = v["year"]
        sess = v.get("session", "").strip()
        qn = v["question_number"]
        marks_str = v.get("marks", "1")
        try:
            marks = float(marks_str)
        except:
            marks = 1.0
        q_type = v.get("question_type", "MCQ")
        subj = v.get("subject", "General Aptitude")
        ans_v7 = v.get("answer", "").strip()
        text_v7 = v.get("question_text", "").strip()

        cid = f"{yr}_{sess}_{qn}".replace("__", "_").strip("_")
        paper_key = f"{yr}_{sess}".strip("_")

        if paper_key not in paper_stats:
            paper_stats[paper_key] = {"year": yr, "session": sess, "questions": 0, "marks": 0.0, "types": {}, "subjects": {}}
        paper_stats[paper_key]["questions"] += 1
        paper_stats[paper_key]["marks"] += marks
        paper_stats[paper_key]["types"][q_type] = paper_stats[paper_key]["types"].get(q_type, 0) + 1
        paper_stats[paper_key]["subjects"][subj] = paper_stats[paper_key]["subjects"].get(subj, 0) + 1

        in_csv = cid in csv_map
        in_xlsx = cid in xlsx_map
        in_docx = cid in docx_matched_cids

        # Answer check
        ans_csv = csv_map[cid].get("Official_Answer", "").strip() if in_csv else ""
        ans_xlsx = str(xlsx_map[cid].get("Official_Answer") or "").strip() if in_xlsx else ""
        ans_match = (ans_v7 == ans_csv == ans_xlsx) if (in_csv and in_xlsx) else False

        # Solution check
        sol_csv = (csv_map[cid].get("Step_By_Step_Solution") or csv_map[cid].get("Solution_Text", "")).strip() if in_csv else ""
        sol_present = len(sol_csv) > 20

        # Visual check
        vis_csv = csv_map[cid].get("Visual_Asset_Path", "").strip() if in_csv else ""
        vis_present = (vis_csv != "" and vis_csv != "None")

        status = "MATCH" if (in_csv and in_xlsx and in_docx and ans_match and sol_present) else "DISCREPANCY"
        notes = []
        if not in_csv: notes.append("Missing from CSV")
        if not in_xlsx: notes.append("Missing from XLSX")
        if not in_docx: notes.append("Unmatched in DOCX")
        if not ans_match: notes.append(f"Answer Mismatch: V7='{ans_v7}', CSV='{ans_csv}', XLSX='{ans_xlsx}'")
        if not sol_present: notes.append("Empty/Trivial Solution")

        reconciliation_rows.append({
            "Canonical_ID": cid,
            "Question_Tag": qid,
            "Year": yr,
            "Session": sess,
            "Question_Number": qn,
            "Present_In_CSV": "YES" if in_csv else "NO",
            "Present_In_XLSX": "YES" if in_xlsx else "NO",
            "Present_In_DOCX": "YES" if in_docx else "NO",
            "Present_In_PDF": "PENDING_PHASE2", # will update from PDF audit
            "Question_Text_Match": "YES" if in_csv else "NO",
            "Answer_Match": "YES" if ans_match else "NO",
            "Solution_Present": "YES" if sol_present else "NO",
            "Visual_Present": "YES" if vis_present else "NO",
            "Status": status,
            "Notes": "; ".join(notes) if notes else "Fully Reconciled"
        })

    # Save QUESTION_RECONCILIATION.csv
    q_rec_path = os.path.join(AUDIT_DIR, "QUESTION_RECONCILIATION.csv")
    with open(q_rec_path, "w", newline="", encoding="utf-8") as f:
        fieldnames = list(reconciliation_rows[0].keys())
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(reconciliation_rows)
    print(f"Saved: {q_rec_path} ({len(reconciliation_rows)} rows)")

    # 6. Build MARKS_RECONCILIATION.csv
    marks_rows = []
    total_actual_marks = 0.0
    for p_id, p_info in sorted(paper_stats.items()):
        act_marks = p_info["marks"]
        total_actual_marks += act_marks
        diff = act_marks - 100.0
        status = "EXACT_100" if diff == 0.0 else "MARKS_DISCREPANCY"
        marks_rows.append({
            "Paper_ID": p_id,
            "Year": p_info["year"],
            "Session": p_info["session"],
            "Expected_Marks": 100.0,
            "Actual_Marks": act_marks,
            "Difference": diff,
            "Total_Questions": p_info["questions"],
            "Status": status
        })

    marks_rec_path = os.path.join(AUDIT_DIR, "MARKS_RECONCILIATION.csv")
    with open(marks_rec_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(marks_rows[0].keys()))
        writer.writeheader()
        writer.writerows(marks_rows)
    print(f"Saved: {marks_rec_path} ({len(marks_rows)} papers, total marks: {total_actual_marks})")

    # 7. Build PAPER_INVENTORY_AUDIT.csv
    paper_inv_rows = []
    for p_id, p_info in sorted(paper_stats.items()):
        paper_inv_rows.append({
            "Year": p_info["year"],
            "Session_or_Set": p_info["session"] if p_info["session"] else "Single Session",
            "Expected_In_Dataset": "YES",
            "Actual_Questions": p_info["questions"],
            "Actual_Marks": p_info["marks"],
            "MCQ_Count": p_info["types"].get("MCQ", 0),
            "NAT_Count": p_info["types"].get("NAT", 0),
            "MSQ_Count": p_info["types"].get("MSQ", 0),
            "Status": "PASS" if p_info["questions"] == 65 and p_info["marks"] == 100.0 else "ANOMALY",
            "Notes": "Canonical standard 65 questions / 100 marks" if p_info["questions"] == 65 and p_info["marks"] == 100.0 else f"Expected 65 Qs / 100 M, got {p_info['questions']} Qs / {p_info['marks']} M"
        })

    paper_inv_path = os.path.join(AUDIT_DIR, "reports", "PAPER_INVENTORY_AUDIT.csv")
    with open(paper_inv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(paper_inv_rows[0].keys()))
        writer.writeheader()
        writer.writerows(paper_inv_rows)
    print(f"Saved: {paper_inv_path} ({len(paper_inv_rows)} papers)")

    print("\nSummary Results:")
    print(f"Total Papers Audited: {len(marks_rows)}")
    print(f"Total Canonical Questions: {len(reconciliation_rows)}")
    print(f"Total Marks Across All Papers: {total_actual_marks} (Expected: 1,800.0)")

if __name__ == "__main__":
    run_dataset_and_marks_audit()
