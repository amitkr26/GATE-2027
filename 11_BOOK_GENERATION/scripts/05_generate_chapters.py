#!/usr/bin/env python
"""
05_generate_chapters.py - Modular Subject Blueprint Chapter Generator
Generates Markdown blueprint chapters for all 10 subjects into intermediate/.
"""

import os
import sys
import csv

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT_DIR = os.path.join(PROJECT_ROOT, "11_BOOK_GENERATION", "intermediate", "chapters")
WEIGHTAGE_CSV = os.path.join(PROJECT_ROOT, "HISTORICAL_WEIGHTAGE_ANALYSIS.csv")

def generate_chapters():
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(WEIGHTAGE_CSV, "r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        subj = r["subject_name"]
        slug = subj.lower().replace(" ", "_")
        path = os.path.join(OUT_DIR, f"{slug}_blueprint.md")
        with open(path, "w", encoding="utf-8") as out:
            out.write(f"# Subject Blueprint: {subj}\n\n")
            out.write(f"- Total Historical Questions: {r['total_questions']}\n")
            out.write(f"- Total Historical Marks: {r['total_marks']} ({r['mark_share_percentage']})\n")
            out.write(f"- Average Marks per Examination Paper: {r['average_marks_per_paper']}\n")
            out.write(f"- 5-Year Historical Trend: {r['historical_trend']}\n")
            out.write(f"- Strategic Importance Score: {r['strategic_importance_score']} / 100\n")
    print(f"Generated {len(rows)} subject chapters in {OUT_DIR}")

if __name__ == "__main__":
    generate_chapters()
