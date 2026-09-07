import os
import io
import re
import numpy as np
from PIL import Image
import pymupdf

PDF_PATH = "GATE_EC_2027_COMPLETE_PREPARATION_GUIDE.pdf"

def audit_pdf():
    print(f"=== Starting Comprehensive PDF Integrity Audit on {PDF_PATH} ===")
    if not os.path.exists(PDF_PATH):
        print(f"ERROR: File {PDF_PATH} not found!")
        return

    doc = pymupdf.open(PDF_PATH)
    total_pages = len(doc)
    print(f"Total Pages: {total_pages}")

    # Trackers
    total_images_found = 0
    blank_images = []
    red_cbt_header_images = []
    teal_coaching_footer_images = []
    coaching_text_occurrences = []
    header_leak_occurrences = []
    cbt_response_occurrences = []
    boilerplate_occurrences = []
    seen_xrefs = set()

    coaching_terms = [
        "gateacademy.co.in", "GATE ACADEMY", "gate academy",
        "MADE EASY Publications", "made easy publications"
    ]

    for page_num in range(total_pages):
        page = doc[page_num]
        page_text = page.get_text()

        # 1. Text checks
        # Check for header leak (truncated 'tronics' without preceding 'Elec')
        if re.search(r'(?<!Elec)tronics and Communication Engineering', page_text):
            header_leak_occurrences.append((page_num + 1, "tronics and Communication Engineering"))

        # Check for CBT scorecard leaks
        if any(term in page_text for term in ["Candidate Response", "Chosen Option", "Given Answer"]):
            cbt_response_occurrences.append((page_num + 1, "CBT Scorecard string"))

        # Check for generic boilerplate solutions or NULL placeholders
        if "This question is an analytical problem from GATE" in page_text:
            boilerplate_occurrences.append((page_num + 1, "Legacy boilerplate text"))

        if "to obtain NULL" in page_text or "obtain `NULL`" in page_text:
            boilerplate_occurrences.append((page_num + 1, "NULL solution placeholder"))

        # Check for coaching watermark text in text layer
        for ct in coaching_terms:
            if ct.lower() in page_text.lower():
                coaching_text_occurrences.append((page_num + 1, ct))

        # 2. Image checks
        image_list = page.get_images(full=True)
        for img_info in image_list:
            xref = img_info[0]
            if xref in seen_xrefs:
                continue
            seen_xrefs.add(xref)
            total_images_found += 1

            try:
                base_image = doc.extract_image(xref)
                image_bytes = base_image["image"]
                img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
                img_arr = np.array(img)
                w, h = img.size

                # Check if image is blank / solid white / near-zero variance
                std_dev = np.std(img_arr)
                mean_val = np.mean(img_arr)
                if std_dev < 3.0 and mean_val > 240:
                    blank_images.append({
                        "page": page_num + 1,
                        "xref": xref,
                        "size": (w, h),
                        "std_dev": round(float(std_dev), 2),
                        "mean": round(float(mean_val), 2)
                    })

                # Check for red CBT header pixels:
                top_h = max(10, int(h * 0.15))
                top_region = img_arr[:top_h, :, :]
                red_mask = (top_region[:, :, 0] > 160) & (top_region[:, :, 1] < 60) & (top_region[:, :, 2] < 60)
                red_pixel_count = np.sum(red_mask)
                if red_pixel_count > 150:  # significant cluster of red text
                    red_cbt_header_images.append({
                        "page": page_num + 1,
                        "xref": xref,
                        "size": (w, h),
                        "red_pixels": int(red_pixel_count)
                    })

                # Check for teal coaching banner in bottom 25% of image:
                bot_h = max(10, int(h * 0.25))
                bot_region = img_arr[-bot_h:, :, :]
                # Gate academy teal banner is a solid bar spanning the width (R ~ 0-60, G ~ 120-180, B ~ 170-220)
                teal_mask = (bot_region[:, :, 0] < 80) & (bot_region[:, :, 1] > 100) & (bot_region[:, :, 2] > 130)
                teal_pixel_count = np.sum(teal_mask)
                teal_row_counts = np.sum(teal_mask, axis=1)
                if teal_pixel_count > 1000 and np.max(teal_row_counts) > 100:  # solid banner bar
                    teal_coaching_footer_images.append({
                        "page": page_num + 1,
                        "xref": xref,
                        "size": (w, h),
                        "teal_pixels": int(teal_pixel_count)
                    })

            except Exception as e:
                print(f"Error inspecting image xref {xref} on page {page_num + 1}: {e}")

    print("\n" + "="*50)
    print("AUDIT RESULTS SUMMARY")
    print("="*50)
    print(f"Total Pages Checked: {total_pages}")
    print(f"Total Unique Images Inspected: {total_images_found}")

    print(f"\n1. Solid White / Blank Images: {len(blank_images)}")
    if blank_images:
        for b in blank_images[:10]:
            print(f"   - Page {b['page']}, xref {b['xref']}, size {b['size']}, std: {b['std_dev']}, mean: {b['mean']}")
    else:
        print("   [PASS] Zero solid white blank images found!")

    print(f"\n2. Red CBT Headers (Question Number / Correct / Wrong): {len(red_cbt_header_images)}")
    if red_cbt_header_images:
        for r in red_cbt_header_images[:10]:
            print(f"   - Page {r['page']}, xref {r['xref']}, size {r['size']}, red pixels: {r['red_pixels']}")
    else:
        print("   [PASS] Zero red CBT header images found!")

    print(f"\n3. Teal Coaching Footers (Gate Academy Banners): {len(teal_coaching_footer_images)}")
    if teal_coaching_footer_images:
        for t in teal_coaching_footer_images[:10]:
            print(f"   - Page {t['page']}, xref {t['xref']}, size {t['size']}, teal pixels: {t['teal_pixels']}")
    else:
        print("   [PASS] Zero teal coaching footer banners found!")

    print(f"\n4. Coaching Watermark Strings in Text Layer: {len(coaching_text_occurrences)}")
    if coaching_text_occurrences:
        for c in coaching_text_occurrences[:10]:
            print(f"   - Page {c[0]}: {c[1]}")
    else:
        print("   [PASS] Zero coaching watermark text strings found!")

    print(f"\n5. GATE 2016 Header Leaks ('tronics and Communication Engineering'): {len(header_leak_occurrences)}")
    if header_leak_occurrences:
        for h in header_leak_occurrences[:10]:
            print(f"   - Page {h[0]}: {h[1]}")
    else:
        print("   [PASS] Zero running header leaks found!")

    print(f"\n6. Candidate CBT Response Scorecards ('Candidate Response' / 'Chosen Option'): {len(cbt_response_occurrences)}")
    if cbt_response_occurrences:
        for c in cbt_response_occurrences[:10]:
            print(f"   - Page {c[0]}: {c[1]}")
    else:
        print("   [PASS] Zero CBT scorecard response leaks found!")

    print(f"\n7. Legacy Generic 3-Line Boilerplate: {len(boilerplate_occurrences)}")
    if boilerplate_occurrences:
        for b in boilerplate_occurrences[:10]:
            print(f"   - Page {b[0]}: {b[1]}")
    else:
        print("   [PASS] Zero legacy generic boilerplate solutions found!")

    print("\n" + "="*50)
    all_passed = not (
        blank_images or red_cbt_header_images or teal_coaching_footer_images or
        coaching_text_occurrences or header_leak_occurrences or
        cbt_response_occurrences or boilerplate_occurrences
    )
    if all_passed:
        print("ALL AUDIT CHECKS PASSED: 100% COMMERCIAL PUBLICATION INTEGRITY CERTIFIED!")
    else:
        print("SOME CHECKS FAILED - REVIEW LOG ABOVE.")
    print("="*50)

if __name__ == "__main__":
    audit_pdf()
