import csv, json, re, os, sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")

with open("02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv", "r", encoding="utf-8") as f:
    master_csv = list(csv.DictReader(f))

with open("02_MASTER_DATASET/MASTER_QUESTION_DATASET.json", "r", encoding="utf-8") as f:
    master_json = json.load(f)

CANONICAL_SUBJECTS = {
    "Engineering_Mathematics", "Networks", "Network_Theory", "Electronic_Devices",
    "Analog_Circuits", "Digital_Circuits", "Control_Systems", "Signals_and_Systems",
    "Communications", "Electromagnetics", "General_Aptitude"
}

anomalies = []

def add_anomaly(qid, check_num, check_name, severity, current_value, expected_value, notes):
    anomalies.append({
        "question_id": qid,
        "check_num": check_num,
        "check_name": check_name,
        "severity": severity,
        "current_value": str(current_value).replace("\n", " ")[:120],
        "expected_value": str(expected_value).replace("\n", " ")[:120],
        "notes": notes
    })

# 1. Uniqueness
seen_ids = set()
for r in master_csv:
    qid = r["question_id"]
    if qid in seen_ids:
        add_anomaly(qid, 1, "ID_UNIQUENESS", "P0", qid, "Unique ID", "Duplicate question_id detected")
    seen_ids.add(qid)

# Track text duplicates
text_tracker = {}

for r in master_csv:
    qid = r["question_id"]
    yr = r.get("year", "").strip()
    session = r.get("session", "").strip()
    qnum = r.get("question_number", "").strip()
    subject = r.get("subject", "").strip()
    topic = r.get("topic", "").strip()
    marks = r.get("marks", "").strip()
    qtype = r.get("question_type", "").strip()
    neg_marks = r.get("negative_marks", "").strip()
    qtext = r.get("question_text", "").strip()
    options = r.get("options", "").strip()
    answer = r.get("answer", "").strip()
    status = r.get("status", "").strip()
    img_status = r.get("image_status", "").strip()

    # 2. Year/Session
    if not re.match(r"^(200[7-9]|201[0-9]|202[0-6])$", yr):
        add_anomaly(qid, 2, "YEAR_CORRECTNESS", "P1", yr, "2007-2026", "Invalid exam year")
    
    # 3. Question Number
    if not qnum.isdigit() or int(qnum) < 1 or int(qnum) > 85:
        add_anomaly(qid, 3, "QUESTION_NUMBER", "P1", qnum, "1 to 85", "Invalid question number")
    else:
        qn_int = int(qnum)
        if not qid.endswith(f"_Q{qn_int}"):
            add_anomaly(qid, 3, "ID_QNUM_PARITY", "P2", qid, f"*_Q{qn_int}", "question_id does not end with _Q{question_number}")

    # 4. Subject
    if subject not in CANONICAL_SUBJECTS:
        add_anomaly(qid, 4, "SUBJECT_CORRECTNESS", "P1", subject, "Canonical GATE Subject", "Non-canonical subject name")

    # 5. Topic
    if not topic or topic.lower() in ["none", "null", "tbd", "unknown", ""]:
        add_anomaly(qid, 5, "TOPIC_CORRECTNESS", "P2", topic, "Defined Topic", "Empty or placeholder topic")

    # 6. Marks
    try:
        m = float(marks)
        if m not in [1.0, 2.0]:
            add_anomaly(qid, 6, "MARKS_VALUE", "P1", marks, "1.0 or 2.0", "Unexpected marks value")
    except ValueError:
        add_anomaly(qid, 6, "MARKS_NUMERIC", "P0", marks, "Numeric 1 or 2", "Non-numeric marks value")

    # 7. Question Type
    if qtype not in ["MCQ", "NAT", "MSQ"]:
        add_anomaly(qid, 7, "QUESTION_TYPE", "P0", qtype, "MCQ, NAT, or MSQ", "Invalid question type")

    # 8. Options completeness (MCQ/MSQ)
    if qtype in ["MCQ", "MSQ"]:
        if not options or options in ["None", "null", "{}", "[]"]:
            add_anomaly(qid, 8, "MISSING_OPTIONS", "P1", options, "JSON array of 4 options", f"{qtype} has missing options")
        elif '"Option A"' in options or "'Option A'" in options:
            add_anomaly(qid, 8, "PLACEHOLDER_OPTIONS", "P2", options[:60], "Actual Option Text", "Generic placeholder options (Option A, B, C, D)")
        else:
            # Check if parseable JSON
            try:
                parsed_opts = json.loads(options)
                if isinstance(parsed_opts, list):
                    keys = [opt.get("key") for opt in parsed_opts if isinstance(opt, dict)]
                    if len(keys) < 4 and qtype == "MCQ":
                        add_anomaly(qid, 8, "INCOMPLETE_OPTION_KEYS", "P2", keys, "['A', 'B', 'C', 'D']", f"MCQ has only {len(keys)} option keys")
            except Exception:
                pass

    # 9. NAT answer-field correctness
    if qtype == "NAT":
        if options and options not in ["None", "null", "{}", "[]"]:
            add_anomaly(qid, 9, "NAT_WITH_OPTIONS", "P2", options[:40], "Empty/None", "NAT question contains options field")
        if answer and answer not in ["Refer to official key", "MTA", "Marks to All"]:
            is_num = re.match(r"^-?\d+(\.\d+)?$", answer.strip())
            is_range = re.match(r"^-?\d+(\.\d+)?\s*(:|to|-)\s*-?\d+(\.\d+)?$", answer.strip())
            if not (is_num or is_range):
                add_anomaly(qid, 9, "NAT_ANSWER_SYNTAX", "P1", answer, "Numeric or min:max range", "Non-standard NAT answer format")

    # 10. Negative marking metadata
    try:
        neg = float(neg_marks)
        m = float(marks)
        if qtype == "MCQ":
            if m == 1.0 and not (0.32 <= abs(neg) <= 0.34):
                add_anomaly(qid, 10, "NEGATIVE_MARKS_RULE", "P2", neg_marks, "0.33", "1-mark MCQ negative marking incorrect")
            elif m == 2.0 and not (0.65 <= abs(neg) <= 0.67):
                add_anomaly(qid, 10, "NEGATIVE_MARKS_RULE", "P2", neg_marks, "0.66", "2-mark MCQ negative marking incorrect")
        elif qtype in ["NAT", "MSQ"]:
            if abs(neg) > 0.001:
                add_anomaly(qid, 10, "NEGATIVE_MARKS_RULE", "P1", neg_marks, "0.0", f"{qtype} should have zero negative marks")
    except ValueError:
        add_anomaly(qid, 10, "NEGATIVE_MARKS_NUMERIC", "P1", neg_marks, "Numeric", "Negative marks is non-numeric")

    # 11. Question text completeness
    if len(qtext) < 20:
        add_anomaly(qid, 11, "SHORT_QUESTION_TEXT", "P2", qtext, "Complete question statement", f"Very short question text ({len(qtext)} chars)")
    elif "Official Scanned Paper" in qtext:
        add_anomaly(qid, 11, "PLACEHOLDER_QUESTION_TEXT", "P2", qtext, "Extracted problem text", "Question text is boilerplate placeholder referring to scanned card")

    # 12. Corrupted / truncated text
    if qtext.endswith("...") or qtext.endswith("…"):
        add_anomaly(qid, 12, "TRUNCATED_TEXT", "P2", qtext[-30:], "Proper sentence ending", "Question text ends with ellipsis")

    # 13. Duplicated question text
    clean_t = re.sub(r"\s+", " ", qtext).strip()
    if len(clean_t) > 40 and "Official Scanned Paper" not in clean_t:
        if clean_t in text_tracker:
            prev_qid = text_tracker[clean_t]
            add_anomaly(qid, 13, "DUPLICATE_QUESTION_TEXT", "P2", qid, prev_qid, f"Question text identical to {prev_qid}")
        else:
            text_tracker[clean_t] = qid

    # 15. Missing answers
    if not answer or answer in ["None", "null", "TBD", "UNKNOWN", ""]:
        add_anomaly(qid, 15, "MISSING_ANSWER", "P1", answer, "Official answer", "Answer field is missing or empty")
    elif answer == "Refer to official card":
        add_anomaly(qid, 15, "PLACEHOLDER_ANSWER", "P1", answer, "Official option or value", "Answer is unextracted 'Refer to official card'")
    elif answer == "Refer to official key":
        add_anomaly(qid, 15, "PLACEHOLDER_ANSWER", "P1", answer, "Official option or value", "Answer is unextracted 'Refer to official key'")

    # 16. Invalid answers
    if qtype == "MCQ" and answer not in ["Refer to official card", "Refer to official key", "MTA", "Marks to All"]:
        # MCQ answer should be A, B, C, D, or compound like "C ; D"
        tokens = [t.strip() for t in re.split(r"[,;]", answer) if t.strip()]
        for tok in tokens:
            if tok not in ["A", "B", "C", "D"]:
                add_anomaly(qid, 16, "INVALID_MCQ_ANSWER", "P1", answer, "A, B, C, or D", f"Invalid MCQ answer option '{tok}'")

    # 17. Malformed math / LaTeX notation
    dollar_count = qtext.count("$")
    if dollar_count % 2 != 0:
        add_anomaly(qid, 17, "UNBALANCED_LATEX_DOLLAR", "P2", f"dollar count={dollar_count}", "Even dollar count", "Unbalanced math delimiter '$'")
    if re.search(r"\\[a-zA-Z]+\{[^}]*$", qtext):
        add_anomaly(qid, 17, "UNCLOSED_LATEX_BRACE", "P2", qtext[-30:], "Closed braces", "Unterminated LaTeX command brace")

    # 18. OCR Corruption (reversed math / diagram text leakage)
    # Detect patterns like ") 10000 (" or reversed parentheses
    if re.search(r"\)\s*\d+\s*\(", qtext) or re.search(r"\b(mA|V|kHz|MHz)\s*\)\s*\d+", qtext):
        add_anomaly(qid, 18, "OCR_REVERSED_MATH", "P2", qtext[:60], "Standard math ordering", "Reversed bracket ordering indicating OCR/PDF font stream reversal")

    # 19. Encoding problems
    if "\ufffd" in qtext or "\ufffd" in options or "\ufffd" in answer:
        add_anomaly(qid, 19, "REPLACEMENT_CHAR_DETECTED", "P1", "\ufffd", "Valid Unicode character", "Unicode replacement character \\ufffd found")
    if re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", qtext):
        add_anomaly(qid, 19, "CONTROL_CHARACTER", "P2", "Control char in text", "Clean text", "ASCII control character detected in question text")

    # 20. Phantom / unresolved records
    if img_status == "UNRESOLVED_EXAM_PAPER_CONTAINS_60_QS":
        add_anomaly(qid, 20, "PHANTOM_RECORD", "P2", qid, "Valid exam question", "Upstream phantom question record (GATE 2009 contains only 60 questions)")

print(f"Total anomalies cataloged: {len(anomalies)}")

# Group by check
counts_by_check = Counter([f"Check {a['check_num']}: {a['check_name']} ({a['severity']})" for a in anomalies])
for k, v in counts_by_check.most_common():
    print(f"  {k}: {v}")

# Write anomalies CSV
fields = ["question_id", "check_num", "check_name", "severity", "current_value", "expected_value", "notes"]
with open("13_PROJECT_MASTER_AUDIT/PHASE2_DATASET_ANOMALIES.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(anomalies)

print("Generated PHASE2_DATASET_ANOMALIES.csv successfully.")

