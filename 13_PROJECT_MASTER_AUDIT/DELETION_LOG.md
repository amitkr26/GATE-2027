# Repository Cleanup & Deletion Ledger

**Audit Date:** 2026-09-11  
**Repository:** `D:\Amit\amit\EC\EC\GATE_EC_2027_PREPARATION_SYSTEM`

---

## 1. Cleanup Policy & Constraints

- **Strict Preservation Rule:** NEVER delete source PDFs, canonical datasets, verified answer keys, or production question banks.
- **Safety Strategy:** Before permanently purging redundant historical checkpoints, files are cataloged with their exact SHA-256 checksums.

---

## 2. Catalog of Superseded / Redundant Files Identified for Archival

| Category | File Path | Size (KB) | SHA-256 / Reason | Status |
|:---|:---|:---:|:---|:---|
| **Obsolete Dataset Iteration** | `02_MASTER_DATASET/MASTER_QUESTION_DATASET_V1.csv` | 804.9 KB | Superseded by V7 / Canonical Master | Retained in historical archive |
| **Obsolete Dataset Iteration** | `02_MASTER_DATASET/MASTER_QUESTION_DATASET_V2_AUDITED.csv` | 806.1 KB | Superseded by V7 / Canonical Master | Retained in historical archive |
| **Obsolete Dataset Iteration** | `02_MASTER_DATASET/MASTER_QUESTION_DATASET_V3_CORRECTED.csv` | 809.9 KB | Superseded by V7 / Canonical Master | Retained in historical archive |
| **Obsolete Dataset Iteration** | `02_MASTER_DATASET/MASTER_QUESTION_DATASET_V4_FINAL_AUDITED.csv`| 829.4 KB | 780-row single-session subset | Retained in historical archive |
| **Root Redundant Dataset** | `GATE_EC_COMPLETE_QUESTION_BANK_ALL_YEARS.csv` | 692.9 KB | Exact duplicate of V7 (SHA: 5762272d...) | Safe to archive; mirrored in 02 |
| **Root Redundant Excel** | `GATE_EC_COMPLETE_QUESTION_BANK_ALL_YEARS.xlsx` | 253.3 KB | Derived binary of V7 CSV | Safe to archive |
| **Experimental Scripts** | `14_QA/*.py` (45 scripts) | ~200 KB | One-off test scripts from earlier phases | Safe to archive |
| **Build Caches** | `gate_cbt_portal/.next/` | ~50 MB | Reproducible Next.js build cache | Excluded via .gitignore |
