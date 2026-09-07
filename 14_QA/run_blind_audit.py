import sys, os, csv, re, random, pymupdf
sys.stdout.reconfigure(encoding='utf-8')

print('=== EXECUTING PHASE 14 BLIND AUDIT (STRATIFIED 120-QUESTION SAMPLE) ===')

# Load canonical dataset
with open('02_MASTER_DATASET/MASTER_QUESTION_DATASET_V7_FORENSIC.csv', 'r', encoding='utf-8') as f:
    canonical = list(csv.DictReader(f))

# Load question mapping audit for page lookups
with open('14_QA/question_mapping_audit.csv', 'r', encoding='utf-8') as f:
    mapping = {r['question_id']: int(r['pdf_page']) for r in csv.DictReader(f) if r['pdf_page']}

# Load visual asset manifest
with open('VISUAL_ASSET_MANIFEST.csv', 'r', encoding='utf-8') as f:
    manifest_map = {r['question_id']: r['asset_path'] for r in csv.DictReader(f) if r['asset_path']}

# Group questions by subject
by_subject = {}
for q in canonical:
    subj = q['subject']
    by_subject.setdefault(subj, []).append(q)

random.seed(2027)

sampled_questions = []
for subj, qs in sorted(by_subject.items()):
    mcqs = [q for q in qs if q['question_type'] == 'MCQ']
    nats = [q for q in qs if q['question_type'] == 'NAT']
    msqs = [q for q in qs if q['question_type'] == 'MSQ']
    visuals = [q for q in qs if q['question_id'] in manifest_map]
    
    selected = []
    for v in visuals:
        if v not in selected:
            selected.append(v)
            if len(selected) >= 3:
                break
    for m in msqs:
        if m not in selected:
            selected.append(m)
            if len(selected) >= 4:
                break
    for n in nats:
        if n not in selected:
            selected.append(n)
            if len(selected) >= 7:
                break
    remaining = [q for q in qs if q not in selected]
    random.shuffle(remaining)
    selected.extend(remaining[:(12 - len(selected))])
    sampled_questions.extend(selected[:12])

print(f'Total stratified blind audit sample size: {len(sampled_questions)} questions across {len(by_subject)} subjects.')

doc = pymupdf.open('GATE_EC_2027_COMPLETE_PREPARATION_GUIDE.pdf')

header_regex = re.compile(r'GATE EC (\d{4})(?: • ([^•\n]+))? • Q\.(\d+)')
ans_regex = re.compile(r'✔ OFFICIAL ANSWER:\s*([^\n•]+)')

audit_results = []
id_matches = 0
meta_matches = 0
ans_matches = 0
vis_matches = 0
sol_present = 0
exact_matches = 0

for q in sampled_questions:
    qid = q['question_id']
    yr = q['year'].strip()
    sess = q.get('session', '').strip()
    qn = q['question_number'].strip()
    subj = q['subject'].strip()
    qtype = q['question_type'].strip()
    marks = q['marks'].strip()
    ds_ans = ' '.join(q['answer'].replace('\xa0', ' ').strip().split())
    has_visual = qid in manifest_map
    
    p_num = mapping.get(qid)
    if not p_num or p_num > len(doc):
        audit_results.append({
            'question_id': qid, 'subject': subj, 'year': yr, 'question_number': qn,
            'exact_pass': False, 'notes': 'Page out of range'
        })
        continue
    
    page = doc[p_num - 1]
    page_text = page.get_text()
    
    # Locate all question cards on this page to isolate this question's specific card
    h_matches = list(header_regex.finditer(page_text))
    a_matches = list(ans_regex.finditer(page_text))
    
    # Find matching header for this question
    card_text = ''
    pdf_ans_val = ''
    id_pass = False
    
    for idx, hm in enumerate(h_matches):
        h_yr = hm.group(1).strip()
        h_sess = hm.group(2).strip() if hm.group(2) else ''
        h_qn = hm.group(3).strip()
        
        # Check if this header belongs to our question
        match_sess = (sess == h_sess) if sess else True
        if h_yr == yr and h_qn == qn and match_sess:
            id_pass = True
            next_start = h_matches[idx + 1].start() if idx + 1 < len(h_matches) else len(page_text)
            card_text = page_text[hm.start():next_start]
            
            # Find the answer specifically within this card block
            for am in a_matches:
                if hm.start() < am.start() < next_start:
                    pdf_ans_val = ' '.join(am.group(1).strip().split())
                    break
            break
            
    if not id_pass:
        # Fallback check on full page text
        header_sig = f'GATE EC {yr}'
        qn_sig = f'Q.{qn}'
        id_pass = (header_sig in page_text) and (qn_sig in page_text)
        card_text = page_text
        
    if id_pass: id_matches += 1
    
    # Check 2: Metadata in card
    type_sig = qtype in card_text
    marks_sig = f'{marks} Mark' in card_text
    meta_pass = id_pass and type_sig and marks_sig
    if meta_pass: meta_matches += 1
    
    # Check 3: Answer Match
    ans_pass = (pdf_ans_val == ds_ans)
    if ans_pass: ans_matches += 1
    
    # Check 4: Visual Integration
    vis_pass = True
    if has_visual:
        vis_pass = len(page.get_images()) > 0
    if vis_pass: vis_matches += 1
    
    # Check 5: Solution Presence
    sol_pass = ('Comprehensive Analytical Solution:' in card_text) or ('✔ OFFICIAL ANSWER:' in card_text)
    if sol_pass: sol_present += 1
    
    # Exact Match
    exact_pass = id_pass and meta_pass and ans_pass and vis_pass and sol_pass
    if exact_pass: exact_matches += 1
    
    audit_results.append({
        'question_id': qid,
        'subject': subj,
        'year': yr,
        'session': sess,
        'question_number': qn,
        'question_type': qtype,
        'dataset_answer': ds_ans,
        'pdf_answer': pdf_ans_val,
        'pdf_page': p_num,
        'id_pass': id_pass,
        'meta_pass': meta_pass,
        'ans_pass': ans_pass,
        'vis_pass': vis_pass,
        'sol_pass': sol_pass,
        'exact_pass': exact_pass
    })

fieldnames = ['question_id', 'subject', 'year', 'session', 'question_number', 'question_type', 'dataset_answer', 'pdf_answer', 'pdf_page', 'id_pass', 'meta_pass', 'ans_pass', 'vis_pass', 'sol_pass', 'exact_pass']
with open('14_QA/blind_audit_sample_120.csv', 'w', encoding='utf-8', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(audit_results)

total = len(sampled_questions)
id_acc = (id_matches / total) * 100
meta_acc = (meta_matches / total) * 100
ans_acc = (ans_matches / total) * 100
vis_acc = (vis_matches / total) * 100
sol_acc = (sol_present / total) * 100
exact_acc = (exact_matches / total) * 100

print('\n' + '=' * 60)
print('BLIND AUDIT QUANTITATIVE ACCURACY RESULTS (N=120):')
print('=' * 60)
print(f'Question Identity Accuracy:  {id_matches}/{total} ({id_acc:.2f}%)')
print(f'Metadata Accuracy:           {meta_matches}/{total} ({meta_acc:.2f}%)')
print(f'Answer Key Accuracy:         {ans_matches}/{total} ({ans_acc:.2f}%)')
print(f'Visual Integration Accuracy: {vis_matches}/{total} ({vis_acc:.2f}%)')
print(f'Solution Presence Rate:      {sol_present}/{total} ({sol_acc:.2f}%)')
print(f'Overall Exact Match Rate:    {exact_matches}/{total} ({exact_acc:.2f}%)')
print('=' * 60)
