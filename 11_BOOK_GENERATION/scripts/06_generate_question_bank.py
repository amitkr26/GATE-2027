#!/usr/bin/env python
"""
06_generate_question_bank.py - Modular Subject Question Bank Generator
Generates modular question bank intermediate files by subject into intermediate/.
"""

import os
import sys
import csv
import collections

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT_DIR = os.path.join(PROJECT_ROOT, "11_BOOK_GENERATION", "intermediate", "question_bank")
TAXONOMY_PATH = os.path.join(PROJECT_ROOT, "11_BOOK_GENERATION", "02_TAXONOMY_AND_ARCHITECTURE", "01_PHASE20_MASTER_BOOK_TAXONOMY.csv")

def generate_qb():
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(TAXONOMY_PATH, "r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    by_subj = collections.defaultdict(list)
    for r in rows:
        by_subj[r["subject_name"]].append(r)

    for subj, qlist in by_subj.items():
        slug = subj.lower().replace(" ", "_")
        path = os.path.join(OUT_DIR, f"{slug}_pyq_bank.md")
        with open(path, "w", encoding="utf-8") as out:
            out.write(f"# Question Bank: {subj} ({len(qlist)} Questions)\n\n")
            for q in qlist:
                out.write(f"### [{q['book_question_tag']}] GATE EC {q['examination_year']} Q.{q['original_question_number']}\n")
                out.write(f"- Topic: {q['topic_name']}\n")
                out.write(f"- Marks: {q['marks']} | Type: {q['question_type']} | Answer: **{q['answer']}**\n\n")
    print(f"Generated {len(by_subj)} subject question bank files in {OUT_DIR}")

if __name__ == "__main__":
    generate_qb()
