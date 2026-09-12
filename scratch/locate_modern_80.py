import csv, os, sys
import pymupdf

with open('13_PROJECT_MASTER_AUDIT/VISUAL_COVERAGE_MATRIX.csv', encoding='utf-8') as f:
    matrix_rows = [r for r in csv.DictReader(f) if r['mapping_status'] == 'MISSING_IMAGE' and int(r['year']) >= 2012]

print(f'Total modern missing: {len(matrix_rows)}')

# Group by year
by_year = {}
for r in matrix_rows:
    by_year.setdefault(r['year'], []).append(r)

for year, qlist in sorted(by_year.items()):
    print(f'=== Year {year}: {len(qlist)} questions ===')
    pdf_name = f'EC{year}.pdf'
    if not os.path.exists(os.path.join('EC_SOURCE', pdf_name)):
        pdf_name = f'{year[2:]}.pdf'
        if not os.path.exists(os.path.join('EC_SOURCE', pdf_name)):
            pdf_name = f'{year}.pdf'
    pdf_path = os.path.join('EC_SOURCE', pdf_name)
    print(f'PDF: {pdf_path}, exists={os.path.exists(pdf_path)}')
    if not os.path.exists(pdf_path):
        continue
    doc = pymupdf.open(pdf_path)
    for q in qlist:
        qn = int(q['question_number'])
        qid = q['question_id']
        sub = q['subject']
        # search for question marker
        found_pages = []
        for pno in range(len(doc)):
            txt = doc[pno].get_text()
            # check patterns
            if f'Q.{qn}' in txt or f'Q. {qn}' in txt or f'Question {qn}' in txt or f'Question Number : {qn}' in txt or f'Q.{qn:02d}' in txt:
                found_pages.append(pno + 1)
        print(f'  {qid} (Q{qn}) [{sub}]: found on pages {found_pages}')
