#!/usr/bin/env python
"""
recover_missing_texts.py - Recover Question Text for the 26 Empty Questions
Extracts the exact question statement from original source PDFs for any question
whose text was empty or truncated in legacy extractions.
"""

import os
import sys
import csv
import re
import pymupdf

sys.stdout.reconfigure(encoding='utf-8')

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SOURCE_PDF_DIR = os.path.abspath(os.path.join(PROJECT_ROOT, ".."))
V6_PATH = os.path.join(PROJECT_ROOT, "02_MASTER_DATASET", "MASTER_QUESTION_DATASET_V6_AUDITED.csv")

PDF_MAP = {
    "2012": "EC2012.pdf",
    "2013": "EC2013.pdf",
    "2014": "EC2014.pdf",
    "2016": "EC2016.pdf",
    "2018": "18.pdf",
    "2024": "24.pdf",
    "2026": "26.pdf"
}

def recover_missing_texts():
    print("=" * 70)
    print("RECOVERING MISSING QUESTION TEXT FROM SOURCE PDFS")
    print("=" * 70)

    with open(V6_PATH, "r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    recovered_count = 0
    doc_cache = {}

    for r in rows:
        text = (r.get("question_text") or "").strip()
        # If empty or shorter than 15 chars, recover
        if len(text) < 15:
            qid = r["question_id"]
            year = r["year"]
            qnum_str = r["question_number"]
            qnum = int(qnum_str) if qnum_str.isdigit() else 1

            pdf_name = PDF_MAP.get(year)
            if not pdf_name:
                continue

            pdf_path = os.path.join(SOURCE_PDF_DIR, pdf_name)
            if not os.path.exists(pdf_path):
                continue

            if pdf_path not in doc_cache:
                doc_cache[pdf_path] = pymupdf.open(pdf_path)
            doc = doc_cache[pdf_path]

            # Determine search patterns
            # Note: For 2014+, if qnum > 10, search for both Q.qnum and Q.(qnum - 10)
            patterns = [
                rf"Q\.{qnum}\b", rf"Q\.\s*{qnum}\b", rf"Question Number\s*:\s*{qnum}\b",
                rf"Question\s+{qnum}\b", rf"Q\.No\.\s*{qnum}\b"
            ]
            if int(year) >= 2014 and qnum > 10:
                tech_num = qnum - 10
                patterns.extend([
                    rf"Q\.{tech_num}\b", rf"Q\.\s*{tech_num}\b", rf"Question Number\s*:\s*{tech_num}\b",
                    rf"Question\s+{tech_num}\b", rf"Q\.No\.\s*{tech_num}\b"
                ])

            found_text = ""
            for p_idx in range(len(doc)):
                page_text = doc[p_idx].get_text()
                for pat in patterns:
                    m = re.search(pat, page_text, re.IGNORECASE)
                    if m:
                        # Extract the snippet starting from the match
                        start_idx = m.start()
                        snippet = page_text[start_idx:start_idx + 600].strip()
                        if len(snippet) > len(found_text):
                            found_text = snippet

            if found_text:
                clean_snippet = re.sub(r"\s+", " ", found_text)
                r["question_text"] = clean_snippet
                recovered_count += 1
                print(f"  Recovered {qid} ({year} Q{qnum}): {clean_snippet[:80]}...")

    print(f"\nTotal Question Texts Recovered: {recovered_count}")

    # Write back to V6
    fieldnames = list(rows[0].keys())
    with open(V6_PATH, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Updated V6 dataset: {V6_PATH}")

if __name__ == "__main__":
    recover_missing_texts()
