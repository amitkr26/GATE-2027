import pymupdf as fitz
import sys, re

sys.stdout.reconfigure(encoding="utf-8")
doc = fitz.open("EC_SOURCE/EC2014.pdf")

for pno in range(len(doc)):
    text = doc[pno].get_text()
    if re.search(r"Q\.\s*4\b", text):
        print(f"--- Page {pno+1} has Q.4 ---")
        lines = [l.strip() for l in text.split("\n") if l.strip()]
        for idx, line in enumerate(lines):
            if re.search(r"Q\.\s*4\b", line):
                print("\n".join(lines[max(0, idx-1):min(len(lines), idx+12)]))
                print("..." * 10)
        break
