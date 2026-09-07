# MASTER DATASET AUTHORITY AUDIT REPORT

**Audit Execution Timestamp:** 2026-09-04 11:00:46  
**Audited Directory:** `D:\Amit\amit\EC\EC\GATE_EC_2027_PREPARATION_SYSTEM\02_MASTER_DATASET`  

## 1. Executive Summary of Dataset Versions

A forensic examination of all master dataset candidates in `02_MASTER_DATASET` revealed the following version structure:

| Dataset Filename | Rows | Cols | Subjects | Topics | Missing Ans | SHA-256 Prefix | Certified Role |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `MASTER_CLASSIFIED_QUESTIONS.csv` | 780 | 21 | 10 | 49 | 780 | `a6a5f3dfd477...` | **HISTORICAL_SNAPSHOT** |
| `MASTER_QUESTION_DATASET.csv` | 780 | 21 | 10 | 49 | 0 | `771b3a3d13af...` | **HISTORICAL_SNAPSHOT** |
| `MASTER_QUESTION_DATASET_FINAL.csv` | 780 | 21 | 10 | 49 | 0 | `771b3a3d13af...` | **HISTORICAL_SNAPSHOT** |
| `MASTER_QUESTION_DATASET_V1.csv` | 780 | 19 | 10 | 49 | 0 | `3dcab1a1eff8...` | **HISTORICAL_SNAPSHOT** |
| `MASTER_QUESTION_DATASET_V2_AUDITED.csv` | 780 | 19 | 10 | 49 | 0 | `ce2fedd067cb...` | **HISTORICAL_SNAPSHOT** |
| `MASTER_QUESTION_DATASET_V2_CANDIDATE.csv` | 780 | 19 | 10 | 49 | 0 | `d14a8063947e...` | **HISTORICAL_SNAPSHOT** |
| `MASTER_QUESTION_DATASET_V3_CANDIDATE.csv` | 780 | 21 | 10 | 49 | 0 | `f80959f21987...` | **HISTORICAL_SNAPSHOT** |
| `MASTER_QUESTION_DATASET_V3_CORRECTED.csv` | 780 | 21 | 10 | 49 | 0 | `e2da92648fba...` | **HISTORICAL_SNAPSHOT** |
| `MASTER_QUESTION_DATASET_V4_CANDIDATE.csv` | 780 | 21 | 10 | 49 | 0 | `771b3a3d13af...` | **HISTORICAL_SNAPSHOT** |
| `MASTER_QUESTION_DATASET_V4_FINAL_AUDITED.csv` | 780 | 22 | 10 | 49 | 0 | `39fec122c0f2...` | **780-Q CERTIFIED SINGLE-SESSION BASELINE** |
| `MASTER_QUESTION_DATASET_V5_CANDIDATE.csv` | 1170 | 25 | 10 | 59 | 0 | `5509d44701ff...` | **1,170-Q FULL MULTI-SESSION CANDIDATE (AUTHORITATIVE WORKING)** |
| `MASTER_VERIFIED_ANSWER_KEY.csv` | 780 | 8 | 0 | 0 | 0 | `ecddbb650200...` | **HISTORICAL_SNAPSHOT** |

## 2. Key Forensic Discoveries

1. **The 1,170-Question Multi-Session Reality:**
   - `MASTER_QUESTION_DATASET_V5_CANDIDATE.csv` contains exactly **1,170 questions** spanning **18 examination papers** across **15 years (2012–2026)**.
   - Multi-session expansion incorporates:
     - **GATE 2015**: 3 complete shifts (195 questions total).
     - **GATE 2017**: 2 complete sessions (130 questions total).
     - **13 Single-Session Years** (2012–2014, 2016, 2018, 2019–2026): 845 questions total.
     - Sum: 195 + 130 + 845 = **1,170 questions**.

2. **The 780-Question Core Baseline:**
   - `MASTER_QUESTION_DATASET_V4_FINAL_AUDITED.csv` contains exactly **780 questions** (12 years x 65 questions, 2015 single set + 2017 single set).
   - It was the rigorously audited Phase 13 baseline.

3. **Identical Datasets Detected:**
   - `MASTER_QUESTION_DATASET.csv`, `MASTER_QUESTION_DATASET_FINAL.csv`, and `MASTER_QUESTION_DATASET_V4_CANDIDATE.csv` share the identical SHA-256 hash (`771b3a3d...`). They are 780-row candidate snapshots prior to V4 final audit.

