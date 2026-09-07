import pymupdf

for f in ['../25.pdf', '../26.pdf']:
    doc = pymupdf.open(f)
    print(f"=== {f} ({len(doc)} pages) ===")
    for pno in range(min(5, len(doc))):
        print(f"--- Page {pno+1} ---")
        lines = doc[pno].get_text().split('\n')
        for l in lines[:10]:
            if l.strip():
                print("  ", l.strip())
