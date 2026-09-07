import os
import sys
import json
import fitz # PyMuPDF
from collections import defaultdict

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PDF_PATH = os.path.join(PROJECT_ROOT, "GATE_EC_2027_COMPLETE_PREPARATION_GUIDE.pdf")
AUDIT_DIR = os.path.join(PROJECT_ROOT, "12_PUBLICATION_AUDIT")

def run_pdf_structural_audit():
    print(f"Opening PDF: {PDF_PATH}")
    if not os.path.exists(PDF_PATH):
        raise FileNotFoundError(f"PDF not found: {PDF_PATH}")

    doc = fitz.open(PDF_PATH)
    page_count = len(doc)
    metadata = doc.metadata

    print(f"Total Pages: {page_count}")
    print(f"Metadata: {metadata}")

    all_fonts = set()
    embedded_fonts = set()
    non_embedded_fonts = set()

    total_images = 0
    image_xrefs = set()
    image_details = []

    pages_zero_text = []
    pages_low_text = [] # < 50 chars
    pages_image_only = [] # low text but has images
    blank_pages = [] # zero text, zero images, zero drawings
    suspicious_encoding_pages = [] # contains replacement characters or corrupted encoding

    page_dimensions = set()
    orientations = set()

    page_text_hashes = defaultdict(list)
    page_stats = []

    for page_idx in range(page_count):
        page = doc[page_idx]
        page_num = page_idx + 1
        rect = page.rect
        w, h = round(rect.width, 2), round(rect.height, 2)
        page_dimensions.add((w, h))
        orientation = "Portrait" if h >= w else "Landscape"
        orientations.add(orientation)

        text = page.get_text("text")
        text_stripped = text.strip()
        char_count = len(text_stripped)
        word_count = len(text_stripped.split())

        # Check drawings (vector paths)
        drawings = page.get_drawings()
        num_drawings = len(drawings)

        # Check images
        imgs = page.get_images(full=True)
        num_imgs = len(imgs)
        total_images += num_imgs

        for img in imgs:
            xref = img[0]
            if xref not in image_xrefs:
                image_xrefs.add(xref)
                try:
                    base_img = doc.extract_image(xref)
                    image_details.append({
                        "page": page_num,
                        "xref": xref,
                        "width": base_img.get("width"),
                        "height": base_img.get("height"),
                        "ext": base_img.get("ext"),
                        "colorspace": base_img.get("colorspace"),
                        "bpc": base_img.get("bpc")
                    })
                except Exception as e:
                    image_details.append({
                        "page": page_num,
                        "xref": xref,
                        "error": str(e)
                    })

        # Check fonts
        fonts = page.get_fonts(full=True)
        for f in fonts:
            font_name = f[3]
            font_type = f[2]
            # f[4] is font buffer or xref
            all_fonts.add(font_name)
            # In fitz, if font xref has stream or flag
            # We can inspect doc.extract_font(f[0])
            try:
                fn, ext, ftype, fbuf = doc.extract_font(f[0])
                if fbuf and len(fbuf) > 0:
                    embedded_fonts.add(font_name)
                else:
                    non_embedded_fonts.add(font_name)
            except:
                non_embedded_fonts.add(font_name)

        # Content classification
        if char_count == 0 and num_imgs == 0 and num_drawings == 0:
            blank_pages.append(page_num)
        elif char_count == 0:
            pages_zero_text.append(page_num)
            if num_imgs > 0:
                pages_image_only.append(page_num)
        elif char_count < 50:
            pages_low_text.append({"page": page_num, "char_count": char_count, "imgs": num_imgs})
            if num_imgs > 0 and char_count < 30:
                pages_image_only.append(page_num)

        # Check encoding corruption
        if "\ufffd" in text or "\x00" in text:
            cnt = text.count("\ufffd") + text.count("\x00")
            suspicious_encoding_pages.append({"page": page_num, "corrupt_count": cnt})

        # Check duplicate page text (excluding very short text)
        if char_count > 100:
            text_hash = hash(text_stripped)
            page_text_hashes[text_hash].append(page_num)

        page_stats.append({
            "page": page_num,
            "width": w,
            "height": h,
            "orientation": orientation,
            "char_count": char_count,
            "word_count": word_count,
            "images_count": num_imgs,
            "drawings_count": num_drawings
        })

    # Duplicate pages
    duplicate_pages = [pages for hsh, pages in page_text_hashes.items() if len(pages) > 1]

    audit_summary = {
        "pdf_file": PDF_PATH,
        "file_size_bytes": os.path.getsize(PDF_PATH),
        "total_pages": page_count,
        "metadata": metadata,
        "page_dimensions": list(page_dimensions),
        "orientations": list(orientations),
        "total_image_instances": total_images,
        "unique_image_xrefs": len(image_xrefs),
        "total_fonts_count": len(all_fonts),
        "embedded_fonts": sorted(list(embedded_fonts)),
        "non_embedded_fonts": sorted(list(non_embedded_fonts - embedded_fonts)),
        "blank_pages_count": len(blank_pages),
        "blank_pages": blank_pages,
        "pages_zero_text_count": len(pages_zero_text),
        "pages_zero_text": pages_zero_text,
        "pages_low_text_count": len(pages_low_text),
        "pages_low_text_sample": pages_low_text[:20],
        "pages_image_only_count": len(pages_image_only),
        "pages_image_only": pages_image_only,
        "suspicious_encoding_pages_count": len(suspicious_encoding_pages),
        "suspicious_encoding_pages": suspicious_encoding_pages,
        "duplicate_pages_count": len(duplicate_pages),
        "duplicate_pages_groups": duplicate_pages
    }

    # Write JSON
    out_json = os.path.join(AUDIT_DIR, "reports", "PDF_STRUCTURAL_AUDIT.json")
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(audit_summary, f, indent=2)

    # Write Markdown
    out_md = os.path.join(AUDIT_DIR, "PDF_STRUCTURAL_AUDIT.md")
    with open(out_md, "w", encoding="utf-8") as f:
        f.write("# Forensic PDF Structural Audit Report\n\n")
        f.write(f"**Target Document:** `{os.path.basename(PDF_PATH)}`  \n")
        f.write(f"**File Size:** `{audit_summary['file_size_bytes']:,} bytes` ({audit_summary['file_size_bytes']/(1024*1024):.2f} MB)  \n")
        f.write(f"**Total Pages:** `{audit_summary['total_pages']}`  \n")
        f.write(f"**PDF Producer:** `{metadata.get('producer', 'Unknown')}`  \n")
        f.write(f"**PDF Creator:** `{metadata.get('creator', 'Unknown')}`  \n")
        f.write(f"**Format:** `{metadata.get('format', 'PDF')}`  \n\n")
        f.write("---\n\n")
        f.write("## 1. Page & Layout Forensics\n\n")
        f.write(f"- **Page Dimensions:** `{list(page_dimensions)}`\n")
        f.write(f"- **Orientations:** `{list(orientations)}`\n")
        f.write(f"- **Blank Pages Detected:** `{len(blank_pages)}`\n")
        f.write(f"- **Zero-Text Pages:** `{len(pages_zero_text)}` (Pages: {pages_zero_text})\n")
        f.write(f"- **Low-Text Pages (<50 chars):** `{len(pages_low_text)}`\n")
        f.write(f"- **Image-Only Pages:** `{len(pages_image_only)}`\n")
        f.write(f"- **Duplicate Page Groups:** `{len(duplicate_pages)}`\n\n")
        f.write("## 2. Font Forensics\n\n")
        f.write(f"- **Total Distinct Fonts Detected:** `{len(all_fonts)}`\n")
        f.write(f"- **Embedded Fonts ({len(embedded_fonts)}):**\n")
        for fn in sorted(embedded_fonts):
            f.write(f"  - `{fn}`\n")
        rem = sorted(list(non_embedded_fonts - embedded_fonts))
        f.write(f"- **Non-Embedded / System Fonts ({len(rem)}):**\n")
        for fn in rem:
            f.write(f"  - `{fn}`\n")
        f.write("\n## 3. Visual & Image Forensics\n\n")
        f.write(f"- **Total Image Placement Instances:** `{total_images}`\n")
        f.write(f"- **Unique Embedded Image XREFs:** `{len(image_xrefs)}`\n\n")
        f.write("## 4. Encoding & Glyph Corruption Forensics\n\n")
        f.write(f"- **Pages with Unicode Replacement Characters (`\\ufffd` or ``):** `{len(suspicious_encoding_pages)}`\n")
        if suspicious_encoding_pages:
            f.write("\n| Page Number | Corrupt Replacement Glyphs Count |\n|:---:|:---:|\n")
            for sp in suspicious_encoding_pages[:50]:
                f.write(f"| {sp['page']} | {sp['corrupt_count']} |\n")
            if len(suspicious_encoding_pages) > 50:
                f.write(f"| ... | ({len(suspicious_encoding_pages)-50} additional pages omitted from table) |\n")

    print(f"Structural audit completed! Written to {out_json} and {out_md}")
    print(f"Total Pages: {page_count}")
    print(f"Total Images Placed: {total_images}, Unique XREFs: {len(image_xrefs)}")
    print(f"Blank Pages: {len(blank_pages)}")
    print(f"Zero Text Pages: {len(pages_zero_text)}")
    print(f"Suspicious Encoding Pages: {len(suspicious_encoding_pages)}")

if __name__ == "__main__":
    run_pdf_structural_audit()
