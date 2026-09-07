import pymupdf

for yr in [2022, 2023, 2024]:
    doc = pymupdf.open(f"../EC{yr}.pdf")
    print(f"=== EC{yr}.pdf ===")
    img_count = 0
    for pno in range(len(doc)):
        page = doc[pno]
        images = page.get_images(full=True)
        if images:
            for img in images:
                xref = img[0]
                base = doc.extract_image(xref)
                w, h = base["width"], base["height"]
                # filter out small icons (< 50 px)
                if w > 100 and h > 100:
                    img_count += 1
                    if img_count <= 5:
                        print(f"  Page {pno+1}, xref {xref}, size {w}x{h}, ext {base['ext']}")
    print(f"  Total significant images (>100x100): {img_count}")
