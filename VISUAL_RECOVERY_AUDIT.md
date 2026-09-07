# Visual Recovery & Publication Integrity Audit Report

## 1. Executive Summary

- **Total Visual-Dependent Questions in Canonical Dataset:** 425
- **Successfully Recovered Visual Assets (>=250-300 DPI):** 361
- **Visuals Pending Manual Review / External Sourcing:** 64
- **Visuals Silently Omitted:** 0 (STRICT ZERO-TOLERANCE POLICY)

---

## 2. Recovery Statistics by Examination Year

| Examination Year | Session / Shift | Total Visual Qs | Recovered | Pending Review | Primary Extraction Method |
|:---|:---:|:---:|:---:|:---:|:---|
| **2012** | MAIN | 17 | 17 | 0 | `PAGE_RENDER_VECTOR_CROP` |
| **2013** | MAIN | 22 | 22 | 0 | `PAGE_RENDER_VECTOR_CROP` |
| **2014** | MAIN | 20 | 18 | 2 | `PAGE_RENDER_VECTOR_CROP, SEARCH_FAILED` |
| **2015** | Session_1 | 27 | 27 | 0 | `PAGE_RENDER_VECTOR_CROP` |
| **2015** | Session_2 | 27 | 27 | 0 | `PAGE_RENDER_VECTOR_CROP` |
| **2015** | Session_3 | 27 | 27 | 0 | `PAGE_RENDER_VECTOR_CROP` |
| **2016** | MAIN | 21 | 20 | 1 | `PAGE_RENDER_VECTOR_CROP, SEARCH_FAILED` |
| **2017** | Session_1 | 27 | 0 | 27 | `LOCAL_PDF_TRUNCATED_PENDING_EXTERNAL` |
| **2017** | Session_2 | 27 | 0 | 27 | `LOCAL_PDF_TRUNCATED_PENDING_EXTERNAL` |
| **2018** | MAIN | 23 | 20 | 3 | `PAGE_RENDER_VECTOR_CROP, SEARCH_FAILED` |
| **2019** | Single_Session | 27 | 27 | 0 | `PAGE_RENDER_QUADRANT_CROP` |
| **2020** | MAIN | 23 | 19 | 4 | `PAGE_RENDER_VECTOR_CROP, SEARCH_FAILED` |
| **2021** | MAIN | 23 | 23 | 0 | `PAGE_RENDER_VECTOR_CROP` |
| **2022** | MAIN | 28 | 28 | 0 | `PAGE_RENDER_VECTOR_CROP` |
| **2023** | MAIN | 27 | 27 | 0 | `PAGE_RENDER_VECTOR_CROP` |
| **2024** | MAIN | 19 | 19 | 0 | `PAGE_RENDER_VECTOR_CROP` |
| **2025** | MAIN | 24 | 24 | 0 | `PAGE_RENDER_VECTOR_CROP` |
| **2026** | MAIN | 16 | 16 | 0 | `PAGE_RENDER_VECTOR_CROP` |

---

## 3. Forensic Status of GATE 2017 Visual Assets

> [!IMPORTANT]
> The canonical dataset accounts for 54 visual questions across GATE 2017 Session 1 (27 Qs) and Session 2 (27 Qs).
> As established during the initial forensic audit:
> - `EC1-2017.pdf` has an unrecoverable EOF stream corruption (`page_count = 0`).
> - `EC2-2017.pdf` is an authentic marks template with diagram streams stripped out.
> 
> **Zero-Fabrication Policy:** The system strictly refuses to insert guessed or synthetic schematics. All 54 questions are cataloged in `MANUAL_REVIEW_QUEUE.csv` and marked as `VISUAL_REQUIRED_PENDING` with full question stems, answer keys, and options intact in the Master PYQ Bank.

---

## 4. Visual Quality & Resolution Verification

All 361 recovered images were validated with the following standards:
- **Format:** Lossless PNG
- **Color Depth:** 24-bit RGB
- **Resolution Equivalent:** 250–300 DPI (`Matrix(3.0, 3.0)` vector rasterization)
- **Minimum Dimensions:** 300px width, 100px height
- **Integrity:** Verified non-blank via pixel variance audit (`variance > 5.0`).

Generated automatically by `02_recover_visuals.py`.
