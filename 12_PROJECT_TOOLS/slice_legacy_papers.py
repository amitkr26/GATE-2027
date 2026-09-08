import os
import pymupdf
import numpy as np
from PIL import Image
import csv

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
ASSETS_DIR = os.path.join(PROJECT_ROOT, "08_VISUAL_ASSETS")
os.makedirs(ASSETS_DIR, exist_ok=True)

# Load Q template
tmpl_path = os.path.join(PROJECT_ROOT, "12_PROJECT_TOOLS", "scratch_q_template.png")
if not os.path.exists(tmpl_path):
    tmpl_path = os.path.join(PROJECT_ROOT, "14_QA", "scratch", "scratch_q_template.png")
if not os.path.exists(tmpl_path):
    raise FileNotFoundError(f"Template not found: {tmpl_path}")

tmpl = np.array(Image.open(tmpl_path)).astype(float)
tmpl = (tmpl - np.mean(tmpl)) / (np.std(tmpl) + 1e-6)
th, tw = tmpl.shape

def slice_paper(year, pdf_filename, expected_questions):
    pdf_path = os.path.abspath(os.path.join(PROJECT_ROOT, "..", pdf_filename))
    if not os.path.exists(pdf_path):
        print(f"Warning: File {pdf_path} does not exist.")
        return []

    print(f"\n=======================================================")
    print(f"Slicing GATE {year} from {pdf_filename} ({expected_questions} questions expected)")
    print(f"=======================================================")

    doc = pymupdf.open(pdf_path)
    records = []
    q_counter = 0

    for page_idx in range(len(doc)):
        if page_idx == 0:
            continue

        page = doc[page_idx]
        pix = page.get_pixmap(dpi=150)
        img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
        gray = np.array(img.convert("L")).astype(float)
        h, w = gray.shape

        # Search for Q markers in left margin
        x_min = int(w * 0.11)
        x_max = int(w * 0.22)

        matches = []
        for y in range(int(h * 0.08), int(h * 0.92) - th, 2):
            best_c = -1
            best_x = -1
            for x in range(x_min, x_max, 2):
                patch = gray[y:y+th, x:x+tw]
                std = np.std(patch)
                if std < 8:
                    continue
                p_norm = (patch - np.mean(patch)) / std
                corr = np.mean(p_norm * tmpl)
                if corr > best_c:
                    best_c = corr
                    best_x = x
            if best_c > 0.60:
                matches.append((y, best_x, best_c))

        # Filter duplicates (NMS)
        filtered = []
        for y, x, c in sorted(matches, key=lambda m: m[0]):
            if not filtered or y - filtered[-1][0] > 32:
                filtered.append((y, x, c))
            elif c > filtered[-1][2]:
                filtered[-1] = (y, x, c)

        if not filtered:
            continue

        print(f"  Page {page_idx+1}: Found {len(filtered)} questions at y={[f[0] for f in filtered]}")

        for i in range(len(filtered)):
            q_counter += 1
            if q_counter > expected_questions:
                break

            top = max(int(h * 0.06), filtered[i][0] - 12)
            if i < len(filtered) - 1:
                bot = min(h, filtered[i+1][0] - 8)
            else:
                # Last question on page: find bottom of content
                sub_area = gray[filtered[i][0]:int(h * 0.92), int(w * 0.15):int(w * 0.88)]
                dark_rows = np.where(np.sum(sub_area < 150, axis=1) > 10)[0]
                if len(dark_rows) > 0:
                    bot = min(h, filtered[i][0] + dark_rows[-1] + 25)
                else:
                    bot = min(h, filtered[i][0] + 300)

            # Horizontal bounds
            left = max(0, filtered[i][1] - 25)
            right = min(w, int(w * 0.92))

            crop_img = img.crop((left, top, right, bot))

            # Trim whitespace borders around crop
            crop_gray = np.array(crop_img.convert("L"))
            dark_coords = np.where(crop_gray < 160)
            if len(dark_coords[0]) > 0:
                y0 = max(0, int(np.min(dark_coords[0])) - 8)
                y1 = min(crop_img.height, int(np.max(dark_coords[0])) + 10)
                x0 = max(0, int(np.min(dark_coords[1])) - 8)
                x1 = min(crop_img.width, int(np.max(dark_coords[1])) + 10)
                crop_img = crop_img.crop((x0, y0, x1, y1))

            out_name = f"GATE_{year}_Q{q_counter}.png"
            out_path = os.path.join(ASSETS_DIR, out_name)
            crop_img.save(out_path)

            records.append({
                "question_id": f"GATE_{year}_Q{q_counter}",
                "year": year,
                "question_number": q_counter,
                "relative_path": f"08_VISUAL_ASSETS/{out_name}",
                "page": page_idx + 1,
                "width": crop_img.width,
                "height": crop_img.height
            })

    print(f"Finished GATE {year}: Generated {len(records)} question images.")
    return records

def run_all():
    manifest_file = os.path.join(PROJECT_ROOT, "02_MASTER_DATASET", "GATE_2007_2011_QUESTION_MANIFEST.csv")
    all_records = []

    papers = [
        (2007, "EC2007.pdf", 85),
        (2008, "EC2008.pdf", 85),
        (2009, "EC2009.pdf", 85),
        (2010, "EC2010.pdf", 65),
        (2011, "EC2011.pdf", 65),
    ]

    for yr, pdf, count in papers:
        recs = slice_paper(yr, pdf, count)
        all_records.extend(recs)

    with open(manifest_file, "w", encoding="utf-8", newline="") as fp:
        writer = csv.DictWriter(fp, fieldnames=["question_id", "year", "question_number", "relative_path", "page", "width", "height"])
        writer.writeheader()
        writer.writerows(all_records)

    print(f"\n=======================================================")
    print(f"SLICING COMPLETE: Saved {len(all_records)} images to 08_VISUAL_ASSETS/")
    print(f"Manifest written to: {manifest_file}")
    print(f"=======================================================")

if __name__ == "__main__":
    run_all()
