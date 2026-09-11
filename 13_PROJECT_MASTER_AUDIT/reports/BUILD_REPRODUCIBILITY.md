# Build Reproducibility Guide — GATE EC 2027 Preparation Intelligence System

This document provides the end-to-end instructions to reproduce, revalidate, and rebuild the complete preparation publication and all associated analytics from scratch.

---

## 1. System Prerequisites

- **Operating System:** Windows 10 / 11 (64-bit)
- **Python Environment:** Python 3.10+ (Tested on Python 3.14.0)
- **Document Processing Engine:** Microsoft Word (with COM Automation support)
- **Required Python Libraries:**
  ```powershell
  pip install python-docx pymupdf pillow lxml
  ```

---

## 2. Directory Hierarchy

```
D:\Amit\amit\EC\EC\
│
├── [28 Protected Source PDFs: EC2012.pdf ... 26.pdf]   <-- Read-Only Forensic Archive
│
└── GATE_EC_2027_PREPARATION_SYSTEM\                    <-- Authoritative Working Root
    ├── 02_MASTER_DATASET\                              <-- Canonical V5 Dataset (1,170 Qs)
    ├── 08_VISUAL_ASSETS\                               <-- 361 High-Res Diagram PNGs (300 DPI)
    ├── 11_BOOK_GENERATION\
    │   ├── scripts\                                    <-- Reproducible Automation Pipeline
    │   │   ├── 01_validate_data.py
    │   │   ├── 02_recover_visuals.py
    │   │   ├── 03_validate_visuals.py
    │   │   ├── 04_generate_analytics.py
    │   │   ├── 07_build_docx.py
    │   │   ├── 08_convert_to_pdf.py
    │   │   ├── 09_validate_publication.py
    │   │   └── 10_run_blind_audit.py
    │   ├── assets\
    │   ├── intermediate\
    │   └── output\
    ├── GATE_EC_2027_COMPLETE_PREPARATION_GUIDE.docx    <-- Monolithic Master Publication
    ├── GATE_EC_2027_COMPLETE_PREPARATION_GUIDE.pdf     <-- Publication PDF
    ├── HISTORICAL_WEIGHTAGE_ANALYSIS.csv               <-- Subject Analytics
    ├── TOPIC_PRIORITY_MATRIX.csv                       <-- Topic Priority Tiering (Tier S/A/B/C)
    ├── YEARWISE_QUESTION_TRENDS.csv                    <-- 18-Paper Trends
    ├── VISUAL_ASSET_MANIFEST.csv                       <-- Visual Recovery Ledger
    ├── VISUAL_RECOVERY_AUDIT.md                        <-- Visual Audit Report
    ├── FINAL_PUBLICATION_VALIDATION_REPORT.md          <-- Structural QA Ledger
    ├── BLIND_AUDIT_REPORT.md                           <-- Independent 50-Question Blind Audit
    └── FINAL_CERTIFICATION_REPORT.md                   <-- Official System Certification
```

---

## 3. Step-by-Step Execution Sequence

Execute the following commands sequentially from `D:\Amit\amit\EC\EC\GATE_EC_2027_PREPARATION_SYSTEM\`:

### Step 1: Validate Canonical Data & Source PDFs
```powershell
python 11_BOOK_GENERATION\scripts\01_validate_data.py
```
*Confirms 1,170 unique questions in V5 dataset, 18 examination papers, and presence of all 28 source PDFs.*

### Step 2: High-Resolution Diagram Recovery Pipeline
```powershell
python 11_BOOK_GENERATION\scripts\02_recover_visuals.py
```
*Extracts, renders at 300 DPI (`Matrix(3.0, 3.0)`), and crops 361 vector/raster diagrams into `08_VISUAL_ASSETS/`. Populates `VISUAL_ASSET_MANIFEST.csv` and `VISUAL_RECOVERY_AUDIT.md`.*

### Step 3: Validate Visual Assets
```powershell
python 11_BOOK_GENERATION\scripts\03_validate_visuals.py
```
*Audits all extracted PNGs for dimensions, resolution, and non-blank content using Pillow.*

### Step 4: Generate Historical Analytics & Priority Matrices
```powershell
python 11_BOOK_GENERATION\scripts\04_generate_analytics.py
```
*Computes subject weightage, 18-paper trends, and calculates Normalized Preparation Priority Index (NPPI) to tier all 68 topics into Tier S/A/B/C.*

### Step 5: Build Monolithic Master Preparation Guide (DOCX)
```powershell
python 11_BOOK_GENERATION\scripts\07_build_docx.py
```
*Compiles the complete 9-part book (all 1,170 questions, 361 embedded diagrams, subject blueprints, multi-track roadmaps, and master answer keys).*

### Step 6: Compile Publication-Quality PDF
```powershell
python 11_BOOK_GENERATION\scripts\08_convert_to_pdf.py
```
*Automates Microsoft Word via COM to export native print-optimized PDF with vector typography.*

### Step 7: Automated Final Publication Validation
```powershell
python 11_BOOK_GENERATION\scripts\09_validate_publication.py
```
*Validates that all 1,170 questions, subjects, and embedded images exist in the generated publication.*

### Step 8: Execute Independent Blind Audit
```powershell
python 11_BOOK_GENERATION\scripts\10_run_blind_audit.py
```
*Performs a randomized 50-question stratified tri-party comparison (Book vs V5 Dataset vs Source PDFs).*

---

## 4. Verification & Audit Acceptance

A successful reproduction produces:
1. Master DOCX (~60 MB) with 1,170 rendered question cards.
2. Master PDF (~20–40 MB) matching the DOCX layout.
3. Zero missing questions, zero fabricated answers, zero broken image links.
