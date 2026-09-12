# Phase 0 — Source-of-Truth Authority Map

**Audit Date:** 2026-09-11  
**Repository:** `D:\Amit\amit\EC\EC\GATE_EC_2027_PREPARATION_SYSTEM`

---

## 1. Data Layer Categorization

### Tier 1: Canonical Sources of Truth (Immutable Primary Data)
1. **Raw Examination Papers:** `EC_SOURCE/` (28 official PDF files, 2007–2026).
2. **Physical Visual Assets:** `08_VISUAL_ASSETS/` (1,064 verified image files matching pre-reorg SHA-256).
3. **Verified Answer Key:** `02_MASTER_DATASET/MASTER_VERIFIED_ANSWER_KEY.csv` & official embedded TCS keys.

### Tier 2: Authoritative Working Datasets (Current Highest Quality)
1. **Modern Questions (2012–2026, 1,170 Questions):**  
   - Canonical: `02_MASTER_DATASET/MASTER_QUESTION_DATASET_V7_FORENSIC.csv`  
   - Exact Mirror: `GATE_EC_COMPLETE_QUESTION_BANK_ALL_YEARS.csv` (Root)  
   - SHA-256: `5762272d875ca460d2601fda0322c4fe1b9246952c622a482318a2cce382d57f`
2. **Legacy Questions (2007–2011, 309 Questions):**  
   - Canonical: `02_MASTER_DATASET/GATE_2007_2011_QUESTION_MANIFEST.csv`
3. **Interactive Test Engine Dataset (1,479 Questions):**  
   - Canonical: `gate_cbt_portal/src/data/questions.json` (Merges V7 and Legacy Manifest)

### Tier 3: Derived & Generated Outputs (Reproducible from Tiers 1 & 2)
1. **Question Banks:** `04_QUESTION_BANK/*.md` (49 files generated from datasets).
2. **Generated Books:** `GATE_EC_2027_COMPLETE_PREPARATION_GUIDE.docx` and `.pdf` in root.
3. **Analysis Matrices:** `HIGH_YIELD_TOPIC_RANKING.csv`, `SUBJECT_YEARWISE_WEIGHTAGE_MATRIX.csv`, etc.
4. **Visual Asset Catalogs:** `08_VISUAL_ASSETS/VISUAL_ASSET_MANIFEST_V2.csv`, `IMAGE_PATH_MAP.csv`.

### Tier 4: Redundant, Obsolete & Checkpoint Files (Safe for Consolidation/Archiving)
1. **Historical Master Dataset Iterations:**  
   `MASTER_QUESTION_DATASET_V1.csv` through `_V6_AUDITED.csv` (11 redundant checkpoint files).
2. **Scrap & Experimental Scripts:**  
   Over 50 one-off scripts in `14_QA/` and `11_BOOK_GENERATION/scripts/`.
3. **Build Caches & Artifacts:**  
   `gate_cbt_portal/.next`, `.vercel`, `14_QA/scratch/`.
