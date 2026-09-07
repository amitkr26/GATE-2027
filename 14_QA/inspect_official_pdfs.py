import pymupdf

for yr in [2020, 2021, 2022, 2023, 2024]:
    pdf_path = f"../EC{yr}.pdf"
    doc = pymupdf.open(pdf_path)
    total_imgs = 0
    for p in doc:
        total_imgs += len(p.get_images(full=True))
    print(f"EC{yr}.pdf: {len(doc)} pages, {total_imgs} total embedded image objects")
