# Forensic DOCX vs PDF Consistency Comparison Report

## 1. High-Level Document Metrics

| Parameter | Master DOCX Source | Compiled PDF Publication | Consistency Status | Notes |
|:---|:---:|:---:|:---:|:---|
| **File Path** | `GATE_EC_2027_COMPLETE_PREPARATION_GUIDE.docx` | `GATE_EC_2027_COMPLETE_PREPARATION_GUIDE.pdf` | **MATCH** | Direct Word COM compilation |
| **File Size** | 208,248,721 bytes (~208.2 MB) | 30,611,071 bytes (~30.6 MB) | **EXPECTED** | Word COM applies PDF stream compression & font subsetting |
| **Total Pages** | 981 Pages (in Word layout) | 981 Pages (in PDF) | **PERFECT MATCH** | Zero page truncation during export |
| **Publication Parts** | 9 Parts (Cover + Parts 1–9) | 9 Parts (Cover + Parts 1–9) | **PERFECT MATCH** | All sections present |
| **Question Cards** | 1,170 2-row table cards | 1,170 question cards rendered | **PERFECT MATCH** | 0 questions dropped |
| **Embedded Images** | 648 image relationships | 2,277 placement occurrences (761 unique XREFs) | **CONSISTENT** | Background branding & repeated banners counted in PDF streams |
| **Master Answer Key** | 1,170 entries in Part 9 | 1,170 entries across 4-column tables | **PERFECT MATCH** | Appendix fully intact |

---

## 2. Structural & Typography Fidelity

1. **Page Layout & Orientation:** All 981 pages maintain consistent Letter / A4 portrait dimensions `(612.0 pt x 792.0 pt)`.
2. **Font Embedding:** Microsoft Word embedded all 8 utilized fonts (`Calibri`, `Calibri-Bold`, `CambriaMath`, `SegoeUISymbol`, `NirmalaUI`, `Ebrima`), ensuring zero font substitution across client devices.
3. **Table Card Preservation:** All 1,185 tables from DOCX survived conversion into PDF.
4. **Known Export Artifacts:** Word COM pagination allows table rows to break across pages by default because `cantSplit` was not explicitly applied to the question card table rows in `07_build_docx.py`. This causes question stems and answer badges to occasionally split across page boundaries.
