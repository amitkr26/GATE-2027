# Data Authority and Lineage Document
## GATE EC 2027 Preparation Intelligence System

**Publication Authority:** Antigravity Data Architecture & Quality Assurance Lead  
**Working Root:** `D:\Amit\amit\EC\EC\GATE_EC_2027_PREPARATION_SYSTEM\`  
**Source PDF Archive:** `D:\Amit\amit\EC\EC\`  

---

## 1. Authoritative Evidence Hierarchy

The preparation system strictly enforces a 5-tier evidence hierarchy to prevent data corruption and statistical fabrication:

```
LEVEL 1: Original Source Examination Papers (28 Read-Only PDFs)
    │
    ▼
LEVEL 2: Official Institutional Answer Keys & Institutional Masters
    │
    ▼
LEVEL 3: Canonical Audited Dataset (MASTER_QUESTION_DATASET_V6_AUDITED.csv)
    │
    ▼
LEVEL 4: Standardized Subject & Topic Taxonomy (10 Subjects, 68 Standardized Topics)
    │
    ▼
LEVEL 5: Derived Analytics, Priority Matrices, and Final Publication Book
```

### Strict Provenance Rules
1. **Source Immutability:** Under no circumstances are the 28 source PDFs in `D:\Amit\amit\EC\EC\` modified, renamed, or replaced.
2. **Zero Synthetic Generation:** No question text, options, answers, or mathematical schematics may be generated from external LLM hallucination or synthetic estimation.
3. **Traceability Guarantee:** Every question in the final publication book links directly to:
   - `question_id` (e.g., `GATE_2020_Q47`)
   - `book_question_tag` (e.g., `AN-SAMP-004`)
   - `examination_year` and `session` (e.g., `2020`, `Single_Session`)
   - `original_question_number` (e.g., `47`)
   - `source_pdf` (e.g., `20.pdf`)
   - `source_page` and crop coordinates
   - `verified_answer` and answer key source reference

---

## 2. Dataset Transformation Lineage Table

| Stage | Input Dataset / Source | Transformation Script | Output Dataset / Artifact | Validation & QA Method |
|:---|:---|:---|:---|:---|
| **Raw Extraction** | 28 Source PDFs | Legacy extraction pipelines (Phases 1–14) | `MASTER_QUESTION_DATASET_V1` ... `V5` | Line count reconciliation (1,170 Qs) |
| **Data Audit** | `MASTER_QUESTION_DATASET_V5` | `01_validate_data.py` | `intermediate/dataset_validation_summary.json` | Hash check, duplicate ID audit, key check |
| **Visual Recovery** | 28 Source PDFs + Manifest | `02_recover_visuals.py` | `08_VISUAL_ASSETS/` (361+ PNGs) | Pillow variance check (`variance > 5.0`) |
| **Taxonomy Sanity** | V5 Dataset + Syllabus Rules | `audit_and_reclassify_taxonomy.py` | `MASTER_QUESTION_DATASET_V6_AUDITED.csv` | Stratified manual sample audit |
| **Analytics Engine** | V6 Audited Dataset | `04_generate_analytics.py` | `HISTORICAL_WEIGHTAGE_ANALYSIS_PHASE2.csv`, `TOPIC_PRIORITY_MATRIX_PHASE2.csv` | Cross-column summation & NPPI validation |
| **Monolithic Book** | V6 Dataset + Recovered Visuals | `07_build_docx.py` | `GATE_EC_2027_DEFINITIVE_PREPARATION_GUIDE.docx` | `09_validate_publication.py` (1,170 tag search) |
| **PDF Compilation** | Master DOCX Source | `08_convert_to_pdf.py` | `GATE_EC_2027_DEFINITIVE_PREPARATION_GUIDE.pdf` | Word COM export, size and page check |
| **Blind Audit** | Final PDF vs V6 vs Source PDFs | `10_run_blind_audit.py` | `FINAL_PHASE2_BLIND_AUDIT.md` | Independent 100-question multi-party audit |

---

## 3. Preservation of Historical Baselines

To maintain complete forensic accountability, every prior version of the master dataset is preserved without overwriting:
- `02_MASTER_DATASET/MASTER_QUESTION_DATASET_V4_FINAL_AUDITED.csv` (780 single-session rows)
- `02_MASTER_DATASET/MASTER_QUESTION_DATASET_V5_CANDIDATE.csv` (1,170 rows, prior to Phase 2 taxonomy correction)
- `02_MASTER_DATASET/MASTER_QUESTION_DATASET_V6_AUDITED.csv` (1,170 rows, post-Phase 2 taxonomy reclassification)
