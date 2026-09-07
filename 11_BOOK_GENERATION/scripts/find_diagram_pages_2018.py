import fitz, sys
sys.stdout.reconfigure(encoding='utf-8')

doc = fitz.open('../18.pdf')
for p in range(len(doc)):
    page = doc[p]
    drawings = len(page.get_drawings())
    images = len(page.get_images())
    text = page.get_text()
    q_lines = [line.strip() for line in text.split('\n') if line.strip().startswith('Q.') and len(line.strip()) < 8]
    if drawings > 20 or images > 0:
        print(f"Page {p+1}: drawings={drawings}, images={images}, questions={q_lines}")
