# Phase 2 Initial Forensic Audit Report
## GATE EC 2027 Preparation Intelligence System

**Audit Date:** September 2026  
**Auditor Role:** Senior Examination Data Architect, PDF Forensics Specialist & Quality Assurance Lead  
**Working Directory:** `D:\Amit\amit\EC\EC\GATE_EC_2027_PREPARATION_SYSTEM\`  
**Protected Source Archive:** `D:\Amit\amit\EC\EC\`  

---

## 1. Executive Summary & Core Verdict

The previous build produced a massive publication (`GATE_EC_2027_COMPLETE_PREPARATION_GUIDE.docx` at 60.3 MB and `.pdf` at 22.5 MB) that successfully compiled 1,170 question cards and 361 high-resolution images. However, an independent forensic investigation into the underlying data reveals **two critical systemic flaws** that invalidate any claim of final certification:

1. **Massive Taxonomy Pollution (The Networks Anomaly):**  
   The reported claim that *Networks carries 306 questions (25.17% of all historical marks)* is **forensically false**. Exactly **244 questions** were blindly assigned to `Networks -> Basic Circuit Analysis & Laws` with the identical concept string `"Node Voltage & Mesh Current Formulations"`. Forensic inspection proves these questions actually belong to Control Systems, Communications, Analog Circuits, Digital Circuits, EDC, EMT, and Mathematics.
2. **False Assumptions on 2017 and Numbering Logic:**  
   - The 10 "unrecoverable" local visual questions failed because post-2014 GATE papers number technical questions as Q1–Q55 following 10 GA questions (e.g., Q57 in the dataset is printed as `Question 47` on the exam paper).
   - `EC2-2017.pdf` was falsely declared "stripped" when it actually contains **96 high-resolution embedded images** with the authentic questions and diagrams of Session 2.
   - `EC1-2017.pdf` was falsely declared "unrecoverable" when binary forensic inspection proves it contains **134 intact image objects** and **24 page objects** with only a corrupted header/xref.

---

## 2. Answers to Mandatory Audit Questions

### Q1: What was previously claimed?
- That 1,170 questions were classified into 10 canonical subjects with Networks dominating at 25.17% weightage.
- That 361 diagrams were recovered, 64 were pending, and 54 of those were permanently unrecoverable locally due to GATE 2017 PDF corruption.
- That the publication was "Conditionally Certified".

### Q2: What is actually verified?
- **1,170 unique questions exist** in `MASTER_QUESTION_DATASET_V5_CANDIDATE.csv` across 18 papers (2012–2026).
- **All 28 original source PDFs are physically intact** in `D:\Amit\amit\EC\EC\`.
- **361 diagrams** extracted by `02_recover_visuals.py` are authentic, high-resolution (300 DPI) crops of valid examination questions.
- **Word COM PDF conversion** works reliably without layout corruption.

### Q3: What remains incomplete?
- **The Subject Taxonomy:** Over 200 questions in the canonical V5 dataset are misclassified under Networks.
- **The Visual Inventory:** 64 visual questions remain unlinked in the book (10 local failure cases + 54 from 2017).
- **Analytics & Strategy:** All weightage percentages, topic priority rankings (Tier S/A/B/C), and subject blueprints reflect polluted Networks data.

### Q4: What scripts are reliable?
- `01_validate_data.py`: Reliable for raw question counting and PDF existence checks.
- `03_validate_visuals.py`: Reliable Pillow image auditing.
- `08_convert_to_pdf.py`: Highly reliable Microsoft Word COM export.

### Q5: What scripts contain weak assumptions?
- `02_recover_visuals.py`:
  - Assumed a flat 1–65 sequential question number search on all PDFs, breaking for 2014+ papers where technical questions restart at Q1 after Q10 of GA.
  - Blindly accepted `len(doc) == 0` for `EC1-2017.pdf` and empty text for `EC2-2017.pdf` without inspecting raw object streams.
- `04_generate_analytics.py`:
  - Computed historical weightage and NPPI topic tiers directly from unverified taxonomy strings without validating subject boundaries.
- `07_build_docx.py`:
  - Embedded questions based on polluted subject groupings, causing Control Systems, Communications, and Analog questions to appear inside the "Networks" chapter.

### Q6: What files are authoritative?
- **Level 1 Ground Truth:** The 28 original PDFs in `D:\Amit\amit\EC\EC\`.
- **Level 2 Ground Truth:** Official IIT Answer Keys cataloged in the dataset.
- **Authoritative Dataset:** `MASTER_QUESTION_DATASET_V5_CANDIDATE.csv` (for question text and answers), but **subject/topic columns require audited correction**.

### Q7: What statistics require re-verification?
- **Every single subject mark total and percentage.**
- **Every topic priority tier (NPPI score).**
- **The Top 25 High-Yield Topic ranking.**

### Q8: What visual questions remain unresolved?
- 10 questions from 2014, 2016, 2018, 2020 (resolvable immediately via `Q - 10` offset).
- 27 questions from GATE 2017 Session 1 (extractable from `EC1-2017.pdf` object streams).
- 27 questions from GATE 2017 Session 2 (extractable directly from `EC2-2017.pdf` images).

### Q9: What taxonomy anomalies exist?
- **The 244-Question Dumping Anomaly:**
  Every single question in `topic = "Basic Circuit Analysis & Laws"` has `primary_concept = "Node Voltage & Mesh Current Formulations"`. This includes:
  - `GATE_2012_Q30`: Feedback system stability with open loop poles (`Control Systems`).
  - `GATE_2012_Q38`: Binary symmetric channel transition probability (`Communications`).
  - `GATE_2012_Q41`: Operational amplifier active low pass filter (`Analog Circuits`).
  - `GATE_2012_Q46`: Maxima/minima of polynomial `f(x) = x^3 - 9x^2 + 24x + 5` (`Engineering Mathematics`).
  - `GATE_2012_Q50`: Gate-source overlap capacitance of MOSFET (`Electronic Devices`).
  - `GATE_2013_Q12`: 8085 microprocessor assembly program execution (`Digital Circuits`).

### Q10: What prevents unconditional final certification?
1. Severe subject misclassification across 200+ technical questions.
2. 64 unresolved visual questions that can actually be recovered from existing files.
3. Distorted preparation roadmaps advising students to spend 25% of their study time on Networks.

---

## 3. Forensic Evidence Summary Table

| Investigation Area | Prior Claim | Actual Forensic Truth | Root Cause |
|:---|:---|:---|:---|
| **Networks Weightage** | 306 Qs (25.17% marks) | ~100–115 Qs (~9–10% marks) | 244 questions with unmapped concepts defaulted to Networks in legacy pipeline. |
| **Local Visual Failures** | 10 questions failed extraction | 100% recoverable | Script searched for `Q.57` instead of `Technical Q.47` (offset by 10 GA Qs). |
| **GATE 2017 Session 2** | Text/diagrams stripped out | 96 embedded images intact | Question statements and circuits are stored as embedded raster/JPX images. |
| **GATE 2017 Session 1** | Fatal EOF truncation (`page_count=0`) | 134 images & 24 pages intact | File header corrupted before byte 13607; internal PDF objects are undamaged. |

---

## 4. Phase 2 Execution Plan & Priority Order

To achieve unconditional, defensible publication quality, execution must proceed as follows:

1. **STEP 1 — Fix the 10 Local Visual Extraction Failures:**
   Update `02_recover_visuals.py` with dual-anchor search (`Q` and `Q - 10` for technical sections post-2014).
2. **STEP 2 — Recover GATE 2017 Session 2 Visuals:**
   Extract and crop the 27 visual questions directly from the 96 embedded images in `EC2-2017.pdf`.
3. **STEP 3 — Recover GATE 2017 Session 1 Visuals:**
   Reconstruct the PDF stream / extract the 134 embedded images from `EC1-2017.pdf`.
4. **STEP 4 — Taxonomy Sanity Audit & Systematic Reclassification:**
   Audit all 244 questions in `Basic Circuit Analysis & Laws` and reassign them to their genuine GATE EC subjects (Control, Comm, Analog, Digital, EDC, EMT, Math).
5. **STEP 5 — Recompute All Analytics from Scratch:**
   Generate `HISTORICAL_WEIGHTAGE_ANALYSIS_PHASE2.csv`, `TOPIC_PRIORITY_MATRIX_PHASE2.csv`, and `YEARWISE_QUESTION_TRENDS_PHASE2.csv`.
6. **STEP 6 — Rebuild Publication Master (DOCX & PDF):**
   Re-render `GATE_EC_2027_COMPLETE_PREPARATION_GUIDE.docx` and `.pdf` with true subject groupings and 400+ embedded diagrams.
7. **STEP 7 — Independent 100-Question Blind Audit:**
   Execute a 100-question multi-party audit to prove zero fabrication and 100% academic accuracy.
