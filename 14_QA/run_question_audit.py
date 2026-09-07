import sys, os, csv, re, pymupdf
sys.stdout.reconfigure(encoding='utf-8')

print('=== STARTING QUESTION RECONCILIATION & ANSWER-KEY AUDIT ===')

# 1. Load canonical dataset
with open('02_MASTER_DATASET/MASTER_QUESTION_DATASET_V7_FORENSIC.csv', 'r', encoding='utf-8') as f:
    canonical = list(csv.DictReader(f))

# 2. Load verified answer key
with open('02_MASTER_DATASET/MASTER_VERIFIED_ANSWER_KEY.csv', 'r', encoding='utf-8') as f:
    ans_key_rows = list(csv.DictReader(f))

ans_key_map = {}
for r in ans_key_rows:
    yr = r['year'].strip()
    qn = r['question_number'].strip()
    sess = r.get('session', '').strip()
    ans_key_map[(yr, sess, qn)] = r['answer'].strip()

# 3. Open PDF
doc = pymupdf.open('GATE_EC_2027_COMPLETE_PREPARATION_GUIDE.pdf')

header_regex = re.compile(r'GATE EC (\d{4})(?: • ([^•\n]+))? • Q\.(\d+)')
ans_regex = re.compile(r'✔ OFFICIAL ANSWER:\s*([^\n•]+)')

# Map PDF cards: (year, session, qn) -> list of occurrences
pdf_cards = {}

for p_num in range(len(doc)):
    page_text = doc[p_num].get_text()
    
    header_matches = list(header_regex.finditer(page_text))
    ans_matches = list(ans_regex.finditer(page_text))
    
    for i, hm in enumerate(header_matches):
        yr = hm.group(1).strip()
        sess = hm.group(2).strip() if hm.group(2) else ''
        qn = hm.group(3).strip()
        
        next_start = header_matches[i+1].start() if i+1 < len(header_matches) else len(page_text)
        ans_found = None
        for am in ans_matches:
            if hm.start() < am.start() < next_start:
                ans_found = am.group(1).strip()
                break
        
        card_key = (yr, sess, qn)
        if card_key not in pdf_cards:
            pdf_cards[card_key] = []
        pdf_cards[card_key].append({
            'page': p_num + 1,
            'header': hm.group(0),
            'answer': ans_found
        })

print(f'Unique question keys extracted from PDF: {len(pdf_cards)}')

audit_rows = []
missing_count = 0
duplicate_count = 0
ans_mismatch_count = 0
high_scrutiny_results = {}

high_scrutiny_ids = ['GATE_2020_Q64', 'GATE_2021_Q25', 'GATE_2021_Q26', 'GATE_2025_Q28', 'GATE_2025_Q38']

for q in canonical:
    qid = q['question_id']
    yr = q['year'].strip()
    sess = q.get('session', '').strip()
    qn = q['question_number'].strip()
    subj = q['subject']
    topic = q['topic']
    dataset_ans = q['answer'].replace('\xa0', ' ').strip()
    
    card_key = (yr, sess, qn)
    matches = pdf_cards.get(card_key, [])
    
    if len(matches) == 0:
        missing_count += 1
        status = 'MISSING'
        pdf_page = ''
        header_qn = ''
        notes = f'Question {qid} not found in PDF'
    elif len(matches) > 1:
        duplicate_count += 1
        status = 'DUPLICATE'
        pdf_page = ';'.join(str(m['page']) for m in matches)
        header_qn = qn
        notes = f'Appears on multiple pages: {pdf_page}'
    else:
        m = matches[0]
        pdf_page = m['page']
        header_qn = qn
        pdf_ans = m['answer']
        
        if pdf_ans is None:
            status = 'ANSWER_NOT_EXTRACTED'
            notes = 'Answer badge not found in expected card block'
            ans_mismatch_count += 1
        else:
            norm_dataset = ' '.join(dataset_ans.split())
            norm_pdf = ' '.join(pdf_ans.split())
            if norm_dataset == norm_pdf:
                status = 'VERIFIED'
                notes = f'Exact match: PDF={norm_pdf}, Dataset={norm_dataset}'
            else:
                status = 'ANSWER_MISMATCH'
                notes = f'MISMATCH: PDF={norm_pdf} vs Dataset={norm_dataset}'
                ans_mismatch_count += 1
                
        if qid in high_scrutiny_ids:
            high_scrutiny_results[qid] = {
                'page': pdf_page,
                'pdf_ans': pdf_ans,
                'dataset_ans': dataset_ans,
                'status': status
            }

    audit_rows.append({
        'question_id': qid,
        'year': yr,
        'session': sess,
        'dataset_question_number': qn,
        'pdf_page': pdf_page,
        'header_question_number': header_qn,
        'subject': subj,
        'topic': topic,
        'status': status,
        'notes': notes
    })

fieldnames = ['question_id', 'year', 'session', 'dataset_question_number', 'pdf_page', 'header_question_number', 'subject', 'topic', 'status', 'notes']
with open('14_QA/question_mapping_audit.csv', 'w', encoding='utf-8', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(audit_rows)

print(f'question_mapping_audit.csv written with {len(audit_rows)} rows.')
print(f'Audit Results:')
print(f'  Total Questions Checked: {len(canonical)}')
print(f'  Missing Questions:       {missing_count}')
print(f'  Duplicate Questions:     {duplicate_count}')
print(f'  Answer Mismatches:       {ans_mismatch_count}')
print('\nHigh Scrutiny Questions Verification:')
for qid in high_scrutiny_ids:
    res = high_scrutiny_results.get(qid, {})
    p = res.get('page')
    pa = res.get('pdf_ans')
    da = res.get('dataset_ans')
    st = res.get('status')
    print(f'  {qid}: Page {p} | PDF Ans: {pa} | Dataset Ans: {da} | Status: {st}')
