# Phase 8 — Audit of Missing & Incomplete Examination Years

**Scope:** In-depth source inspection of all 8 excluded/unprocessed years (2007, 2008, 2009, 2010, 2011, 2015, 2017, 2019).  
**Repository Directory:** `D:\Amit\amit\EC\EC` (Strict Read-Only Mode)  

---

## 1. Summary of Missing Year Artifacts

| Year | Primary Local File | File Size | Page Count | Payload Type | OCR Required? | Local Key Available? | Trustworthiness & Status |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|:---|
| **2007** | `EC2007.pdf` | 2,928 KB | 22 Pages | `SCANNED_IMAGE_ONLY` | **YES** | NO | Clean authentic 300 DPI scan of IIT Kanpur 2007 paper. Ready for OCR. |
| **2008** | `EC2008.pdf` | 3,522 KB | 24 Pages | `SCANNED_IMAGE_ONLY` | **YES** | NO | Clean authentic scan of IISc Bangalore 2008 paper. Ready for OCR. |
| **2009** | `EC2009.pdf` | 2,448 KB | 16 Pages | `SCANNED_IMAGE_ONLY` | **YES** | NO | Clean authentic scan of IIT Roorkee 2009 paper. Ready for OCR. |
| **2010** | `EC2010.pdf` | 180 KB | 24 Pages | `SCANNED_IMAGE_ONLY` | **YES** | NO | Highly compressed scan of IIT Guwahati 2010 paper. Low resolution. |
| **2011** | `EC2011.pdf` | 1,040 KB | 17 Pages | `SCANNED_IMAGE_ONLY` | **YES** | NO | Clean authentic scan of IIT Madras 2011 paper. Ready for OCR. |
| **2015** | `EC2015.pdf` | 7,210 KB | 77 Pages | `TCS_ION_IMAGE_SLICES` | **YES (Complex)** | Embedded Keys | 635 raster image boxes embedded in online exam software shell. |
| **2017** | `EC1-2017.pdf` | 4,332 KB | 0 Pages | `CORRUPTED_STREAM` | N/A | NO | Binary stream error (`page_count = 0`). Requires clean re-sourcing. |
| **2017** | `EC2-2017.pdf` | 3,828 KB | 32 Pages | `TEMPLATE_SHELL_ONLY`| N/A | NO | Empty TCS iON answer template without question text/diagrams. |
| **2019** | `19.pdf` / `EC2019.pdf` | 3,156 KB | 31 Pages | `SCANNED_IMAGE_ONLY` | **YES** | Solution Text | IIT Madras 2019 paper with 347 embedded raster blocks. Ready for OCR. |

---

## 2. Key Findings & Recommendations

1. **Pre-2012 Scanned Papers (2007–2011):** These are authentic full-length question papers (85 questions in 2007–2009; 65 questions in 2010–2011). They contain high-yield core technical problems (Transistors, Op-Amps, KCL/KVL, Maxwell's equations) that can expand the historical dataset once processed via dedicated OCR workflows.
2. **2015 Status:** Contains both Session 1 and Session 2 in TCS-iON layout, with answers embedded in the text layer (`Correct Answer: X`). Because the question stems and circuit diagrams are raster image slices, it requires image-slice extraction rather than standard text OCR.
3. **2017 Re-Sourcing Requirement:** Neither local file (`EC1-2017` nor `EC2-2017`) contains usable question text. Official IIT Roorkee Session 1 and Session 2 papers must be re-sourced from verified educational repositories.
