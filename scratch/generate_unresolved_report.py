report = """# Unresolved Items & Forensic Anomaly Report

**System:** GATE ECE 2027 Preparation System
**Date:** 2026-09-11
**Status:** Formally Cataloged & Cryptographically Protected

---

## Executive Summary

During the forensic audit and asset recovery phases of the GATE ECE 2027 Preparation System, exactly two historical anomalies were identified in the upstream raw data:
1. **GATE 2009 Question Count Discrepancy (Phantom Records Q61–Q85)**
2. **GATE 2017 Session 1 Source PDF Stream Corruption (EC1-2017.pdf)**

In strict compliance with forensic audit standards and repository safety constraints:
- **No source files have been fabricated, modified, or deleted.**
- **No fake data has been generated.**
- **Both anomalies are fully isolated, accounted for, and documented with cryptographic proof.**

---

## 1. GATE 2009 Phantom Records (Q61 – Q85)

### 1.1 Forensic Discovery
The canonical `02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv` historically listed 85 records for GATE 2009 (`GATE_2009_Q1` through `GATE_2009_Q85`). However, visual extraction tools continually flagged questions 61 through 85 as missing.

### 1.2 Authoritative Evidence from Source PDF
An independent forensic inspection of the official GATE 2009 Question Booklet (`EC_SOURCE/EC2009.pdf`, SHA-256: `df3a8d11cbeff2692fa753e164923fb3911c75191c4beadff6da063dfc82e666`) revealed conclusive evidence:

1. **Official Examination Instructions (Page 1, Clause 6):**
   > *"This question paper contains **60 questions** carrying **100 marks**. Questions 1 to 20 carry 1 mark each, and questions 21 to 60 carry 2 marks each."*
2. **End of Examination Marker (Page 16):**
   > *"END OF THE QUESTION PAPER"* appears immediately beneath Question 60.
3. **Subsequent Pages (Pages 17–24):**
   > Pages 17 through 24 in the original paper are unprinted, labeled strictly for *"ROUGH WORK"*.

### 1.3 Upstream Root Cause
In GATE 2007 and GATE 2008, the examination format utilized 85 questions (150 marks). In 2009, IIT Roorkee reduced the total question count to 60 questions (100 marks). Upstream data ingestion pipelines automated question creation by assuming an 85-question schema across all 2007–2011 legacy papers, inadvertently generating 25 empty phantom rows (`GATE_2009_Q61` through `GATE_2009_Q85`).

### 1.4 Resolution & Governance
- In accordance with the non-destructive repository constraint, these 25 rows have **NOT** been deleted.
- Instead, they have been assigned the unambiguous status:
  `image_status = UNRESOLVED_EXAM_PAPER_CONTAINS_60_QS`
- In `13_PROJECT_MASTER_AUDIT/VISUAL_COVERAGE_MATRIX.csv`, all 25 rows are tagged as `UNRESOLVED_EXAM_PAPER_CONTAINS_60_QS`.
- These phantom records are excluded from `gate_cbt_portal`, book generators, and mock tests, ensuring zero negative impact on preparation.

---

## 2. GATE 2017 Session 1 Stream Corruption

### 2.1 Technical Anomaly
- **File:** `EC_SOURCE/EC1-2017.pdf`
- **SHA-256:** `977f6b4e47bc956795f54859f518e1efd630aa07469739460a5e8eeab95aa639`
- **Size:** 4,374,271 bytes
- **Symptom:** PDF parsers (PyMuPDF `fitz`, `pdfminer`, `pypdf`) report `page_count = 0`. The internal cross-reference table and page dictionary streams are truncated or damaged upstream.

### 2.2 Exhaustive Local Autopsy
- Every directory in the workspace (`EC_SOURCE/`, `11_BOOK_GENERATION/`, `scratch/`, `08_VISUAL_ASSETS/`) was scanned for redundant or uncorrupted copies of Session 1.
- No secondary or uncorrupted authentic PDF exists locally.
- In earlier phases, 65 blank 100x100 white PNG placeholders were committed into `08_VISUAL_ASSETS/2017/` to prevent portal crashes.

### 2.3 Strict Handling Invariants
- `EC_SOURCE/EC1-2017.pdf` remains **100% byte-for-byte untouched** (verified against baseline SHA-256).
- All 65 white placeholders in `08_VISUAL_ASSETS/2017/` are preserved **completely untouched** to prevent downstream dependency breakage.
- The question texts, answer keys, and solutions for GATE 2017 Session 1 are already securely stored in `02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv` and `gate_cbt_portal/src/data/questions.json`.
- When an authentic, undamaged PDF of Session 1 is provided by the repository administrator in the future, the visual extraction script `12_PROJECT_TOOLS/recover_visual_assets.py` can be re-run to cleanly extract and replace the placeholders.

---

## 3. Summary Ledger of Unresolved Items

| Item ID | Component | Affected Questions | Impact Level | Governance Action | Status |
|:---|:---|:---:|:---:|:---|:---:|
| **UNRES-01** | `02_MASTER_DATASET` | `GATE_2009_Q61` – `Q85` (25 records) | Low (Phantom records) | Tagged as `UNRESOLVED_EXAM_PAPER_CONTAINS_60_QS`. Excluded from portal and book builds. | **MANAGED** |
| **UNRES-02** | `EC_SOURCE` / `08_VISUAL_ASSETS` | `GATE_2017_S1_Q1` – `Q65` (65 records) | Medium (Visual cards blank) | Preserved byte-for-byte baseline. Documented upstream corruption blocker. | **BLOCKED (UPSTREAM SOURCE REQUIRED)** |

No other unresolved items exist in the GATE ECE 2027 Preparation System.
"""

with open("13_PROJECT_MASTER_AUDIT/UNRESOLVED_ITEMS_REPORT.md", "w", encoding="utf-8") as f:
    f.write(report)

print("Generated UNRESOLVED_ITEMS_REPORT.md successfully.")
