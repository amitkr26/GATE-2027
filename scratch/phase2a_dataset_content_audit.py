import csv, json, re, os

with open("02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv", "r", encoding="utf-8") as f:
    master_csv = list(csv.DictReader(f))

with open("02_MASTER_DATASET/MASTER_QUESTION_DATASET.json", "r", encoding="utf-8") as f:
    master_json = json.load(f)

print(f"Loaded {len(master_csv)} CSV records and {len(master_json)} JSON records.")

CANONICAL_SUBJECTS = {
    "Engineering_Mathematics", "Networks", "Network_Theory", "Electronic_Devices",
    "Analog_Circuits", "Digital_Circuits", "Control_Systems", "Signals_and_Systems",
    "Communications", "Electromagnetics", "General_Aptitude"
}

anomalies = []

# 1. question_id uniqueness
seen_ids = set()
for r in master_csv:
    qid = r["question_id"]
    if qid in seen_ids:
        anomalies.append((qid, "DUPLICATE_QUESTION_ID", f"Duplicate ID {qid}"))
    seen_ids.add(qid)

# 2-20 audit per row
text_map = {} # text -> list of qids
for idx, r in enumerate(master_csv):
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
    official_key = r.get("official_key", "").strip()
    status = r.get("status", "").strip()
    img_status = r.get("image_status", "").strip()

    # 2. Year/Session correctness
    if not re.match(r"^(200[7-9]|201[0-9]|202[0-6])$", yr):
        anomalies.append((qid, "INVALID_YEAR", f"Invalid year: '{yr}'"))
    if "S1" in qid and session not in ["1", "Session 1", "Session_1", "S1"]:
        anomalies.append((qid, "SESSION_MISMATCH", f"ID has S1 but session is '{session}'"))
    if "S2" in qid and session not in ["2", "Session 2", "Session_2", "S2"]:
        anomalies.append((qid, "SESSION_MISMATCH", f"ID has S2 but session is '{session}'"))

    # 3. Question number correctness
    if not qnum.isdigit() or int(qnum) < 1 or int(qnum) > 85:
        anomalies.append((qid, "INVALID_QUESTION_NUMBER", f"Question number '{qnum}' invalid"))
    else:
        expected_suffix = f"Q{int(qnum)}"
        if not (qid.endswith(f"_{expected_suffix}") or qid.endswith(f"_{expected_suffix}")):
            anomalies.append((qid, "QNUM_ID_MISMATCH", f"Qnum {qnum} does not match ID {qid}"))

    # 4. Subject correctness
    if subject not in CANONICAL_SUBJECTS:
        anomalies.append((qid, "NON_CANONICAL_SUBJECT", f"Subject '{subject}' not in canonical list"))

    # 5. Topic correctness
    if not topic or topic.lower() in ["none", "null", "tbd", "unknown", ""]:
        anomalies.append((qid, "MISSING_TOPIC", "Topic field is empty or undefined"))

    # 6. Marks correctness
    try:
        m_val = float(marks)
        if m_val not in [1.0, 2.0]:
            anomalies.append((qid, "UNEXPECTED_MARKS", f"Marks value is {marks} (expected 1 or 2)"))
    except ValueError:
        anomalies.append((qid, "INVALID_MARKS", f"Marks field '{marks}' is non-numeric"))

    # 7. Question type correctness
    if qtype not in ["MCQ", "NAT", "MSQ"]:
        anomalies.append((qid, "INVALID_QUESTION_TYPE", f"Question type '{qtype}' invalid"))

    # 8. Options completeness for MCQ/MSQ
    if qtype in ["MCQ", "MSQ"]:
        if not options or options in ["None", "null", "{}", "[]"]:
            anomalies.append((qid, "MISSING_OPTIONS", f"{qtype} question has empty options"))
        else:
            # Check presence of A, B, C, D
            has_a = "(A)" in options or "A:" in options or "'A':" in options or '"A":' in options
            has_b = "(B)" in options or "B:" in options or "'B':" in options or '"B":' in options
            has_c = "(C)" in options or "C:" in options or "'C':" in options or '"C":' in options
            has_d = "(D)" in options or "D:" in options or "'D':" in options or '"D":' in options
            if not (has_a and has_b and has_c and has_d):
                anomalies.append((qid, "INCOMPLETE_OPTIONS", f"Options missing one or more keys: {options[:60]}..."))

    # 9. NAT answer-field correctness
    if qtype == "NAT":
        if options and options not in ["None", "null", "{}", "[]"]:
            anomalies.append((qid, "NAT_WITH_OPTIONS", f"NAT question should not have options: {options[:40]}"))
        # Answer format check: should be numeric, range "x : y", or comma-separated
        if answer and answer not in ["None", "null", "MTA", "Marks to All"]:
            # Check if valid number or range
            range_match = re.match(r"^-?\d+(\.\d+)?\s*:\s*-?\d+(\.\d+)?$", answer)
            num_match = re.match(r"^-?\d+(\.\d+)?$", answer)
            if not (range_match or num_match):
                anomalies.append((qid, "NAT_ANSWER_FORMAT", f"NAT answer '{answer}' is not standard numeric or range"))

    # 10. Negative marking metadata correctness
    try:
        neg_val = float(neg_marks)
        if qtype == "MCQ":
            m_val = float(marks)
            if m_val == 1.0 and not (-0.34 <= neg_val <= -0.32 or neg_val == 0.33):
                anomalies.append((qid, "INCORRECT_NEGATIVE_MARKS", f"1-mark MCQ has negative marks {neg_marks}"))
            elif m_val == 2.0 and not (-0.67 <= neg_val <= -0.65 or neg_val == 0.66):
                anomalies.append((qid, "INCORRECT_NEGATIVE_MARKS", f"2-mark MCQ has negative marks {neg_marks}"))
        elif qtype in ["NAT", "MSQ"]:
            if neg_val != 0.0:
                anomalies.append((qid, "UNEXPECTED_NEGATIVE_MARKS", f"{qtype} question has non-zero negative marks: {neg_marks}"))
    except ValueError:
        anomalies.append((qid, "INVALID_NEGATIVE_MARKS", f"Negative marks '{neg_marks}' is non-numeric"))

    # 11. Question text completeness
    if len(qtext) < 15:
        anomalies.append((qid, "SUSPICIOUSLY_SHORT_TEXT", f"Question text length is only {len(qtext)} chars: '{qtext}'"))

    # 12. Corrupted / truncated text
    if qtext.endswith("...") or qtext.endswith("…") or qtext.endswith("etc.") and len(qtext) < 40:
        anomalies.append((qid, "POTENTIALLY_TRUNCATED_TEXT", f"Text ends with ellipsis: '{qtext[-30:]}'"))

    # 13-14. Duplicate question text
    clean_text = re.sub(r"\s+", " ", qtext).strip()
    if len(clean_text) > 30:
        if clean_text in text_map:
            text_map[clean_text].append(qid)
        else:
            text_map[clean_text] = [qid]

    # 15. Missing answers
    if not answer or answer in ["None", "null", "TBD", "UNKNOWN", ""]:
        anomalies.append((qid, "MISSING_ANSWER", f"Answer field is '{answer}'"))

    # 16. Invalid answers
    if qtype == "MCQ":
        if answer not in ["A", "B", "C", "D", "MTA", "Marks to All"] and not (";" in answer or "," in answer):
            anomalies.append((qid, "INVALID_MCQ_ANSWER", f"MCQ answer '{answer}' is not A, B, C, or D"))
    elif qtype == "MSQ":
        tokens = [t.strip() for t in re.split(r"[,;]", answer) if t.strip()]
        for tok in tokens:
            if tok not in ["A", "B", "C", "D"]:
                anomalies.append((qid, "INVALID_MSQ_ANSWER", f"MSQ answer '{answer}' contains invalid option '{tok}'"))

    # 17. Malformed mathematical notation
    # Unbalanced $ check
    dollar_count = qtext.count("$")
    if dollar_count % 2 != 0:
        anomalies.append((qid, "UNBALANCED_DOLLAR_MATH", f"Unbalanced '$' count ({dollar_count}) in question text"))
    # Check broken LaTeX commands
    if re.search(r"\\[a-zA-Z]+\s*\{[^}]*$", qtext):
        anomalies.append((qid, "UNTERMINATED_LATEX_BRACE", "Unterminated LaTeX command with open brace at end of string"))

    # 18-19. OCR corruption & encoding problems
    if "" in qtext or "â€" in qtext or "Ã" in qtext:
        anomalies.append((qid, "ENCODING_MOJIBAKE", "Mojibake or UTF-8 replacement character detected in text"))
    for weird_char in ["\x00", "\x01", "\x02", "\x03", "\x04", "\x05", "\x06", "\x07", "\x08", "\x0b", "\x0e", "\x0f"]:
        if weird_char in qtext:
            anomalies.append((qid, "CONTROL_CHARACTER_CORRUPTION", f"Ascii control character {repr(weird_char)} in text"))

    # 20. Phantom / unresolved records
    if img_status == "UNRESOLVED_EXAM_PAPER_CONTAINS_60_QS" or "PHANTOM" in img_status:
        anomalies.append((qid, "PHANTOM_RECORD", f"Documented phantom question (status: {img_status})"))

# Process duplicate texts
for text, qids in text_map.items():
    if len(qids) > 1:
        anomalies.append((qids[0], "DUPLICATE_QUESTION_TEXT", f"Identical question text shared by {qids}"))

print(f"Total anomalies flagged: {len(anomalies)}")
# Group by anomaly type
from collections import Counter
counts = Counter([a[1] for a in anomalies])
for k, v in counts.most_common():
    print(f"  {k}: {v}")

