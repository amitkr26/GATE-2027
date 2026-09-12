import pymupdf as fitz
import sys

sys.stdout.reconfigure(encoding="utf-8")
doc = fitz.open("EC_SOURCE/EC2020.pdf")
print("EC2020.pdf page count:", len(doc))
for pno in range(min(5, len(doc))):
    print(f"Page {pno+1} first 200 chars:")
    print(repr(doc[pno].get_text()[:200]))
