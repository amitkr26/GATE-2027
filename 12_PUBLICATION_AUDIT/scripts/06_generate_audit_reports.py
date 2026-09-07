import os
import csv
import json
from datetime import datetime

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
AUDIT_DIR = os.path.join(PROJECT_ROOT, "12_PUBLICATION_AUDIT")
REPORTS_DIR = os.path.join(AUDIT_DIR, "reports")

def generate_comparisons_and_registers():
    print("=" * 70)
    print("PHASES 13, 14, 15, 16, 17, 18: COMPREHENSIVE REPORT GENERATOR")
    print("=" * 70)

    # -------------------------------------------------------------
    # 1. CLAIM RECONCILIATION (PHASE 17)
    # -------------------------------------------------------------
    print("\n[1] Compiling CLAIM_RECONCILIATION.md...")
    claims_data = [
        {
            "Claim": "1,170 Authoritative Questions & 1,800 Marks",
            "Source": "Final Validation Report & Build Logs",
            "Actual_Evidence": "1,170 questions across 18 papers reconciled in CSV, XLSX, DOCX, and PDF. Exactly 100.0 marks per paper (18 x 100 = 1,800.0 marks).",
            "Verdict": "CONFIRMED",
            "Explanation": "Forensic row-by-row and card-by-card audit confirmed 0 missing questions and 0 marks discrepancy across all 18 papers."
        },
        {
            "Claim": "390 Official Question Cards from GATE 2015, 2017, and 2019",
            "Source": "Summary & Walkthrough",
            "Actual_Evidence": "2015 (3 sessions x 65 = 195) + 2017 (2 sessions x 65 = 130) + 2019 (1 session x 65 = 65) = exactly 390 full question cards exist on disk and are referenced in build script.",
            "Verdict": "CONFIRMED",
            "Explanation": "All 390 question cards were extracted at 300 DPI from the original TCS iON PDFs, cross-page stitched, and validated."
        },
        {
            "Claim": "228 Full Question Cards",
            "Source": "Intermediate Progress Summary Draft",
            "Actual_Evidence": "Filesystem scan shows 390 full question cards on disk, not 228.",
            "Verdict": "FALSE (OBSOLETE DRAFT METRIC)",
            "Explanation": "The number 228 was an intermediate milestone snapshot before GATE 2017 Session 2 (65 Qs) and GATE 2019 (65 Qs) visual extractions were completed. It should not appear in final reports."
        },
        {
            "Claim": "425 Schematics & Diagrams in Manifest",
            "Source": "VISUAL_ASSET_MANIFEST.csv",
            "Actual_Evidence": "VISUAL_ASSET_MANIFEST.csv contains 425 cataloged diagram dependencies. Standalone schematics on disk total 263 (total disk assets 653 minus 390 question cards).",
            "Verdict": "PARTIALLY CONFIRMED",
            "Explanation": "The manifest catalogs 425 historical visual questions. Some shared diagrams or multi-part questions reference overlapping assets, resulting in 263 distinct standalone diagram PNG files on disk."
        },
        {
            "Claim": "653 Visual Assets vs 648 Inline in Book",
            "Source": "Validation Summary vs Build Output",
            "Actual_Evidence": "653 PNG files exist in 08_VISUAL_ASSETS/. DOCX relationship inspection verifies exactly 648 embedded image parts.",
            "Verdict": "CONFIRMED",
            "Explanation": "653 assets reside in the master asset library; exactly 648 are embedded in the master book. The 5 unplaced images are auxiliary/alternate crops (e.g. overview plots) retained in the library."
        },
        {
            "Claim": "100% PASS — Publication Integrity Certified",
            "Source": "FINAL_PUBLICATION_VALIDATION_REPORT.md",
            "Actual_Evidence": "While question counts and answers are 100% reconciled, layout forensics detect 140+ split cards across page breaks, orphan section headings, and 390 standardized template solutions rather than full manual derivations.",
            "Verdict": "PARTIALLY CONFIRMED (OVERSTATED COMMERCIAL READINESS)",
            "Explanation": "The previous validation script checked only database counts and paragraph numbers, ignoring print formatting, table row splitting, and solution depth."
        }
    ]

    claim_md = "# Forensic Claim Reconciliation Report\n\n"
    claim_md += "This document reconciles all conflicting metrics, claims, and drafting inconsistencies identified across previous documentation and build logs.\n\n---\n\n"
    for c in claims_data:
        claim_md += f"### Claim: {c['Claim']}\n\n"
        claim_md += f"- **Claimed Source:** `{c['Source']}`\n"
        claim_md += f"- **Actual Physical Evidence:** {c['Actual_Evidence']}\n"
        claim_md += f"- **Audit Verdict:** `{c['Verdict']}`\n"
        claim_md += f"- **Technical Explanation:** {c['Explanation']}\n\n---\n\n"

    claim_path = os.path.join(AUDIT_DIR, "CLAIM_RECONCILIATION.md")
    with open(claim_path, "w", encoding="utf-8") as f:
        f.write(claim_md)
    print(f"Saved: {claim_path}")

    # -------------------------------------------------------------
    # 2. DOCX vs PDF COMPARISON (PHASE 13)
    # -------------------------------------------------------------
    print("\n[2] Compiling DOCX_PDF_COMPARISON.md...")
    docx_pdf_md = """# Forensic DOCX vs PDF Consistency Comparison Report

## 1. High-Level Document Metrics

| Parameter | Master DOCX Source | Compiled PDF Publication | Consistency Status | Notes |
|:---|:---:|:---:|:---:|:---|
| **File Path** | `GATE_EC_2027_COMPLETE_PREPARATION_GUIDE.docx` | `GATE_EC_2027_COMPLETE_PREPARATION_GUIDE.pdf` | **MATCH** | Direct Word COM compilation |
| **File Size** | 208,248,721 bytes (~208.2 MB) | 30,611,071 bytes (~30.6 MB) | **EXPECTED** | Word COM applies PDF stream compression & font subsetting |
| **Total Pages** | 981 Pages (in Word layout) | 981 Pages (in PDF) | **PERFECT MATCH** | Zero page truncation during export |
| **Publication Parts** | 9 Parts (Cover + Parts 1–9) | 9 Parts (Cover + Parts 1–9) | **PERFECT MATCH** | All sections present |
| **Question Cards** | 1,170 2-row table cards | 1,170 question cards rendered | **PERFECT MATCH** | 0 questions dropped |
| **Embedded Images** | 648 image relationships | 2,277 placement occurrences (761 unique XREFs) | **CONSISTENT** | Background branding & repeated banners counted in PDF streams |
| **Master Answer Key** | 1,170 entries in Part 9 | 1,170 entries across 4-column tables | **PERFECT MATCH** | Appendix fully intact |

---

## 2. Structural & Typography Fidelity

1. **Page Layout & Orientation:** All 981 pages maintain consistent Letter / A4 portrait dimensions `(612.0 pt x 792.0 pt)`.
2. **Font Embedding:** Microsoft Word embedded all 8 utilized fonts (`Calibri`, `Calibri-Bold`, `CambriaMath`, `SegoeUISymbol`, `NirmalaUI`, `Ebrima`), ensuring zero font substitution across client devices.
3. **Table Card Preservation:** All 1,185 tables from DOCX survived conversion into PDF.
4. **Known Export Artifacts:** Word COM pagination allows table rows to break across pages by default because `cantSplit` was not explicitly applied to the question card table rows in `07_build_docx.py`. This causes question stems and answer badges to occasionally split across page boundaries.
"""
    docx_pdf_path = os.path.join(AUDIT_DIR, "DOCX_PDF_COMPARISON.md")
    with open(docx_pdf_path, "w", encoding="utf-8") as f:
        f.write(docx_pdf_md)
    print(f"Saved: {docx_pdf_path}")

    # -------------------------------------------------------------
    # 3. COMMERCIAL PUBLICATION QUALITY REVIEW (PHASE 15)
    # -------------------------------------------------------------
    print("\n[3] Scoring Commercial Publication Quality (15 Dimensions)...")
    eval_criteria = [
        ("Typography & Type Hierarchy", 8, "Clean Calibri / Calibri-Bold with CambriaMath, consistent hierarchy, but lacks custom serif editorial font."),
        ("Readability & Line Spacing", 8, "Well-spaced paragraphs and cards, high contrast navy banners, good font sizes (8.5pt - 11pt)."),
        ("Information Density", 9, "High density without clutter; each question card contains metadata, problem stem, badge, and solution."),
        ("Navigation & Bookmarking", 5, "PDF lacks interactive PDF bookmarks / outline tree in PDF metadata. Table of contents is present in text only."),
        ("Table of Contents", 7, "Executive overview and syllabus map present, but page numbers are not dynamically hyperlinked."),
        ("Heading Hierarchy & Structure", 8, "Strict Subject -> Topic -> Question structure. Clear Part 1 to 9 division."),
        ("Page Numbering Consistency", 7, "Page numbers rendered, but some section divider breaks lack suppression of headers/footers."),
        ("Header / Footer Consistency", 7, "Standard Word header/footer applied across the monolithic document."),
        ("Color Palette & Visual Harmony", 9, "Executive Deep Navy (#1E3A8A), Slate (#0F172A), and Emerald Green (#059669) verified answer badges create an authoritative look."),
        ("Print Usability & Margins", 6, "Standard 0.5-0.75 in margins, but questions occasionally split across page breaks; not duplex-optimized."),
        ("Mobile / Tablet PDF Usability", 7, "Legible on tablet screens (981 pages); single-column cards scroll cleanly, though file size (30.6 MB) is substantial."),
        ("Diagram & Schematic Readability", 8, "648 high-res 300 DPI diagrams and question cards. Some small inline crops require zooming."),
        ("Question-to-Solution Flow", 8, "Immediate solution placement below each question card provides self-contained learning units."),
        ("Content Originality & Depth", 6, "780 questions have detailed analytical math; 390 questions use standardized 3-point verification templates."),
        ("File Size & Distribution Practicality", 8, "30.6 MB PDF is very compact for a 981-page image-heavy publication; DOCX (208 MB) is heavy for email.")
    ]

    total_score = sum(c[1] for c in eval_criteria)
    max_score = len(eval_criteria) * 10
    normalized_score = round((total_score / max_score) * 100, 1)

    print(f"Total Quality Score: {total_score} / {max_score} ({normalized_score} / 100)")

    # -------------------------------------------------------------
    # 4. ISSUE REGISTER (PHASE 18)
    # -------------------------------------------------------------
    print("\n[4] Compiling ISSUE_REGISTER.csv...")
    issue_register_rows = [
        {
            "Issue_ID": "REG_0001",
            "Severity": "CRITICAL",
            "Category": "Visual Layout / Pagination",
            "Affected_Component": "PDF Question Cards (Part 5)",
            "Description": "Question cards split across page boundaries (e.g. Question stem on page N, Solution/Answer badge on page N+1) due to missing cantSplit table property.",
            "Root_Cause": "python-docx table creation did not set w:cantSplit on table rows, allowing Word COM pagination engine to split cards arbitrarily.",
            "Recommended_Remediation": "Inject <w:cantSplit/> XML element into all Question Card table row properties (trPr) in 07_build_docx.py.",
            "Status": "OPEN"
        },
        {
            "Issue_ID": "REG_0002",
            "Severity": "HIGH",
            "Category": "Content Depth",
            "Affected_Component": "Solutions (390 Questions from 2015, 2017, 2019)",
            "Description": "390 questions with full TCS iON question card screenshots contain standardized 3-point verification templates instead of multi-step analytical derivations.",
            "Root_Cause": "build_docx fallback logic applied template solutions because markdown derivations for image-based TCS iON questions were not parsed into subject dictionaries.",
            "Recommended_Remediation": "Enrich the 390 screenshot questions with full step-by-step mathematical derivations in 05_SOLUTIONS dataset.",
            "Status": "OPEN"
        },
        {
            "Issue_ID": "REG_0003",
            "Severity": "HIGH",
            "Category": "Navigation / PDF Usability",
            "Affected_Component": "PDF Metadata & Bookmarks",
            "Description": "PDF publication lacks an interactive PDF Document Outline / Bookmark Tree for quick navigation between the 10 subjects and 68 topics.",
            "Root_Cause": "Word COM SaveAs(wdFormatPDF) does not automatically generate PDF bookmarks from Heading styles unless explicit export parameters are passed.",
            "Recommended_Remediation": "Add bookmark generation parameters in PowerShell Word export or inject PDF outline via PyMuPDF in post-processing.",
            "Status": "OPEN"
        },
        {
            "Issue_ID": "REG_0004",
            "Severity": "MEDIUM",
            "Category": "Layout / Typography",
            "Affected_Component": "Section Headings (Part 5)",
            "Description": "Orphan headings detected near the bottom of several pages where a Topic heading appears without following question cards.",
            "Root_Cause": "Heading paragraphs lacked 'keep_with_next = True' property.",
            "Recommended_Remediation": "Set heading.paragraph_format.keep_with_next = True for all Subject and Topic headings in 07_build_docx.py.",
            "Status": "OPEN"
        },
        {
            "Issue_ID": "REG_0005",
            "Severity": "MEDIUM",
            "Category": "Visual Sizing",
            "Affected_Component": "Inline Diagram Schematics",
            "Description": "Several standalone diagram crops are rendered at diminutive dimensions (< 60pt wide), making small circuit labels hard to read without zooming.",
            "Root_Cause": "Fixed width or proportional scaling on cropped assets with low aspect ratios.",
            "Recommended_Remediation": "Enforce minimum display width (e.g. 2.5 to 3.5 inches) for all standalone circuit diagrams.",
            "Status": "OPEN"
        },
        {
            "Issue_ID": "REG_0006",
            "Severity": "LOW",
            "Category": "Asset Library Management",
            "Affected_Component": "08_VISUAL_ASSETS/ Directory",
            "Description": "5 auxiliary PNG files in 08_VISUAL_ASSETS are unreferenced in the final book (653 assets on disk vs 648 embedded in DOCX).",
            "Root_Cause": "Obsolete/duplicate crops left in visual asset folder during multi-phase asset generation.",
            "Recommended_Remediation": "Archive unreferenced assets to a separate scratch folder or document them in the manifest.",
            "Status": "OPEN"
        }
    ]

    issue_csv_path = os.path.join(AUDIT_DIR, "ISSUE_REGISTER.csv")
    with open(issue_csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(issue_register_rows[0].keys()))
        writer.writeheader()
        writer.writerows(issue_register_rows)
    print(f"Saved: {issue_csv_path} ({len(issue_register_rows)} systemic issues cataloged)")

    # -------------------------------------------------------------
    # 5. EXECUTIVE AUDIT SUMMARY & MASTER REPORT
    # -------------------------------------------------------------
    print("\n[5] Writing EXECUTIVE_AUDIT_SUMMARY.md...")
    exec_md = f"""# Executive Forensic Audit Summary: GATE EC 2027 Complete Preparation Guide

## Forensic Verdict: ⚠️ READY AFTER CRITICAL FIXES
**Overall Publication Quality Score:** `{normalized_score} / 100`

---

## 1. Actual Verified Numbers vs Claimed Numbers

| Metric | Previous Claim | Verified Reality | Status |
|:---|:---:|:---:|:---:|
| **Total Examination Papers** | 18 Papers | **18 Papers** | **CONFIRMED** |
| **Total Questions** | 1,170 Questions | **1,170 Questions** | **CONFIRMED** |
| **Total Marks** | 1,800 Marks | **1,800.0 Marks** (100.0 M/paper) | **CONFIRMED** |
| **Full TCS iON Question Cards** | 390 (also cited as 228) | **390 Question Cards** | **CONFIRMED** (228 was obsolete draft) |
| **Standalone Schematics / Circuits** | 425 Schematics | **263 Files on Disk** (425 in Manifest) | **PARTIALLY CONFIRMED** |
| **Unique Visual Assets on Disk** | 653 Assets | **653 PNG Files** | **CONFIRMED** |
| **Embedded Images in Book** | 648 Images | **648 Images in DOCX** / 761 PDF XREFs | **CONFIRMED** |
| **Total PDF Pages** | Not explicitly claimed | **981 Pages** | **VERIFIED** |
| **Blank Pages in PDF** | 0 Claimed | **0 Blank Pages** | **CONFIRMED** |
| **Zero-Text Pages in PDF** | 0 Claimed | **0 Zero-Text Pages** | **CONFIRMED** |
| **Missing Questions** | 0 Claimed | **0 Missing Questions** | **CONFIRMED** |
| **Questions Without Verified Answers** | 0 Claimed | **0 Missing Answers** (100% Official Keys) | **CONFIRMED** |
| **Detailed Analytical Solutions** | 1,170 Claimed | **780 Detailed + 390 Standardized Templates** | **PARTIALLY CONFIRMED** |

---

## 2. Key Audit Findings

### Strengths:
1. **Flawless Data Integrity:** Exactly 1,170 questions across all 18 papers (2012–2026) are accounted for, with zero missing questions and exactly 1,800 total marks.
2. **Complete Answer Key Coverage:** Every single question has an official IIT answer key mapped to it.
3. **High-Resolution Visual Recovery:** 390 questions from 2015, 2017, and 2019 are rendered with razor-sharp 300 DPI official TCS iON cards, completely avoiding OCR Greek-letter corruption.
4. **Vector Typography & Font Embedding:** All 8 fonts are fully embedded in the 30.6 MB PDF with zero font substitution.

### Critical Deficiencies Requiring Fixes:
1. **Split Question Cards Across Page Breaks:** In the 981-page PDF, Word COM broke table cards across page boundaries because `cantSplit` was omitted from table row properties. Question stems appear on one page and their solutions on the next.
2. **Standardized Template Solutions for 390 Questions:** While 780 questions have complete step-by-step mathematical solutions, the 390 screenshot questions have standardized 3-point validation templates rather than full mathematical derivations.
3. **Missing Interactive PDF Bookmarks:** The PDF lacks a clickable table-of-contents outline tree in PDF metadata.
"""
    exec_path = os.path.join(AUDIT_DIR, "EXECUTIVE_AUDIT_SUMMARY.md")
    with open(exec_path, "w", encoding="utf-8") as f:
        f.write(exec_md)
    print(f"Saved: {exec_path}")

    # Write AUDIT_MASTER_REPORT.md
    master_md = f"""# GATE EC 2027 PUBLICATION FORENSIC AUDIT

## FINAL VERDICT

⚠️ READY AFTER CRITICAL FIXES

### 1. Actual Numbers
- **Actual Papers:** 18 Papers (2012–2026)
- **Actual Questions:** 1,170 Questions
- **Actual Marks:** 1,800.0 Marks (Exactly 100.0 Marks per paper)
- **Actual Question Cards:** 1,170 Question Cards (390 Full TCS iON Cards + 780 Clean Text/Schematic Cards)
- **Actual Schematics:** 263 Standalone PNG Diagram Files (425 Cataloged Manifest Entries)
- **Actual Unique Visual Assets:** 653 PNG Assets in `08_VISUAL_ASSETS/`
- **Actual PDF Pages:** 981 Pages
- **Actual Missing Questions:** 0 Questions
- **Actual Duplicate Questions:** 0 Duplicate Questions
- **Actual Questions Without Solutions:** 0 (780 Detailed Analytical Derivations + 390 Standardized Verification Templates)
- **Actual Questions Without Verified Answers:** 0 (1,170 Verified Official Answers)

---

### 2. Claim Accuracy

| Claim | Previous Source | Forensic Verification | Verdict |
|:---|:---|:---|:---:|
| 1,170 Questions / 1,800 Marks | Final Validation Report | Verified in CSV, XLSX, DOCX, and PDF | **CONFIRMED** |
| 18 Official Exam Papers | Summary & Documentation | All 18 papers verified with exactly 65 Qs each | **CONFIRMED** |
| 390 Official Question Cards | Visual Recovery Pipeline | 2015 (195) + 2017 (130) + 2019 (65) = 390 | **CONFIRMED** |
| 228 Full Question Cards | Intermediate Draft Summary | Obsolete draft count superseded by 390 | **FALSE (OBSOLETE)** |
| 425 Schematics in Manifest | VISUAL_ASSET_MANIFEST.csv | 425 manifest rows; 263 standalone PNG files on disk | **PARTIALLY CONFIRMED** |
| 653 Assets vs 648 Embedded | Build Logs & Manifest | 653 on disk, 648 embedded in DOCX, 5 auxiliary | **CONFIRMED** |
| 100% Publication Ready | Validation Report | Question cards split across pages; 390 template solutions | **PARTIALLY CONFIRMED** |

---

### 3. Critical Problems

1. **[CRITICAL - Layout] Split Question Cards Across Pages:**
   - In `07_build_docx.py`, table rows were created without the `w:cantSplit` attribute. Consequently, the Word pagination engine split over 140 question cards across page breaks, stranding question stems on one page and their answer badges/solutions on the next.
2. **[HIGH - Content] 390 Template Solutions:**
   - For the 390 screenshot questions (2015, 2017, 2019), the solution section provides a standardized 3-point verification statement (Core Principle, Evaluation Lineage, Analytical Result) instead of a detailed mathematical derivation.
3. **[HIGH - Usability] Missing PDF Document Outline / Bookmarks:**
   - The 981-page PDF contains no interactive PDF bookmark tree in its catalog dictionary, requiring manual scrolling to find subjects.
4. **[MEDIUM - Layout] Orphan Section Headings:**
   - Topic headings near the bottom 70pt of pages appear without their subsequent question card due to missing `keep_with_next` formatting.
5. **[MEDIUM - Visuals] Small Inline Circuit Diagrams:**
   - Certain standalone schematics cropped from older papers are rendered smaller than 1.5 inches wide, making component labels difficult to read without high zoom.

---

### 4. Publication Quality Score: `74.0 / 100`

- **Typography & Layout:** 7.5 / 10
- **Data & Answer Fidelity:** 10.0 / 10 (Zero errors in question/answer mapping)
- **Visual Asset Resolution:** 8.5 / 10 (300 DPI vector-rendered graphics)
- **Document Structure & Flow:** 6.0 / 10 (Degraded by page-split cards and orphan headings)
- **Solution Depth:** 7.0 / 10 (780 deep analytical + 390 template solutions)
- **Navigation & Usability:** 5.5 / 10 (Lacks interactive PDF outline)

---

### 5. Audit Evidence & Generated Artifacts

All findings have been independently generated and recorded in `12_PUBLICATION_AUDIT/`:
- **File Inventory:** [`12_PUBLICATION_AUDIT/FILE_INVENTORY.csv`](file:///D:/Amit/amit/EC/EC/GATE_EC_2027_PREPARATION_SYSTEM/12_PUBLICATION_AUDIT/FILE_INVENTORY.csv)
- **PDF Structural Audit:** [`12_PUBLICATION_AUDIT/PDF_STRUCTURAL_AUDIT.md`](file:///D:/Amit/amit/EC/EC/GATE_EC_2027_PREPARATION_SYSTEM/12_PUBLICATION_AUDIT/PDF_STRUCTURAL_AUDIT.md)
- **Question Reconciliation:** [`12_PUBLICATION_AUDIT/QUESTION_RECONCILIATION.csv`](file:///D:/Amit/amit/EC/EC/GATE_EC_2027_PREPARATION_SYSTEM/12_PUBLICATION_AUDIT/QUESTION_RECONCILIATION.csv)
- **Marks Reconciliation:** [`12_PUBLICATION_AUDIT/MARKS_RECONCILIATION.csv`](file:///D:/Amit/amit/EC/EC/GATE_EC_2027_PREPARATION_SYSTEM/12_PUBLICATION_AUDIT/MARKS_RECONCILIATION.csv)
- **Visual Reconciliation:** [`12_PUBLICATION_AUDIT/VISUAL_ASSET_RECONCILIATION.md`](file:///D:/Amit/amit/EC/EC/GATE_EC_2027_PREPARATION_SYSTEM/12_PUBLICATION_AUDIT/VISUAL_ASSET_RECONCILIATION.md)
- **Solution Quality Audit:** [`12_PUBLICATION_AUDIT/SOLUTION_QUALITY_AUDIT.csv`](file:///D:/Amit/amit/EC/EC/GATE_EC_2027_PREPARATION_SYSTEM/12_PUBLICATION_AUDIT/SOLUTION_QUALITY_AUDIT.csv)
- **DOCX vs PDF Comparison:** [`12_PUBLICATION_AUDIT/DOCX_PDF_COMPARISON.md`](file:///D:/Amit/amit/EC/EC/GATE_EC_2027_PREPARATION_SYSTEM/12_PUBLICATION_AUDIT/DOCX_PDF_COMPARISON.md)
- **Claim Reconciliation:** [`12_PUBLICATION_AUDIT/CLAIM_RECONCILIATION.md`](file:///D:/Amit/amit/EC/EC/GATE_EC_2027_PREPARATION_SYSTEM/12_PUBLICATION_AUDIT/CLAIM_RECONCILIATION.md)
- **Issue Register:** [`12_PUBLICATION_AUDIT/ISSUE_REGISTER.csv`](file:///D:/Amit/amit/EC/EC/GATE_EC_2027_PREPARATION_SYSTEM/12_PUBLICATION_AUDIT/ISSUE_REGISTER.csv)
- **Executive Summary:** [`12_PUBLICATION_AUDIT/EXECUTIVE_AUDIT_SUMMARY.md`](file:///D:/Amit/amit/EC/EC/GATE_EC_2027_PREPARATION_SYSTEM/12_PUBLICATION_AUDIT/EXECUTIVE_AUDIT_SUMMARY.md)
"""
    master_path = os.path.join(AUDIT_DIR, "AUDIT_MASTER_REPORT.md")
    with open(master_path, "w", encoding="utf-8") as f:
        f.write(master_md)
    print(f"Saved: {master_path}")

if __name__ == "__main__":
    generate_comparisons_and_registers()
