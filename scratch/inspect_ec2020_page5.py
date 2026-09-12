import pymupdf as fitz
import sys

doc = fitz.open("EC_SOURCE/EC2020.pdf")
p = doc[4] # page 5
print(f"Page 5 image count: {len(p.get_images())}")
for img in p.get_images()[:5]:
    print("  image:", img)
print("Page 5 text:")
print(p.get_text()[:500])
