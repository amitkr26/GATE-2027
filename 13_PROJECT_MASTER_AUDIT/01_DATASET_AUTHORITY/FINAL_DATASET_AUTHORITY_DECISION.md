# FINAL DATASET AUTHORITY DECISION

## 1. Formal Determination

Based on forensic evidence, file lineage, checksum tracking, and downstream architectural dependencies:

> **AUTHORITATIVE WORKING MASTER DATASET:**  
> `D:\Amit\amit\EC\EC\GATE_EC_2027_PREPARATION_SYSTEM\02_MASTER_DATASET\MASTER_QUESTION_DATASET_V5_CANDIDATE.csv`  
> **Row Count:** 1,170 rows (1,170 valid GATE EC questions)  
> **Column Count:** 25 columns  
> **SHA-256:** `5509d44701ff2354a151bd70660afe9fd2df3248bd82a7608439d395842ce36f`  

> **CORE SINGLE-SESSION BASELINE (FALLBACK ARCHIVE):**  
> `D:\Amit\amit\EC\EC\GATE_EC_2027_PREPARATION_SYSTEM\02_MASTER_DATASET\MASTER_QUESTION_DATASET_V4_FINAL_AUDITED.csv`  
> **Row Count:** 780 rows  
> **SHA-256:** `39fec122c0f2644196614424002773746ec3bfe0538e306fda82949dc7189a46`  

## 2. Justification & Verification Evidence

1. **Complete Multi-Session Coverage:** GATE EC had official multiple sessions in 2015 (3 shifts) and 2017 (2 shifts). A preparation system restricted to 780 questions omits 390 genuine, official GATE examination questions. V5 includes all 1,170 questions.
2. **Zero Null Subjects / Topics / Question Texts:** All 1,170 questions have 100% complete text, marks, subject, and topic assignments.
3. **Downstream Architecture Alignment:** Phase 20 Book Architecture (`03_PHASE20_BOOK_QUESTION_TAG_MAPPING.csv`) and Phase 19 Readiness Audits directly map to the 1,170 questions in V5.
4. **Resolution of Working Name Conflict:** While the file retains the historical filename suffix `_V5_CANDIDATE.csv`, it is functionally the complete, verified, authoritative master question dataset. Renaming will be managed under a controlled promotion procedure.
