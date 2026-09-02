# OCR Feasibility Pilot & Technical Evaluation Report

**Target Scope:** Scanned Image Papers (2007, 2008, 2009, 2010, 2011, 2015, 2019)  
**Resolution Baseline:** 1650 × 2200 pixels (300 DPI raster renders)  

---

## 1. Technical Evaluation Criteria

| Evaluation Dimension | Risk Factor | Observed Behavior on Representative Pages | Feasibility Rating |
|:---|:---|:---|:---:|
| **Question Number Recognition** | Low | High contrast bold text (`Q.1`, `Q.2`, `Statement for Linked`) allows reliable segmentation. | **PASS** |
| **Mathematical Symbols & Equations** | High | Subscripts ($\omega_c$, $V_{TH}$), integrals ($\int_{-\infty}^{\infty}$), and fraction bars risk dropouts under pure OCR. | **MANUAL REVIEW REQUIRED** |
| **Circuit Diagrams & Schematics** | High | BJT/MOSFET circuits, Bode plots, and state diagrams cannot be converted to text and must be cropped as high-res PNG artifacts. | **RASTER CROP REQUIRED** |
| **Option Structure (MCQ/NAT)** | Medium | Two-column / four-column layout requires bounding-box spatial parsing to prevent option scrambling. | **PASS** |

---

## 2. Source Classification Tiers

- **TIER A — Direct Text Safe (Current Analytical Core):**
  - `2012, 2013, 2014, 2016, 2018, 2020, 2021, 2022, 2023, 2024, 2025, 2026` (12 Years | 780 Questions)
  - *Status:* 100% Direct Text Extracted, Zero OCR distortion.

- **TIER B — OCR Usable with Verification (High Resolution Scans):**
  - `2007, 2008, 2009, 2010, 2011, 2019` (6 Years | ~460 Questions)
  - *Status:* 300 DPI scans suitable for Tesseract / Vision extraction with circuit diagram image cropping and formula review.

- **TIER C — OCR Unreliable / Corrupted Payload:**
  - `2015` (TCS iON image slices) & `2017` (Corrupted binary / empty template).
  - *Status:* Strictly excluded from automatic extraction; requires clean PDF re-sourcing.
