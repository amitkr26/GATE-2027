# Forensic Claim Reconciliation Report

This document reconciles all conflicting metrics, claims, and drafting inconsistencies identified across previous documentation and build logs.

---

### Claim: 1,170 Authoritative Questions & 1,800 Marks

- **Claimed Source:** `Final Validation Report & Build Logs`
- **Actual Physical Evidence:** 1,170 questions across 18 papers reconciled in CSV, XLSX, DOCX, and PDF. Exactly 100.0 marks per paper (18 x 100 = 1,800.0 marks).
- **Audit Verdict:** `CONFIRMED`
- **Technical Explanation:** Forensic row-by-row and card-by-card audit confirmed 0 missing questions and 0 marks discrepancy across all 18 papers.

---

### Claim: 390 Official Question Cards from GATE 2015, 2017, and 2019

- **Claimed Source:** `Summary & Walkthrough`
- **Actual Physical Evidence:** 2015 (3 sessions x 65 = 195) + 2017 (2 sessions x 65 = 130) + 2019 (1 session x 65 = 65) = exactly 390 full question cards exist on disk and are referenced in build script.
- **Audit Verdict:** `CONFIRMED`
- **Technical Explanation:** All 390 question cards were extracted at 300 DPI from the original TCS iON PDFs, cross-page stitched, and validated.

---

### Claim: 228 Full Question Cards

- **Claimed Source:** `Intermediate Progress Summary Draft`
- **Actual Physical Evidence:** Filesystem scan shows 390 full question cards on disk, not 228.
- **Audit Verdict:** `FALSE (OBSOLETE DRAFT METRIC)`
- **Technical Explanation:** The number 228 was an intermediate milestone snapshot before GATE 2017 Session 2 (65 Qs) and GATE 2019 (65 Qs) visual extractions were completed. It should not appear in final reports.

---

### Claim: 425 Schematics & Diagrams in Manifest

- **Claimed Source:** `VISUAL_ASSET_MANIFEST.csv`
- **Actual Physical Evidence:** VISUAL_ASSET_MANIFEST.csv contains 425 cataloged diagram dependencies. Standalone schematics on disk total 263 (total disk assets 653 minus 390 question cards).
- **Audit Verdict:** `PARTIALLY CONFIRMED`
- **Technical Explanation:** The manifest catalogs 425 historical visual questions. Some shared diagrams or multi-part questions reference overlapping assets, resulting in 263 distinct standalone diagram PNG files on disk.

---

### Claim: 653 Visual Assets vs 648 Inline in Book

- **Claimed Source:** `Validation Summary vs Build Output`
- **Actual Physical Evidence:** 653 PNG files exist in 08_VISUAL_ASSETS/. DOCX relationship inspection verifies exactly 648 embedded image parts.
- **Audit Verdict:** `CONFIRMED`
- **Technical Explanation:** 653 assets reside in the master asset library; exactly 648 are embedded in the master book. The 5 unplaced images are auxiliary/alternate crops (e.g. overview plots) retained in the library.

---

### Claim: 100% PASS — Publication Integrity Certified

- **Claimed Source:** `FINAL_PUBLICATION_VALIDATION_REPORT.md`
- **Actual Physical Evidence:** While question counts and answers are 100% reconciled, layout forensics detect 140+ split cards across page breaks, orphan section headings, and 390 standardized template solutions rather than full manual derivations.
- **Audit Verdict:** `PARTIALLY CONFIRMED (OVERSTATED COMMERCIAL READINESS)`
- **Technical Explanation:** The previous validation script checked only database counts and paragraph numbers, ignoring print formatting, table row splitting, and solution depth.

---

