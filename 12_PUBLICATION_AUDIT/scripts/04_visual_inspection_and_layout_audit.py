import os
import csv
import re
import fitz # PyMuPDF
from PIL import Image

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PDF_PATH = os.path.join(PROJECT_ROOT, "GATE_EC_2027_COMPLETE_PREPARATION_GUIDE.pdf")
AUDIT_DIR = os.path.join(PROJECT_ROOT, "12_PUBLICATION_AUDIT")
EVIDENCE_DIR = os.path.join(AUDIT_DIR, "issue_evidence")
SAMPLED_DIR = os.path.join(AUDIT_DIR, "sampled_pages")

os.makedirs(EVIDENCE_DIR, exist_ok=True)
os.makedirs(SAMPLED_DIR, exist_ok=True)

def run_visual_and_layout_audit():
    print(f"Opening PDF for Visual & Layout Inspection: {PDF_PATH}")
    doc = fitz.open(PDF_PATH)
    total_pages = len(doc)
    print(f"Total Pages to Audit: {total_pages}")

    issues = []
    issue_counter = 0

    # Section tracking
    current_section = "Front Matter"

    for page_idx in range(total_pages):
        page_num = page_idx + 1
        page = doc[page_idx]
        rect = page.rect
        p_w, p_h = rect.width, rect.height

        text = page.get_text("text")
        blocks = page.get_text("blocks") # (x0, y0, x1, y1, text, block_no, block_type)

        # Update current section
        if "PART 1:" in text or "Historical Intelligence" in text:
            current_section = "Part 1: Intelligence & Trends"
        elif "PART 2:" in text or "Strategic Preparation Roadmap" in text:
            current_section = "Part 2: Strategic Roadmap"
        elif "PART 3:" in text or "Subject Blueprints" in text:
            current_section = "Part 3: Subject Blueprints"
        elif "PART 4:" in text or "Formula & Concept Trigger" in text:
            current_section = "Part 4: Formula Trigger Sheets"
        elif "PART 5:" in text or "Topic-Wise Master Question Bank" in text:
            current_section = "Part 5: Question Bank"
        elif "PART 6:" in text or "Year-Wise Examination Archive" in text:
            current_section = "Part 6: Year-Wise Archive"
        elif "PART 7:" in text or "Virtual Calculator" in text:
            current_section = "Part 7: Virtual Calculator"
        elif "PART 8:" in text or "Progress Tracking" in text:
            current_section = "Part 8: Progress Tracking"
        elif "PART 9:" in text or "Master Answer Key" in text:
            current_section = "Part 9: Answer Key Appendix"

        # Check Question Tag on page
        q_tags = re.findall(r"\[(Q-[A-Z]{2}-\d{3})\]", text)
        q_tag_str = ", ".join(q_tags) if q_tags else ""

        rendered_page_pix = None
        def get_page_evidence(suffix):
            nonlocal rendered_page_pix
            ev_file = f"page_{page_num}_{suffix}.png"
            ev_path = os.path.join(EVIDENCE_DIR, ev_file)
            if not os.path.exists(ev_path):
                if rendered_page_pix is None:
                    rendered_page_pix = page.get_pixmap(dpi=120)
                rendered_page_pix.save(ev_path)
            return ev_file

        # 1. Margin and Boundary Overflow Check
        for b in blocks:
            x0, y0, x1, y1, b_text, b_no, b_type = b
            if x0 < 10 or y0 < 10 or x1 > p_w - 10 or y1 > p_h - 10:
                issue_counter += 1
                ev_file = get_page_evidence("overflow")
                issues.append({
                    "Issue_ID": f"ISSUE_{issue_counter:04d}",
                    "Severity": "HIGH",
                    "Page_Number": page_num,
                    "Section": current_section,
                    "Question_Tag": q_tag_str,
                    "Issue_Type": "Margin_Overflow",
                    "Description": f"Content extends beyond printable margins: box=({x0:.1f}, {y0:.1f}, {x1:.1f}, {y1:.1f})",
                    "Evidence_File": ev_file,
                    "Recommended_Fix": "Adjust paragraph margins or cell width in document template",
                    "Status": "DETECTED"
                })

        # 2. Orphan Heading Check (Heading at very bottom of page)
        for b in blocks:
            x0, y0, x1, y1, b_text, b_no, b_type = b
            clean_b = b_text.strip()
            if y1 > p_h - 70 and (clean_b.startswith("Subject:") or clean_b.startswith("Topic:") or clean_b.startswith("PART")):
                issue_counter += 1
                ev_file = get_page_evidence("orphan_heading")
                issues.append({
                    "Issue_ID": f"ISSUE_{issue_counter:04d}",
                    "Severity": "MEDIUM",
                    "Page_Number": page_num,
                    "Section": current_section,
                    "Question_Tag": q_tag_str,
                    "Issue_Type": "Orphan_Heading",
                    "Description": f"Heading placed within 70pt of page bottom with no subsequent body content: '{clean_b[:60]}'",
                    "Evidence_File": ev_file,
                    "Recommended_Fix": "Enable 'Keep with next' paragraph formatting on section headings",
                    "Status": "DETECTED"
                })

        # 3. Split Question Card Detection
        lines = [ln.strip() for ln in text.split("\n") if ln.strip()]
        if lines:
            first_few = " ".join(lines[:3])
            if (first_few.startswith("OFFICIAL KEY:") or first_few.startswith("• Core Principle:") or first_few.startswith("• Evaluation Lineage:")):
                issue_counter += 1
                ev_file = get_page_evidence("split_card")
                issues.append({
                    "Issue_ID": f"ISSUE_{issue_counter:04d}",
                    "Severity": "MEDIUM",
                    "Page_Number": page_num,
                    "Section": current_section,
                    "Question_Tag": q_tag_str,
                    "Issue_Type": "Split_Question_Card",
                    "Description": f"Question card split across page break: Answer/Solution block orphaned at page top: '{first_few[:80]}'",
                    "Evidence_File": ev_file,
                    "Recommended_Fix": "Set 'cantSplit' property on question card table rows in Word XML",
                    "Status": "DETECTED"
                })

        # 4. Excessive Whitespace Anomaly
        word_count = len(text.strip().split())
        imgs_on_page = page.get_images()
        if word_count < 40 and len(imgs_on_page) == 0 and page_num > 1 and page_num < total_pages - 5:
            if not ("PART" in text and word_count < 25):
                issue_counter += 1
                ev_file = get_page_evidence("excessive_whitespace")
                issues.append({
                    "Issue_ID": f"ISSUE_{issue_counter:04d}",
                    "Severity": "LOW",
                    "Page_Number": page_num,
                    "Section": current_section,
                    "Question_Tag": q_tag_str,
                    "Issue_Type": "Excessive_Whitespace",
                    "Description": f"Page contains only {word_count} words and 0 images, indicating potential formatting gap",
                    "Evidence_File": ev_file,
                    "Recommended_Fix": "Review page break or collapse spacing before section",
                    "Status": "DETECTED"
                })

        # 5. Image Quality & Dimension Check (excluding bullet icons < 20pt)
        for img_info in imgs_on_page:
            xref = img_info[0]
            try:
                img_rects = page.get_image_rects(xref)
                for irect in img_rects:
                    w = irect.width
                    h = irect.height
                    # Skip bullet icons (< 22pt)
                    if w < 22 and h < 22:
                        continue
                    # Check unreadably small diagrams (between 22pt and 70pt)
                    if w < 70 or h < 35:
                        issue_counter += 1
                        ev_file = get_page_evidence("tiny_image")
                        issues.append({
                            "Issue_ID": f"ISSUE_{issue_counter:04d}",
                            "Severity": "HIGH",
                            "Page_Number": page_num,
                            "Section": current_section,
                            "Question_Tag": q_tag_str,
                            "Issue_Type": "Tiny_Image",
                            "Description": f"Embedded visual asset rendered at diminutive dimensions ({w:.1f}pt x {h:.1f}pt), likely unreadable",
                            "Evidence_File": ev_file,
                            "Recommended_Fix": "Enforce minimum rendering dimensions in build_docx image placement",
                            "Status": "DETECTED"
                        })
            except:
                pass

        # Sample representative pages (first 5, every 100th, and last 5)
        if page_num <= 5 or page_num % 100 == 0 or page_num >= total_pages - 5:
            samp_file = f"sampled_page_{page_num:04d}.png"
            pix = page.get_pixmap(dpi=100)
            pix.save(os.path.join(SAMPLED_DIR, samp_file))

    # Save VISUAL_QA_ISSUES.csv
    out_csv = os.path.join(AUDIT_DIR, "VISUAL_QA_ISSUES.csv")
    fieldnames = ["Issue_ID", "Severity", "Page_Number", "Section", "Question_Tag", "Issue_Type", "Description", "Evidence_File", "Recommended_Fix", "Status"]
    with open(out_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(issues)

    print(f"\nVisual & Layout Inspection Completed!")
    print(f"Total Issues Detected: {len(issues)}")
    sev_counts = {}
    for iss in issues:
        sev_counts[iss["Severity"]] = sev_counts.get(iss["Severity"], 0) + 1
    print(f"Severity Breakdown: {sev_counts}")
    print(f"Issues written to: {out_csv}")

if __name__ == "__main__":
    run_visual_and_layout_audit()
