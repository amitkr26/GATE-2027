import os
import pymupdf
import numpy as np
from PIL import Image

pdf_path = "../EC2007.pdf"
doc = pymupdf.open(pdf_path)
print(f"Loaded {pdf_path} with {len(doc)} pages")

detected_questions = []

for page_idx in range(len(doc)):
    # Skip cover page / instructions if page 0
    if page_idx == 0:
        continue
    page = doc[page_idx]
    pix = page.get_pixmap(dpi=150)
    w, h = pix.width, pix.height
    img = Image.frombytes("RGB", [w, h], pix.samples).convert("L")
    arr = np.array(img)

    # Detect active left margin strip
    # Text typically starts around 15% to 22% of page width
    x_start = int(w * 0.13)
    x_end = int(w * 0.22)
    strip = arr[:, x_start:x_end]

    # Find dark pixels in strip
    dark = strip < 150
    dark_per_row = np.sum(dark, axis=1)

    # Group into markers
    markers = []
    in_marker = False
    m_start = 0
    for y, count in enumerate(dark_per_row):
        # Ignore top 8% (running header) and bottom 8% (running footer)
        if y < int(h * 0.08) or y > int(h * 0.92):
            continue
        if count >= 3 and not in_marker:
            in_marker = True
            m_start = y
        elif count < 3 and in_marker:
            in_marker = False
            # Font height of 'Q.' is ~14 to 28 pixels at 150 DPI
            if 12 <= (y - m_start) <= 30:
                markers.append((m_start, y))

    print(f"Page {page_idx+1}: detected {len(markers)} potential question markers at y={[m[0] for m in markers]}")
    detected_questions.append((page_idx + 1, markers))

total_markers = sum(len(m[1]) for m in detected_questions)
print(f"\nTotal potential question markers found across EC2007: {total_markers}")
