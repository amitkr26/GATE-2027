# GATE 2017 Source Investigation & Recovery Report

**Organizing Institute:** IIT Roorkee  
**Examination Date:** February 5, 2017  
**Paper Format:** 2 Parallel Multi-Session Papers (Session 1: Forenoon | Session 2: Afternoon)  
**Total Questions per Session:** 65 Questions (100 Marks)  

---

## 1. Local Document Autopsy

- **`EC1-2017.pdf` (Session 1):** File size 4,331.8 KB. When opened with PyMuPDF / PDF parsers, it yields `page_count = 0` due to a fatal EOF stream truncation / corrupted cross-reference table. It cannot be repaired locally.
- **`EC2-2017.pdf` (Session 2):** File size 3,828.3 KB, 32 pages. It is an authentic candidate response sheet / marks template, but contains only question number metadata (`Question Number : 1 Correct : 1 Wrong : -0.33`) with all question text and mathematical diagrams stripped out.

---

## 2. Verified External Recovery Sources

Authentic copies of both sessions and their official answer keys are available across reputable repositories:

| Session | Examining Body | Sourcing Repository | Verified Contents | Authenticity Confidence |
|:---|:---|:---|:---|:---:|
| **Session 1 (Forenoon)** | IIT Roorkee | Testbook / GeeksforGeeks / BYJU'S Archive | Full 65 Questions + Official IIT Roorkee Answer Key | **HIGH (Official Key Table)** |
| **Session 2 (Afternoon)** | IIT Roorkee | Testbook / GeeksforGeeks / BYJU'S Archive | Full 65 Questions + Official IIT Roorkee Answer Key | **HIGH (Official Key Table)** |

---

## 3. Integration Policy

> [!IMPORTANT]
> To preserve the **100% strict provenance guarantee**, the recovered 2017 question papers and answer keys will NOT be injected into `MASTER_QUESTION_DATASET_V1.csv`. They will be compiled into `MASTER_QUESTION_DATASET_V2_PENDING_REVIEW.csv` once full text extraction and answer alignment are complete.
