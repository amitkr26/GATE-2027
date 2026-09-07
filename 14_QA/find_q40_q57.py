import pymupdf

doc = pymupdf.open('../EC2023.pdf')
for pno in range(len(doc)):
    txt = doc[pno].get_text()
    for qn in [40, 57]:
        if f"Q.{qn}\n" in txt or f"Q.{qn} " in txt or f"Q. {qn}" in txt:
            print(f"Q.{qn} is on Page {pno+1}")
