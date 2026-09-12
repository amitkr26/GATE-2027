# Phase 0 — End-to-End System Dependency Map

**Audit Date:** 2026-09-11  
**Repository:** `D:\Amit\amit\EC\EC\GATE_EC_2027_PREPARATION_SYSTEM`

---

## 1. Complete Pipeline Flowchart

```mermaid
graph TD
    subgraph S1["1. Raw Ingestion & Source Papers"]
        PDF["EC_SOURCE/ (28 Official GATE PDFs: 2007-2026)"]
    end

    subgraph S2["2. Extraction & Slicing"]
        PDF --> SLICE["12_PROJECT_TOOLS/slice_legacy_papers.py"]
        SLICE --> LEGACY_IMG["08_VISUAL_ASSETS/2007-2011/ (309 Question Cards)"]
        SLICE --> LEGACY_MAN["02_MASTER_DATASET/GATE_2007_2011_QUESTION_MANIFEST.csv"]
        PDF --> MODERN_EXT["11_BOOK_GENERATION/scripts/02_recover_visuals.py"]
        MODERN_EXT --> MODERN_IMG["08_VISUAL_ASSETS/2012-2026/ (755 Cards & Schematics)"]
    end

    subgraph S3["3. Master Question Datasets"]
        LEGACY_MAN --> DATA_MERGE["Dataset Reconciler"]
        MODERN_DATA["02_MASTER_DATASET/MASTER_QUESTION_DATASET_V7_FORENSIC.csv (1,170 Qs)"] --> DATA_MERGE
        DATA_MERGE --> UNIFIED_MASTER["Target: MASTER_QUESTION_DATASET.csv (1,479 - 1,555 Qs)"]
    end

    subgraph S4["4. Visual Asset Management"]
        LEGACY_IMG --> VIS_MAP["08_VISUAL_ASSETS/IMAGE_PATH_MAP.csv (1,064 Assets)"]
        MODERN_IMG --> VIS_MAP
        VIS_MAP --> VIS_MAN_V2["08_VISUAL_ASSETS/VISUAL_ASSET_MANIFEST_V2.csv"]
    end

    subgraph S5["5. Downstream Consumers"]
        UNIFIED_MASTER --> QB["04_QUESTION_BANK/ (49 Subject Markdown Files)"]
        UNIFIED_MASTER --> CBT_BUILD["gate_cbt_portal/scripts/fix_and_rebuild_dataset.py"]
        VIS_MAN_V2 --> CBT_BUILD
        CBT_BUILD --> CBT_JSON["gate_cbt_portal/src/data/questions.json (1,479 Qs)"]
        CBT_BUILD --> CBT_PUB["gate_cbt_portal/public/assets/diagrams/ (957 Images)"]
        
        UNIFIED_MASTER --> BOOK_BUILD["11_BOOK_GENERATION/scripts/07_build_docx.py"]
        VIS_MAN_V2 --> BOOK_BUILD
        BOOK_BUILD --> DOCX["GATE_EC_2027_COMPLETE_PREPARATION_GUIDE.docx"]
        DOCX --> BOOK_PDF["GATE_EC_2027_COMPLETE_PREPARATION_GUIDE.pdf"]
        
        UNIFIED_MASTER --> ANALYSIS["06_ANALYSIS / 03_ANALYSIS (Weightage & Strategy)"]
    end
```

---

## 2. Producer-Consumer Matrix

| Artifact / Asset | Producer Script | Primary Input Sources | Downstream Consumers |
|:---|:---|:---|:---|
| `08_VISUAL_ASSETS/<YEAR>/<SUBJECT>/` | `reorganize_visual_assets.py` | `08_VISUAL_ASSETS/` (pre-reorg), `MASTER_QUESTION_DATASET_V7_FORENSIC.csv` | CBT Portal, Book Builder, Question Banks |
| `IMAGE_PATH_MAP.csv` | `reorganize_visual_assets.py` | Pre-reorg disk scan, SHA-256 calculator | Forensic Audit, Re-validation tools |
| `gate_cbt_portal/src/data/questions.json` | `fix_and_rebuild_dataset.py` | `MASTER_QUESTION_DATASET_V7_FORENSIC.csv`, `GATE_2007_2011_QUESTION_MANIFEST.csv` | Next.js Frontend Exam Engine |
| `04_QUESTION_BANK/*.md` (49 files) | `06_generate_question_bank.py` | `MASTER_QUESTION_DATASET_V5_CANDIDATE.csv` | Student Study Guides, Book Builder |
| `GATE_EC_2027_COMPLETE_PREPARATION_GUIDE.docx` | `07_build_docx.py` | `VISUAL_ASSET_MANIFEST.csv`, `04_QUESTION_BANK/*.md` | Offline Book Publication, PDF Converter |
| `HIGH_YIELD_TOPIC_RANKING.csv` | `04_generate_analytics.py` | `MASTER_QUESTION_DATASET.csv` | Strategy Planners, Markdown Summaries |
