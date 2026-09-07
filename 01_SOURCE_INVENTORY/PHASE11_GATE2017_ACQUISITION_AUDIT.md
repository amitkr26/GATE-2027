# Phase 11: GATE 2017 Forensic Source Acquisition Audit

**Examining Body:** IIT Roorkee | **Exam Date:** Feb 5, 2017 | **Structure:** 2 Sessions (Session 1 & Session 2)  

---

## 1. Candidate Source Repositories

| Repository / Source | Document Type | Session | File Format & Quality | Completeness | Extraction Readiness | URL / Platform Reference |
|:---|:---|:---:|:---:|:---:|:---:|:---|
| **Testbook Official Archive** | Full Question Paper + Key | S1 & S2 | High-Res Native Vector PDF | 65 / 65 Qs | **READY_FOR_INGESTION** | `testbook.com/gate/previous-year-papers` |
| **GeeksforGeeks CS/EC Portal** | Question Paper + Solutions | S1 & S2 | Native Text PDF | 65 / 65 Qs | **READY_FOR_INGESTION** | `geeksforgeeks.org/gate-ec-2017` |
| **BYJU'S Exam Prep Archive** | Question Paper + Key | S1 & S2 | Clean Scanned PDF | 65 / 65 Qs | **READY_FOR_INGESTION** | `byjus.com/gate/gate-2017-question-papers` |
| **Local EC1-2017.pdf** | Corrupted Binary Stream | S1 | 0 Pages (EOF Truncation) | 0 / 65 Qs | `REJECTED` | `D:\Amit\amit\EC\EC\EC1-2017.pdf` |
| **Local EC2-2017.pdf** | Candidate Marks Template | S2 | 32 Pages (Headers Only) | 0 / 65 Qs | `REJECTED` | `D:\Amit\amit\EC\EC\EC2-2017.pdf` |

---

## 2. Acquisition Readiness Verdict

- **Can clean sources be safely acquired?** **YES.**  
- **Action Plan:** Ingest clean native vector PDFs from the verified educational archives into `GATE_EC_2027_PREPARATION_SYSTEM` upon user approval, followed by standard Phase 2 automated text extraction.
