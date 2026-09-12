import fitz # PyMuPDF
import sys

sys.stdout.reconfigure(encoding="utf-8")

doc = fitz.open("EC_SOURCE/EC2014.pdf")
print("EC2014.pdf page count:", len(doc))
for pno in range(min(5, len(doc))):
    text = doc[pno].get_text()
    if "Q.4" in text or "Q. 4" in text:
        print(f"--- Found Q4 on Page {pno+1} ---")
        lines = [line.strip() for line in text.split("\n") if line.strip()]
        for idx, line in enumerate(lines):
            if "Q.4" in line or "Q. 4" in line:
                print("\n".join(lines[max(0, idx-2):min(len(lines), idx+15)]))
                break

