import csv

with open('13_PROJECT_MASTER_AUDIT/VISUAL_COVERAGE_MATRIX.csv', encoding='utf-8') as f:
    matrix_rows = {r['question_id']: r for r in csv.DictReader(f) if r['mapping_status'] == 'MISSING_IMAGE' and int(r['year']) >= 2012}

print(f'Total modern missing in matrix: {len(matrix_rows)}')

with open('02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv', encoding='utf-8') as f:
    for r in csv.DictReader(f):
        if r['question_id'] in matrix_rows:
            q_id = r['question_id']
            print(q_id, '|', r['year'], 'Q' + r['question_number'], '|', r['subject'], '| vis_req=' + str(r.get('visual_required')), '|', r['question_text'][:70])
