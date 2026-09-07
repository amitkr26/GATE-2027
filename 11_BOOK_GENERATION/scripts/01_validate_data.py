#!/usr/bin/env python
"""
01_validate_data.py - Validate canonical datasets, question reconciliation, 
and source PDF integrity for GATE EC 2027 Preparation System.
"""

import os
import sys
import csv
import json
import collections

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SOURCE_PDF_DIR = os.path.abspath(os.path.join(PROJECT_ROOT, ".."))
MASTER_V5_PATH = os.path.join(PROJECT_ROOT, "02_MASTER_DATASET", "MASTER_QUESTION_DATASET_V5_CANDIDATE.csv")
TAXONOMY_PATH = os.path.join(PROJECT_ROOT, "11_BOOK_GENERATION", "02_TAXONOMY_AND_ARCHITECTURE", "01_PHASE20_MASTER_BOOK_TAXONOMY.csv")
OUT_JSON = os.path.join(PROJECT_ROOT, "11_BOOK_GENERATION", "intermediate", "dataset_validation_summary.json")

def validate():
    print("=" * 70)
    print("STEP 1: CANONICAL DATASET AND SOURCE INTEGRITY VALIDATION")
    print("=" * 70)

    # 1. Check Source PDFs
    print(f"\n[1] Checking Level 1 Source PDFs in: {SOURCE_PDF_DIR}")
    if not os.path.exists(SOURCE_PDF_DIR):
        raise FileNotFoundError(f"Source PDF directory missing: {SOURCE_PDF_DIR}")
    
    pdfs = [f for f in os.listdir(SOURCE_PDF_DIR) if f.lower().endswith(".pdf")]
    print(f"    Total PDFs located: {len(pdfs)}")
    expected_pdfs = [
        "EC2012.pdf", "EC2013.pdf", "EC2014.pdf", "EC2015.pdf", "EC2016.pdf",
        "EC1-2017.pdf", "EC2-2017.pdf", "EC2018.pdf", "EC2019.pdf", "EC2020.pdf",
        "EC2021.pdf", "EC2022.pdf", "EC2023.pdf", "EC2024.pdf",
        "18.pdf", "19.pdf", "20.pdf", "21.pdf", "22.pdf", "23.pdf", "24.pdf", "25.pdf", "26.pdf"
    ]
    missing_pdfs = [p for p in expected_pdfs if p not in pdfs]
    if missing_pdfs:
        print(f"    WARNING: Some expected PDFs missing: {missing_pdfs}")
    else:
        print("    PASS: All critical historical papers accounted for.")

    # 2. Check Master V5 Dataset
    print(f"\n[2] Checking Authoritative Dataset V5: {MASTER_V5_PATH}")
    if not os.path.exists(MASTER_V5_PATH):
        raise FileNotFoundError(f"Master V5 dataset missing: {MASTER_V5_PATH}")
    
    with open(MASTER_V5_PATH, "r", encoding="utf-8") as f:
        reader = list(csv.DictReader(f))
    
    v5_count = len(reader)
    print(f"    Master V5 Question Count: {v5_count}")
    if v5_count != 1170:
        raise ValueError(f"Expected 1170 questions in V5 dataset, found {v5_count}!")
    print("    PASS: Canonical question count exactly 1,170.")

    # Check uniqueness of question_ids
    qids = [r["question_id"] for r in reader]
    q_counts = collections.Counter(qids)
    duplicates = [q for q, c in q_counts.items() if c > 1]
    if duplicates:
        raise ValueError(f"Duplicate question IDs in V5 dataset: {duplicates}")
    print("    PASS: All 1,170 question IDs are unique.")

    # Check answers
    missing_answers = [r["question_id"] for r in reader if not r.get("answer", "").strip()]
    print(f"    Missing answers: {len(missing_answers)}")

    # 3. Check Phase 20 Master Taxonomy
    print(f"\n[3] Checking Phase 20 Master Book Taxonomy: {TAXONOMY_PATH}")
    if not os.path.exists(TAXONOMY_PATH):
        raise FileNotFoundError(f"Taxonomy file missing: {TAXONOMY_PATH}")
    
    with open(TAXONOMY_PATH, "r", encoding="utf-8") as f:
        tax_rows = list(csv.DictReader(f))
    
    tax_count = len(tax_rows)
    print(f"    Taxonomy Question Count: {tax_count}")
    if tax_count != 1170:
        raise ValueError(f"Expected 1170 questions in taxonomy, found {tax_count}!")
    print("    PASS: Taxonomy matches canonical 1,170 question count.")

    # Breakdown by subject
    subj_counter = collections.Counter(r["subject_name"] for r in tax_rows)
    print("\n[4] Subject Breakdown (Phase 20 Taxonomy):")
    for subj, c in sorted(subj_counter.items()):
        print(f"    - {subj:28}: {c:4} questions")
    
    # Visual classifications
    visual_counter = collections.Counter(r["visual_classification"] for r in tax_rows)
    print("\n[5] Visual Classifications:")
    for vc, c in sorted(visual_counter.items()):
        print(f"    - {vc:30}: {c:4} questions")
    
    visual_total = sum(c for vc, c in visual_counter.items() if vc != "CLASS_V1_TEXT_ONLY")
    print(f"    Total Visual Questions Dependent on Diagrams: {visual_total}")

    summary = {
        "status": "PASS",
        "total_source_pdfs": len(pdfs),
        "canonical_question_count": v5_count,
        "taxonomy_question_count": tax_count,
        "unique_questions": len(set(qids)),
        "missing_answers_count": len(missing_answers),
        "visual_dependent_count": visual_total,
        "subject_breakdown": dict(subj_counter),
        "visual_breakdown": dict(visual_counter)
    }

    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    
    print(f"\nSaved validation summary to: {OUT_JSON}")
    print("=" * 70)
    print("DATA VALIDATION COMPLETED SUCCESSFULLY")
    print("=" * 70)
    return summary

if __name__ == "__main__":
    validate()
