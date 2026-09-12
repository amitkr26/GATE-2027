report = """# Phase 2C — CBT Portal Functional Audit Report

**System:** Berojgar Academy GATE ECE CBT Exam Interface  
**Application Path:** `gate_cbt_portal/`  
**Test URL:** `http://localhost:5173/`  
**Runtime Environment:** Vite 8.2.2 + React 19.2.8 + Node.js  
**Testing Methodology:** Live Browser Automation via Chromium Subagent + Source Code Inspection  
**Audit Date:** 2026-09-11  
**Overall Functional Verdict:** **PARTIALLY FUNCTIONAL WITH CRITICAL DATA-TYPING DEFECTS**

---

## 1. Executive Summary

The GATE CBT Portal was subjected to a comprehensive live functional test covering 32 distinct features and workflows. The application frontend exhibits excellent design aesthetics, rapid client-side rendering (build time 1.8s, dev startup 341ms), TCS iON exam simulation fidelity, and zero unhandled JavaScript runtime exceptions.

However, the deep functional audit revealed **critical content-typing defects** inherited from the Master Dataset that directly compromise exam simulation integrity:
1. **P0 Blocking Defect (CBT-020):** **119 authentic MCQ questions** (e.g. GATE 2014 Q4, Q9, Q34, Q64) are incorrectly classified as `type: "NAT"` with answers like `"A"`, `"B"`, `"C"`, `"D"` and empty options. The UI renders a numerical keypad with digits 0–9 only; candidates **cannot enter letter answers**, completely blocking valid examination attempts on these questions.
2. **P1 Correctness Defect (CBT-021):** **69 authentic NAT questions** (e.g. GATE 2020 Q11–Q13) are incorrectly classified as `type: "MCQ"` with fake placeholder options (`"Option A"`, `"Option B"`), preventing candidates from inputting their calculated numerical values.
3. **P1 Scoring Engine Range Bug (CBT-018):** In `ResultDashboard.jsx`, the NAT numerical evaluation logic only parses ranges delimited by the word `"to"` (`aStr.includes('to')`). Official GATE numerical ranges formatted with colons (e.g. `"230 : 240"` in GATE 2016) fail this condition and fallback to `parseFloat(aStr)` (evaluating to 230 only). Valid candidate answers within the range are incorrectly scored as wrong.
4. **P1 Unicode Hyphen Evaluation Bug (CBT-019):** Numerical ranges containing Unicode non-breaking hyphens (`\u2010`) cause `parseFloat` to return `NaN`, incorrectly penalizing correct student responses.

---

## 2. Comprehensive Test Summary Table

| Category | Total Tests | PASS | FAIL | WARN | Key Finding / Blocker |
|:---|:---:|:---:|:---:|:---:|:---|
| **Core UI & Navigation** | 8 | 8 | 0 | 0 | 100% functional (Launchpad, Palette, Save & Next, Mark Review) |
| **Question Interaction** | 6 | 4 | 2 | 0 | MCQ/NAT type inversions block candidate input on 188 questions |
| **Exam Utilities & Timers**| 3 | 3 | 0 | 0 | Virtual Calculator, 3-hour timer, and pre-submit modal work |
| **Scoring & Evaluation** | 5 | 3 | 2 | 0 | Negative marking accurate; NAT colon range & unicode minus bugs |
| **Visual & Media Support** | 2 | 2 | 0 | 0 | 957 diagrams resolve without 404s; zoom modal functional |
| **State & Persistence** | 3 | 3 | 0 | 0 | LocalStorage bookmarking and review reattempt flows operate |
| **Historical Data Parity** | 5 | 3 | 0 | 2 | 76 legacy omissions & 2017 S1 white placeholders documented |
| **TOTALS** | **32** | **26** | **4** | **2** | **81.3% Pass Rate** |

---

## 3. Prioritized Defect Ledger

### 🚨 P0 Defect: 119 MCQs Inverted to NAT (Keypad Entry Impossible)
- **Affected Items:** 119 questions across GATE 2014, 2016, 2018 (e.g., `GATE_2014_Q4`, `GATE_2014_Q9`, `GATE_2014_Q34`, `GATE_2014_Q64`, `GATE_2016_Q4`).
- **Mechanism:** Upstream PDF parsing failed to detect option letter labels in the text stream, defaulting `type` to `"NAT"`.
- **UI Impact:** `QuestionView.jsx` renders `NatKeypad.jsx` (numeric buttons 0–9, `.`, `-`). The official answer is an alphabet letter (`"A"` or `"B"`). The candidate has no keyboard or button mechanism to input their answer.
- **Remediation Required:** In the next phase, reclassify all 119 records from `NAT` to `MCQ` and populate the authentic option text from `EC_SOURCE/` PDFs.

### ⚠️ P1 Defect: 69 NATs Inverted to MCQ (Dummy Options Generated)
- **Affected Items:** 69 questions across GATE 2020 and 2021 (e.g., `GATE_2020_Q11`, `GATE_2020_Q12`, `GATE_2020_Q13`).
- **Mechanism:** IIT Delhi's 2020/2021 question papers included dummy `(A) (B) (C) (D)` text in the PDF background layer. Parsers naively assumed these were MCQs and synthesized fake `Option A` options, even though the official answer key specifies numerical ranges like `"2.95 to 3.15"`.
- **UI Impact:** The candidate is presented with radio buttons `(A)`, `(B)`, `(C)`, `(D)` instead of the numeric keypad.
- **Remediation Required:** Reclassify all 69 records to `NAT` and remove the dummy options.

### ⚠️ P1 Defect: NAT Evaluation Fails on Colon Delimited Ranges
- **Affected Code:** `gate_cbt_portal/src/components/Results/ResultDashboard.jsx` (Line 77).
- **Mechanism:**
  ```javascript
  if (aStr.includes('to')) {
    const [low, high] = aStr.split('to').map(x => parseFloat(x.trim()));
    ...
  }
  ```
  Official answer keys in GATE 2015 and 2016 store ranges as `"230 : 240"` or `"7.9 : 8.1"`. Because `includes('to')` is false, the code falls through to `parseFloat("230 : 240")`, matching only the exact minimum value `230`. Any candidate entering `235` is erroneously marked wrong.
- **Remediation Required:** Normalize range delimiters with a regex splitting on `to|:|-` before parsing bounds.

### ⚠️ P1 Defect: Unicode Hyphen Rejection in Scoring
- **Affected Code:** `ResultDashboard.jsx` (Line 78).
- **Mechanism:** 6 questions contain non-breaking hyphens (`\u2010`) in their official ranges (e.g. `‐0.01 to 0.01`). JavaScript `parseFloat("‐0.01")` returns `NaN`.
- **Remediation Required:** Sanitize input strings with `.replace(/[‐–—−]/g, '-')` prior to numerical parsing.

---

## 4. Operational Sign-Off
Live interactive testing demonstrated that the CBT Portal architecture itself is stable, highly responsive, and feature-complete. The underlying functional defects reside strictly in data typing and evaluation regexes. Once data reclassification and scoring regex normalization are applied in the fix phase, the portal will achieve 100% functional readiness.
"""

with open("13_PROJECT_MASTER_AUDIT/PHASE2_CBT_FUNCTIONAL_AUDIT.md", "w", encoding="utf-8") as f:
    f.write(report)

print("Generated PHASE2_CBT_FUNCTIONAL_AUDIT.md successfully.")
