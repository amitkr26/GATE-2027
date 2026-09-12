import csv, os, re, pymupdf

with open('13_PROJECT_MASTER_AUDIT/VISUAL_COVERAGE_MATRIX.csv', encoding='utf-8') as f:
    matrix_rows = [r for r in csv.DictReader(f) if r['mapping_status'] == 'MISSING_IMAGE' and int(r['year']) >= 2012]

print(f'Total modern missing: {len(matrix_rows)}')

pdf_map = {
    '2012': 'EC2012.pdf',
    '2013': 'EC2013.pdf',
    '2014': 'EC2014.pdf',
    '2016': 'EC2016.pdf',
    '2018': 'EC2018.pdf',
    '2020': 'EC2020.pdf',
    '2021': 'EC2021.pdf',
    '2022': 'EC2022.pdf',
    '2023': 'EC2023.pdf',
    '2024': 'EC2024.pdf',
    '2025': '25.pdf',
    '2026': '26.pdf',
}

found = 0
not_found = []

for r in matrix_rows:
    yr = r['year']
    qn = int(r['question_number'])
    qid = r['question_id']
    pdf_name = pdf_map.get(yr)
    pdf_path = os.path.join('EC_SOURCE', pdf_name)
    doc = pymupdf.open(pdf_path)
    
    # We search for patterns like Q.1, Q. 1, Q.No. 1, Question 1, etc.
    patterns = [
        rf'Q\.No\.\s*{qn}',
        rf'Q\.No\s+{qn}',
        rf'Question Number\s*:\s*{qn}',
        rf'Question\s+{qn}',
        rf'Q\.\s*{qn}',
        rf'Q\s+{qn}',
        rf'Q{qn}'
    ]
    
    loc = None
    for pno in range(len(doc)):
        page = doc[pno]
        text = page.get_text()
        for pat in patterns:
            m = re.search(pat, text, re.IGNORECASE)
            if m:
                # search for exact rect
                rects = page.search_for(m.group(0))
                if rects:
                    loc = (pno, rects[0])
                    break
        if loc:
            break
            
    if loc:
        found += 1
    else:
        not_found.append((qid, yr, qn, pdf_name))

print(f'Located with standard patterns: {found}/{len(matrix_rows)}')
if not_found:
    print('Not found immediately:')
    for item in not_found:
        print(' ', item)
