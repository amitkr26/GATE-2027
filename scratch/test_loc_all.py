
import csv, os, re, pymupdf

with open('13_PROJECT_MASTER_AUDIT/VISUAL_COVERAGE_MATRIX.csv', encoding='utf-8') as f:
    missing_80 = [r for r in csv.DictReader(f) if r['mapping_status'] == 'MISSING_IMAGE' and int(r['year']) >= 2012]

with open('02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv', encoding='utf-8') as f:
    master_dict = {r['question_id']: r for r in csv.DictReader(f)}

print(f'Starting extraction test for {len(missing_80)} modern questions...')

pdf_file_map = {
    '2012': 'EC2012.pdf',
    '2013': 'EC2013.pdf',
    '2014': 'EC2014.pdf',
    '2016': 'EC2016.pdf',
    '2018': '18.pdf',
    '2020': '20.pdf',
    '2021': '21.pdf',
    '2022': '22.pdf',
    '2023': '23.pdf',
    '2024': '24.pdf',
    '2025': '25.pdf',
    '2026': '26.pdf',
}

doc_cache = {}
for yr, fname in pdf_file_map.items():
    doc_cache[yr] = pymupdf.open(os.path.join('EC_SOURCE', fname))

results = []
for r in missing_80:
    qid = r['question_id']
    yr = r['year']
    qn = int(r['question_number'])
    sub = r['subject']
    doc = doc_cache[yr]
    mq = master_dict.get(qid, {})
    qtext = mq.get('question_text', '')
    
    found_page = None
    found_y0 = None
    
    search_qn = qn
    if yr == '2018' and qn > 10:
        search_qn = qn - 10
        
    for pno in range(len(doc)):
        page = doc[pno]
        txt = page.get_text()
        pats = [
            rf'Q\.No\.\s*{search_qn}',
            rf'Question Number\s*:\s*{search_qn}',
            rf'Question\s+{search_qn}',
            rf'Q\.\s*{search_qn}',
            rf'Q{search_qn}',
        ]
        m = None
        for pat in pats:
            m = re.search(pat, txt)
            if m:
                rects = page.search_for(m.group(0))
                if rects:
                    found_page = pno
                    found_y0 = rects[0].y0
                    break
        if found_page is not None:
            break
            
    if found_page is None:
        clean_words = [w for w in qtext.replace(chr(10), ' ').split() if len(w) > 4 and w.isalpha()]
        for w in clean_words[:3]:
            for pno in range(len(doc)):
                rects = doc[pno].search_for(w)
                if rects:
                    found_page = pno
                    found_y0 = rects[0].y0
                    break
            if found_page is not None:
                break
                
    results.append({
        'qid': qid,
        'year': yr,
        'qn': qn,
        'subject': sub,
        'page': found_page,
        'y0': found_y0
    })

located = [r for r in results if r['page'] is not None]
print(f'Successfully located in PDF: {len(located)}/{len(missing_80)}')
missing_loc = [r for r in results if r['page'] is None]
if missing_loc:
    print('Not located:', [m['qid'] for m in missing_loc])
