# Phase 4: Production Acceptance Testing & End-to-End Verification Report

**Audit Date:** 2026-09-12  
**Audit Scope:** Full system read-only verification across Build, Runtime, CBT Logic, Scoring, Dataset Semantics, Cross-Component Parity, Solutions, Visual Assets, Historical Exceptions, Book Generation, and Security.  
**Operating Mode:** Read-Only Forensic Audit (Zero Source File Modifications).  

---

## 1. Executive Summary

A comprehensive, zero-trust read-only audit of the GATE ECE 2027 Preparation System was conducted. While the structural validation suites pass 11/11 tests, a forensic deep-dive into the runtime code, scoring engine, and dataset semantics identified **3 P0 Critical Defects** that must be resolved prior to public learner deployment:

1. **P0 - React Rules of Hooks Violation:** In [`gate_cbt_portal/src/components/Modals/VirtualCalculator.jsx`](file:///D:/Amit/amit/EC/EC/GATE_EC_2027_PREPARATION_SYSTEM/gate_cbt_portal/src/components/Modals/VirtualCalculator.jsx), an early return `if (!isOpen) return null;` precedes `useState`, `useRef`, and `useEffect` calls, violating React's fundamental contract and risking runtime crashes on modal toggle.
2. **P0 - Auto-Submit Timer State Loss:** In [`gate_cbt_portal/src/components/Exam/CbtExamScreen.jsx`](file:///D:/Amit/amit/EC/EC/GATE_EC_2027_PREPARATION_SYSTEM/gate_cbt_portal/src/components/Exam/CbtExamScreen.jsx), the countdown timer `useEffect` references `handleSubmitTestFinal` before declaration and closes over the initial empty `{}` state of `userAnswers`. If the timer expires, all candidate answers are wiped and an empty test is submitted.
3. **P0 - Marks to All (MTA) Scoring Inversion:** In [`gate_cbt_portal/src/components/Results/ResultDashboard.jsx`](file:///D:/Amit/amit/EC/EC/GATE_EC_2027_PREPARATION_SYSTEM/gate_cbt_portal/src/components/Results/ResultDashboard.jsx), the `MTA` branch is only checked under `q.type === 'NAT'`. However, all 6 official GATE MTA questions are `MCQ`. Candidates who attempt these questions are erroneously penalized `-0.66` marks instead of being awarded full `+2.00` marks.

Additionally, **4 P1 High Defects** were identified (MCQ compound answer evaluation, deselected MSQ array accounting, text duplication on `GATE_2014_Q11`, and an OCR typo `'b'` on `GATE_2020_Q27`).

---

## 2. Exact Commands Executed

All commands were executed in read-only mode from the repository root `D:/Amit/amit/EC/EC/GATE_EC_2027_PREPARATION_SYSTEM`:

1. **Build & Static Analysis:**
   ```bash
   cd gate_cbt_portal && npm run build
   npx oxlint
   ```
2. **Deterministic Scoring Forensic Test:**
   ```bash
   python scratch/phase4_scoring_forensic.py
   ```
3. **20-Dimension Dataset Semantic Audit:**
   ```bash
   python scratch/phase4_dataset_semantic_audit.py
   ```
4. **Cross-Component Bidirectional Parity Audit:**
   ```bash
   python scratch/phase4_cross_component_audit.py
   ```
5. **Solution Structural Quality Audit:**
   ```bash
   python scratch/phase4_solution_structural_audit.py
   ```
6. **Visual Asset & Variance Audit:**
   ```bash
   python scratch/phase4_visual_integrity_audit.py
   ```
7. **Historical Exceptions Audit:**
   ```bash
   python scratch/phase4_historical_exceptions_audit.py
   ```
8. **Security & Static Code Scanning:**
   ```bash
   python scratch/phase4_security_audit.py
   ```

---

## 3. Findings by Severity

### P0 — Critical (Immediate Release Blockers)

1. **`VirtualCalculator.jsx` (Lines 6–8): React Rules of Hooks Violation**
   - **File:** [`gate_cbt_portal/src/components/Modals/VirtualCalculator.jsx`](file:///D:/Amit/amit/EC/EC/GATE_EC_2027_PREPARATION_SYSTEM/gate_cbt_portal/src/components/Modals/VirtualCalculator.jsx#L6)
   - **Finding:** `if (!isOpen) return null;` executes before 7 React hooks (`useState` for `display`, `subDisplay`, `angleMode`, `memory`, `pos`; `useRef` for `isDragging`, `dragStart`; `useEffect`).
   - **Impact:** Dynamic mount/unmount triggers React internal hook mismatch errors (`Rendered fewer hooks than expected`), causing component crash in React 19.

2. **`CbtExamScreen.jsx` (Lines 49–62, 203): Auto-Submit Stale Closure & TDZ Bug**
   - **File:** [`gate_cbt_portal/src/components/Exam/CbtExamScreen.jsx`](file:///D:/Amit/amit/EC/EC/GATE_EC_2027_PREPARATION_SYSTEM/gate_cbt_portal/src/components/Exam/CbtExamScreen.jsx#L49-L62)
   - **Finding:** `setInterval` inside `useEffect` calls `handleSubmitTestFinal()` when `timeLeft <= 1`. `handleSubmitTestFinal` is declared on line 203 as a `const` and captured in a closure with dependency `[isUntimed]`.
   - **Impact:** When the 60/180-minute countdown expires, `handleSubmitTestFinal` reads `userAnswers` from the initial render (`{}`), submitting 0 attempted answers and wiping all student work.

3. **`ResultDashboard.jsx` (Lines 50–61, 78): MTA Scoring Failure for MCQs**
   - **File:** [`gate_cbt_portal/src/components/Results/ResultDashboard.jsx`](file:///D:/Amit/amit/EC/EC/GATE_EC_2027_PREPARATION_SYSTEM/gate_cbt_portal/src/components/Results/ResultDashboard.jsx#L50-L61)
   - **Finding:** `MTA` recognition is implemented only inside `else if (q.type === 'NAT')`. In the master dataset, all 6 MTA questions (`GATE_2016_Q40`, `GATE_2016_Q52`, `GATE_2016_Q61`, `GATE_2024_Q44`, `GATE_2024_Q48`, `GATE_2025_Q8`) are `MCQ`.
   - **Impact:** Any candidate selection evaluates `'A' === 'MTA'` (False), docking `-0.66` marks instead of awarding full marks (`+2.00`).

---

### P1 — High (Functional & Content Defects)

1. **`ResultDashboard.jsx` (Lines 50–61): Compound MCQ Multi-Key Rejection**
   - **File:** [`gate_cbt_portal/src/components/Results/ResultDashboard.jsx`](file:///D:/Amit/amit/EC/EC/GATE_EC_2027_PREPARATION_SYSTEM/gate_cbt_portal/src/components/Results/ResultDashboard.jsx#L50-L61)
   - **Finding:** For `GATE_2016_Q64`, the official key is `C ; D`. The MCQ branch checks strict equality `cleanU === cleanA` (`'C' === 'C ; D'` is False).
   - **Impact:** Selecting either valid option (`C` or `D`) results in an erroneous penalty of `-0.66` marks.

2. **`ResultDashboard.jsx` (Line 47): Deselected MSQ Empty Array Accounting**
   - **File:** [`gate_cbt_portal/src/components/Results/ResultDashboard.jsx`](file:///D:/Amit/amit/EC/EC/GATE_EC_2027_PREPARATION_SYSTEM/gate_cbt_portal/src/components/Results/ResultDashboard.jsx#L47)
   - **Finding:** `if (uAns !== undefined && uAns !== null && uAns !== '')` evaluates `[] !== ''` as `True`.
   - **Impact:** An MSQ where a user deselects all options retains `uAns = []`, which is counted as an attempted wrong question, incrementing `wrongCount` and distorting accuracy metrics.

3. **Master Dataset Text Duplication: `GATE_2014_Q11`**
   - **File:** [`02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv`](file:///D:/Amit/amit/EC/EC/GATE_EC_2027_PREPARATION_SYSTEM/02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv) (Record: `GATE_2014_Q11`)
   - **Finding:** `GATE_2014_Q11` contains the question text and options of `GATE_2014_Q1` ("The aircraft... take off as soon as its flight plan was filed"), while its official topic is *Basic Circuit Analysis & Laws / Linear Algebra* (Technical Q1: Non-holding matrix property, Answer: `D`).

4. **Master Dataset OCR Typo: `GATE_2020_Q27`**
   - **File:** [`02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv`](file:///D:/Amit/amit/EC/EC/GATE_EC_2027_PREPARATION_SYSTEM/02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv) (Record: `GATE_2020_Q27`)
   - **Finding:** `GATE_2020_Q27` is a NAT question on Gaussian white noise variance ($\int_5^7 W(t) dt$). The official key on Page 19 of `EC2020.pdf` is `6 to 6`. The dataset records `answer = 'b'` due to OCR misinterpretation of the glyph `6`.

---

### P2 — Medium (Inconsistencies & UI Polish)

1. **Question Bank Stale Answer Keys (18 Questions):**
   - 18 questions in [`04_QUESTION_BANK/YEARWISE/*.md`](file:///D:/Amit/amit/EC/EC/GATE_EC_2027_PREPARATION_SYSTEM/04_QUESTION_BANK/YEARWISE) contain un-synchronized coaching keys (notably `GATE_2013_Q56–Q65` having coaching letters instead of official keys `D, C, C, B, D, D, D, B, A`).
2. **GATE 2009 Phantom Records in CBT Portal (25 Questions):**
   - The physical 2009 exam paper contained only 60 questions. The 25 phantom records (`GATE_2009_Q61`–`Q85`) appear in the CBT portal with placeholder text instead of being filtered out.
3. **Book Generation Pipeline Points to Outdated Candidate Dataset:**
   - [`11_BOOK_GENERATION/generate_all_subject_books.py`](file:///D:/Amit/amit/EC/EC/GATE_EC_2027_PREPARATION_SYSTEM/11_BOOK_GENERATION/generate_all_subject_books.py#L20) hardcodes `V5_PATH` to `MASTER_QUESTION_DATASET_V5_CANDIDATE.csv` (1,170 questions, 2012–2026) rather than the canonical 1,555-question `MASTER_QUESTION_DATASET.csv`.
4. **Static Linter Warnings (19 Warnings):**
   - `oxlint` flagged 19 unused imports and variables across `PracticeLaunchpad.jsx`, `QuestionView.jsx`, and `ResultDashboard.jsx`.

---

### P3 — Low (Minor Maintenance)

1. **Vite Bundle Optimization:** Single production chunk `dist/assets/index-CT8mY8n1.js` is 1.86 MB uncompressed (240 kB gzip) due to embedding all 1,555 questions statically in `questions.json`.
2. **Markdown Non-breaking Spaces:** Several range answers in `04_QUESTION_BANK` utilize `\xa0` instead of standard ASCII space.

---

## 4. Deterministic Scoring Forensic Test Results

A 17-case deterministic test suite was executed against the exact logic implemented in `ResultDashboard.jsx`:

```
================================================================================
 DETERMINISTIC SCORING FORENSIC COMPARISON
================================================================================
[PASS] TC01 (1-mark MCQ correct): Expected = +1.00 | Actual = +1.00
[PASS] TC02 (1-mark MCQ incorrect): Expected = -0.33 | Actual = -0.33
[PASS] TC03 (2-mark MCQ correct): Expected = +2.00 | Actual = +2.00
[PASS] TC04 (2-mark MCQ incorrect): Expected = -0.66 | Actual = -0.66
[PASS] TC05 (1-mark MSQ correct): Expected = +1.00 | Actual = +1.00
[PASS] TC06 (MSQ partial selection (0 marks, no negative)): Expected = +0.00 | Actual = +0.00
[PASS] TC07 (MSQ wrong selection (0 marks, no negative)): Expected = +0.00 | Actual = +0.00
[PASS] TC08 (NAT correct exact): Expected = +1.00 | Actual = +1.00
[PASS] TC09 (NAT range answer with 'to'): Expected = +2.00 | Actual = +2.00
[PASS] TC10 (NAT range answer with ':'): Expected = +2.00 | Actual = +2.00
[PASS] TC11 (NAT compound range with ';'): Expected = +2.00 | Actual = +2.00
[PASS] TC12 (NAT incorrect (0 marks, no negative)): Expected = +0.00 | Actual = +0.00
[PASS] TC13 (NAT unanswered): Expected = +0.00 | Actual = +0.00
[DISCREPANCY] TC14 (MTA MCQ with attempt (Expected: 2.0)): Expected = +2.00 | Actual = -0.66
[DISCREPANCY] TC15 (MTA MCQ unattempted (Expected: 2.0)): Expected = +2.00 | Actual = +0.00
[DISCREPANCY] TC16 (Compound MCQ with C selected (Expected: 2.0)): Expected = +2.00 | Actual = -0.66
[PASS] TC17 (MSQ deselected to [] (Expected: unattempted)): Expected = +0.00 | Actual = +0.00
--------------------------------------------------------------------------------
Total Test Cases: 17 | Passed: 14 | Discrepancies: 3
```

---

## 5. Cross-Component Bidirectional Verification

| Comparison Pair | Status | Match Count | Discrepancies | Notes |
| :--- | :--- | :--- | :--- | :--- |
| **Master $\leftrightarrow$ CBT** | **100% Parity** | 1,555 / 1,555 | 0 mismatches | Identical question IDs, types, marks, answers |
| **Master $\leftrightarrow$ Solutions** | **100% Parity** | 780 / 780 | 0 mismatches | 100% subject allocation and answer agreement |
| **Master $\leftrightarrow$ Visual Map** | **100% Parity** | 1,086 / 1,086 | 0 mismatches | All visual paths mapped cleanly |
| **Master $\leftrightarrow$ Question Bank** | **Partial Divergence** | 1,479 / 1,555 | 18 answer diffs; 76 legacy omissions | 76 omissions match documented legacy gap records |

---

## 6. Historical Exceptions Audit

- **GATE 2009 Phantom Records (Q61–Q85):**
  - Physical exam contained only 60 questions.
  - Correctly filtered out from Question Bank and Book Candidate datasets.
  - Leaked into CBT portal (requires filtering `if (year === 2009 && qn > 60)`).
- **GATE 2017 Session 1 Stream Corruption:**
  - White placeholders generated during extraction are preserved in `08_VISUAL_ASSETS/2017/` to ensure 100% SHA-256 byte-for-byte baseline integrity.
- **Legacy 2007–2011 Question Answers:**
  - 385 questions with `Refer to official card` properly isolated.

---

## 7. Security & Robustness Audit

- **Dynamic HTML (`dangerouslySetInnerHTML`):** 0 instances.
- **Code Execution (`eval`, `new Function`):** 0 instances.
- **Hardcoded Secrets / Credentials:** 0 instances.
- **Local Storage:** 4 calls strictly storing user bookmark IDs and exam history timestamps; no tokens or user PII.
- **Development URLs in Production Code:** 0 instances.
- **Math Evaluation Safety:** `VirtualCalculator.jsx` utilizes an explicit token-based switch-case evaluator rather than `eval()`.

---

## 8. Production Readiness Scorecard

| Area | Status | Key Evaluation Criteria |
| :--- | :---: | :--- |
| 1. Build Integrity | **PASS** | Vite production build produces clean dist bundle with 0 errors |
| 2. Runtime Integrity | **FAIL** | React Rules of Hooks violation in `VirtualCalculator.jsx`, auto-submit state loss in `CbtExamScreen.jsx` |
| 3. CBT Functional Integrity | **CONDITIONAL PASS** | Practice launchpad, exam screen, question view, and review modals functional; auto-submit timer flawed |
| 4. Scoring Integrity | **FAIL** | MTA MCQ penalized, compound MCQ penalized, deselected MSQ array counted as wrong |
| 5. Dataset Integrity | **CONDITIONAL PASS** | 1,553/1,555 records valid; 2 isolated defects (`GATE_2014_Q11` text, `GATE_2020_Q27` typo) |
| 6. Cross-Component Integrity | **CONDITIONAL PASS** | Master/CBT/Solutions 100% synchronized; 18 answer keys divergent in Question Bank |
| 7. Solution Integrity | **PASS** | 780 solutions strictly mapped to canonical subjects, 0 broken images, 0 template leaks |
| 8. Visual Integrity | **PASS** | 1,195 images valid, 0 zero-byte, 0 broken references, 100% baseline SHA-256 integrity |
| 9. Historical Exceptions | **CONDITIONAL PASS** | White placeholders and legacy cards isolated; 2009 phantoms leak into CBT |
| 10. Book Generation | **CONDITIONAL PASS** | All generation files exist; script hardcoded to older 1,170-question dataset |
| 11. Security & Robustness | **PASS** | Zero unsafe eval, zero dangerouslySetInnerHTML, zero credential leaks |

---

## 9. Scorecard Summary & Verdict

- **TOTAL PASS:** 4
- **TOTAL CONDITIONAL PASS:** 5
- **TOTAL FAIL:** 2

### Final Recommendation: **CONDITIONAL GO / NO-GO FOR IMMEDIATE LEARNER EXAM DEPLOYMENT**

> **Formal Assessment:**  
> The system has achieved remarkable structural and data recovery maturity: 1,555 master questions, 1,195 verified visuals, 780 subjectwise solutions, and 100% baseline PDF/asset SHA-256 integrity.  
> However, because **students taking live timed tests will experience state loss on timer expiration** and **will receive negative marks on official GATE MTA questions**, production deployment must be gated until the authorized Phase 5 remediation resolves the identified P0 and P1 items.

---

## 10. Audit File Tracking

- **Files Inspected:**
  - `gate_cbt_portal/package.json`
  - `gate_cbt_portal/src/components/Modals/VirtualCalculator.jsx`
  - `gate_cbt_portal/src/components/Exam/CbtExamScreen.jsx`
  - `gate_cbt_portal/src/components/Results/ResultDashboard.jsx`
  - `gate_cbt_portal/src/components/Launchpad/PracticeLaunchpad.jsx`
  - `gate_cbt_portal/src/components/Question/QuestionView.jsx`
  - `02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv`
  - `02_MASTER_DATASET/MASTER_QUESTION_DATASET.json`
  - `02_MASTER_DATASET/QUESTION_IMAGE_MAP.csv`
  - `gate_cbt_portal/src/data/questions.json`
  - `05_SOLUTIONS/SUBJECTWISE_SOLUTIONS/*.md` (10 files)
  - `04_QUESTION_BANK/YEARWISE/*.md` (23 files)
  - `11_BOOK_GENERATION/generate_all_subject_books.py`
  - `11_BOOK_GENERATION/generate_subject_book.py`
  - `11_BOOK_GENERATION/data/MASTER_QUESTION_DATASET_V5_CANDIDATE.csv`
  - `EC_SOURCE/EC2014.pdf`, `EC_SOURCE/EC2020.pdf`
- **Files Modified:**
  - **NONE** (Audit performed strictly in read-only mode).
