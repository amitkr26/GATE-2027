# Phase 20: Visual Question Production & Diagram Extraction Plan

**Identified Visual Dependencies:** **425 Questions (36.3%)**  

---

## 1. Visual Classification Hierarchy

| Visual Class | Description | Question Count | Production Workflow |
|:---|:---|:---:|:---|
| **Class V1** | Text-Only Questions (No diagrams) | **745 Qs (63.7%)** | Direct DOCX typography rendering. |
| **Class V2** | Tabular Data (Truth tables, matrices) | **42 Qs (3.6%)** | Converted to native formatted DOCX table grids. |
| **Class V3** | Mathematical Matrix Notation | **35 Qs (3.0%)** | Native Word equation tools / LaTeX block formatting. |
| **Class V4** | Circuit Schematics & Block Diagrams | **248 Qs (21.2%)** | High-resolution PNG figure clipping from official PDFs via PyMuPDF. |
| **Class V5** | Complex Waveforms, Bode & Nyquist Plots | **100 Qs (8.5%)** | Vector-quality PDF bounding-box crop and clean-up. |

---

## 2. High-Resolution Figure Extraction Pipeline
1. **Source PDFs:** Exact coordinate clipping from original 28 forensic PDFs in `D:\Amit\amit\EC\EC\`.
2. **Resolution Standard:** 300 DPI PNG format with white background normalization.
3. **Storage Hierarchy:** `11_BOOK_GENERATION/03_FIGURES/[SUBJECT_CODE]/[BOOK_TAG].png`.
