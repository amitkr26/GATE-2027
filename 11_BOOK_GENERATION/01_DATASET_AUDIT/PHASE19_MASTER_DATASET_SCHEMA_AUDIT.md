# Phase 19: Master Dataset Schema Audit Report

**Dataset Target:** `02_MASTER_DATASET/MASTER_QUESTION_DATASET_V5_CANDIDATE.csv`  
**Audit Timestamp:** 2026-08-31 20:30:25  

---

## 1. Schema Structural Parameters

* **Total Questions Audited:** **1170 Rows**
* **Total Columns:** **25 Fields**
* **Unique Question IDs:** **1170 (100% Unique)**
* **Missing Subject Classifications:** **0**
* **Missing Topic Classifications:** **0**
* **Missing Answers:** **0 (1,170 / 1,170 Populated)**
* **Missing Marks:** **0 (1,170 / 1,170 Populated)**
* **Missing Question Types:** **0 (1,170 / 1,170 Populated)**
* **Broken Unicode / Replacement Characters:** **0**
* **Excessive Internal Whitespace:** **569**

---

## 2. Column Inventory & Data Completeness

| Column Name | Inferred Type | Non-Null Count | Null Count | Unique Count |
|:---|:---:|:---:|:---:|:---:|
| `question_id` | STRING | 1170 | 0 | 1170 |
| `year` | INTEGER | 1170 | 0 | 15 |
| `question_number` | INTEGER | 1170 | 0 | 65 |
| `subject` | STRING | 1170 | 0 | 10 |
| `topic` | STRING | 1170 | 0 | 59 |
| `subtopic` | STRING | 1170 | 0 | 65 |
| `primary_concept` | STRING | 1170 | 0 | 85 |
| `marks` | INTEGER | 1170 | 0 | 2 |
| `question_type` | STRING | 1170 | 0 | 3 |
| `difficulty` | STRING | 1170 | 0 | 5 |
| `nature` | STRING | 1170 | 0 | 4 |
| `answer` | STRING | 1170 | 0 | 222 |
| `answer_status` | STRING | 1170 | 0 | 3 |
| `source_type` | STRING | 1170 | 0 | 4 |
| `exact_source_reference` | STRING | 1170 | 0 | 689 |
| `verification_method` | STRING | 1170 | 0 | 4 |
| `confidence` | STRING | 1170 | 0 | 2 |
| `review_status` | STRING | 1170 | 0 | 2 |
| `source_file` | STRING | 1170 | 0 | 16 |
| `question_text` | STRING | 1144 | 26 | 1143 |
| `answer_source` | STRING | 130 | 1040 | 2 |
| `verification_status` | STRING | 520 | 650 | 3 |
| `session` | STRING | 390 | 780 | 5 |
| `ocr_confidence` | FLOAT | 390 | 780 | 2 |
| `diagram_dependency` | STRING | 390 | 780 | 3 |
