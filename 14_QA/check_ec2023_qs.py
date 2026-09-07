import pymupdf
import sys
sys.stdout.reconfigure(encoding='utf-8')

doc = pymupdf.open('../EC2023.pdf')
print(f"EC2023.pdf has {len(doc)} pages.")

# Search for Q.7, Q.16, Q.17, Q.56, Q.61
for pno in range(len(doc)):
    txt = doc[pno].get_text()
    for qn in [7, 16, 17, 56, 61]:
        if f"Q.{qn}\n" in txt or f"Q.{qn} " in txt or f"Q. {qn}" in txt:
            print(f"--- Q.{qn} on Page {pno+1} ---")
            lines = txt.split('\n')
            for idx, l in enumerate(lines):
                if f"Q.{qn}" in l or f"Q. {qn}" in l:
                    print('\n'.join(lines[max(0, idx-1):min(len(lines), idx+15)]))
                    break
