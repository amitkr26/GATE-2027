import csv, os, re, pymupdf
from PIL import Image
import numpy as np

os.makedirs('scratch/test_crops', exist_ok=True)

with open('13_PROJECT_MASTER_AUDIT/VISUAL_COVERAGE_MATRIX.csv', encoding='utf-8') as f:
    missing_80 = [r for r in csv.DictReader(f) if r['mapping_status'] == 'MISSING_IMAGE' and int(r['year']) >= 2012]

with open('02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv', encoding='utf-8') as f:
    master_dict = {r['question_id']: r for r in csv.DictReader(f)}

pdf_file_map = {
    '2012': 'EC2012.pdf',
    '2013': 'EC2013.pdf',
    '2014': 'EC2014.pdf',
}

doc_cache = {}
for yr, fname in pdf_file_map.items():
    doc_cache[yr] = pymupdf.open(os.path.join('EC_SOURCE', fname))

sample_qs = [r for r in missing_80 if r['year'] in ['2012', '2013', '2014']][:8]

for r in sample_qs:
    qid = r['qid'] if 'qid' in r else r['question_id']
    yr = r['year']
    qn = int(r['question_number'])
    sub = r['subject']
    doc = doc_cache[yr]
    mq = master_dict.get(qid, {})
    qtext = mq.get('question_text', '')
    
    # Locate
    found_page = None
    q_rect = None
    search_qn = qn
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
        for pat in pats:
            m = re.search(pat, txt)
            if m:
                rects = page.search_for(m.group(0))
                if rects:
                    found_page = pno
                    q_rect = rects[0]
                    break
        if found_page is not None:
            break
            
    page = doc[found_page]
    # Find next question on same page
    next_y0 = None
    # search for any question marker below q_rect
    txt = page.get_text()
    for m in re.finditer(r'(?:Q\.No\.\s*\d+|Question Number\s*:\s*\d+|Question\s+\d+|Q\.\s*\d+)', txt):
        rects = page.search_for(m.group(0))
        for rect in rects:
            if rect.y0 > q_rect.y0 + 35:
                if next_y0 is None or rect.y0 < next_y0:
                    next_y0 = rect.y0
                    
    y0 = max(10, q_rect.y0 - 8)
    if next_y0 is not None:
        y1 = max(y0 + 50, next_y0 - 5)
    else:
        y1 = min(page.rect.height - 20, y0 + 380)
        
    crop_box = pymupdf.Rect(15, y0, page.rect.width - 15, y1)
    pix = page.get_pixmap(matrix=pymupdf.Matrix(2.5, 2.5), clip=crop_box)
    out_name = f'scratch/test_crops/{qid}.png'
    pix.save(out_name)
    im = Image.open(out_name)
    arr = np.array(im.convert('L'))
    var = float(np.var(arr))
    print(f'{qid}: page {found_page+1}, size={im.size}, var={var:.1f}')
