import pymupdf as fitz
import sys

sys.stdout.reconfigure(encoding="utf-8")
doc = fitz.open("EC_SOURCE/EC2013.pdf")
print("EC2013.pdf pages:", len(doc))
# Check last 3 pages of EC2013.pdf
for pno in range(len(doc)-3, len(doc)):
    print(f"\n--- Page {pno+1} ---")
    print(doc[pno].get_text()[:600])

