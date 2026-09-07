import fitz, csv, re, sys
sys.stdout.reconfigure(encoding='utf-8')

doc = fitz.open('../18.pdf')

with open('VISUAL_ASSET_MANIFEST.csv', encoding='utf-8') as f:
    manifest = [r for r in csv.DictReader(f) if '2018' in r['question_id']]

for r in manifest:
    qid = r['question_id']
    p = r['source_page']
    path = r['asset_path']
    if p != 'NOT_FOUND':
        page_idx = int(p) - 1
        page_text = doc[page_idx].get_text()
        # extract y coordinates
        m = re.search(r'y:\s*([\d\.]+)-([\d\.]+)', r['notes'])
        if m:
            y0, y1 = float(m.group(1)), float(m.group(2))
            # get text in that rect
            rect = fitz.Rect(0, y0, doc[page_idx].rect.width, y1)
            rect_text = doc[page_idx].get_text("text", clip=rect).strip().replace('\n', ' ')
            print(f"[{qid}] page {p} (y={y0}-{y1}): {rect_text[:100]}...")
