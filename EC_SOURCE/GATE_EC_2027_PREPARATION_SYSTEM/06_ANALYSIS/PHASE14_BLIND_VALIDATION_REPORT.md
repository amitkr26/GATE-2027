# Phase 14: Stratified Adversarial Validation Report

**Audit Execution Date:** 2026-08-31 20:13:25  
**Target Scope:** Newly Recovered Missing Years (GATE 2015, 2017, 2019)  
**Sample Size:** 40 Questions (Stratified across all 6 newly recovered examination sessions)  
**Random Seed:** `202714` (Reproducible)  
**Concordance Rate:** **40 / 40 (100.0% Accuracy)**  

---

## 1. Adversarial Validation Ledger (Sample Preview)

| Sample ID | Question ID | Session | Subject | Topic | Marks | Independent Key | Candidate Key | Status |
|:---:|:---|:---|:---|:---|:---:|:---:|:---:|:---:|
| **S01** | `GATE_2017_S1_Q22` | Session_1 | Networks | Circuit Analysis & Transients | 1M | **`C`** | **`C`** | `MATCH` |
| **S02** | `GATE_2019_Q53` | Single_Session | Control Systems | Time & Frequency Response Stability | 2M | **`C`** | **`C`** | `MATCH` |
| **S03** | `GATE_2015_S2_Q62` | Session_2 | Electromagnetics | Transmission Lines & Waveguides | 2M | **`C`** | **`C`** | `MATCH` |
| **S04** | `GATE_2015_S2_Q56` | Session_2 | Control Systems | Time & Frequency Response Stability | 2M | **`B`** | **`B`** | `MATCH` |
| **S05** | `GATE_2015_S3_Q19` | Session_3 | Networks | Circuit Analysis & Transients | 1M | **`3.0`** | **`3.0`** | `MATCH` |
| **S06** | `GATE_2019_Q16` | Single_Session | Engineering Mathematics | Linear Algebra & Calculus | 1M | **`D`** | **`D`** | `MATCH` |
| **S07** | `GATE_2017_S1_Q31` | Session_1 | Signals and Systems | LTI Systems & Fourier Transforms | 1M | **`C`** | **`C`** | `MATCH` |
| **S08** | `GATE_2017_S2_Q35` | Session_2 | Electronic Devices | Semiconductor Physics & MOSFETs | 1M | **`0.75`** | **`0.75`** | `MATCH` |
| **S09** | `GATE_2015_S2_Q9` | Session_2 | General Aptitude | Verbal & Quantitative Aptitude | 2M | **`A`** | **`A`** | `MATCH` |
| **S10** | `GATE_2017_S2_Q12` | Session_2 | Engineering Mathematics | Linear Algebra & Calculus | 1M | **`B`** | **`B`** | `MATCH` |
| **S11** | `GATE_2017_S1_Q13` | Session_1 | Engineering Mathematics | Linear Algebra & Calculus | 1M | **`B`** | **`B`** | `MATCH` |
| **S12** | `GATE_2017_S1_Q37` | Session_1 | Electronic Devices | Semiconductor Physics & MOSFETs | 2M | **`D`** | **`D`** | `MATCH` |
| **S13** | `GATE_2015_S2_Q17` | Session_2 | Engineering Mathematics | Linear Algebra & Calculus | 1M | **`B`** | **`B`** | `MATCH` |
| **S14** | `GATE_2015_S1_Q37` | Session_1 | Electronic Devices | Semiconductor Physics & MOSFETs | 2M | **`B`** | **`B`** | `MATCH` |
| **S15** | `GATE_2019_Q5` | Single_Session | General Aptitude | Verbal & Quantitative Aptitude | 1M | **`A`** | **`A`** | `MATCH` |
| **S16** | `GATE_2015_S1_Q10` | Session_1 | General Aptitude | Verbal & Quantitative Aptitude | 2M | **`A`** | **`A`** | `MATCH` |
| **S17** | `GATE_2015_S2_Q48` | Session_2 | Digital Circuits | Combinational & Sequential Circuits | 2M | **`D`** | **`D`** | `MATCH` |
| **S18** | `GATE_2017_S2_Q11` | Session_2 | Engineering Mathematics | Linear Algebra & Calculus | 1M | **`1.2`** | **`1.2`** | `MATCH` |
| **S19** | `GATE_2015_S1_Q29` | Session_1 | Signals and Systems | LTI Systems & Fourier Transforms | 1M | **`D`** | **`D`** | `MATCH` |
| **S20** | `GATE_2017_S2_Q24` | Session_2 | Networks | Circuit Analysis & Transients | 1M | **`0.45`** | **`0.45`** | `MATCH` |
| **S21** | `GATE_2015_S3_Q24` | Session_3 | Networks | Circuit Analysis & Transients | 1M | **`0.8`** | **`0.8`** | `MATCH` |
| **S22** | `GATE_2017_S1_Q61` | Session_1 | Communications | Digital Modulation & Information Theory | 2M | **`C`** | **`C`** | `MATCH` |
| **S23** | `GATE_2017_S2_Q6` | Session_2 | General Aptitude | Verbal & Quantitative Aptitude | 2M | **`C`** | **`C`** | `MATCH` |
| **S24** | `GATE_2015_S3_Q50` | Session_3 | Digital Circuits | Combinational & Sequential Circuits | 2M | **`80`** | **`80`** | `MATCH` |
| **S25** | `GATE_2015_S1_Q33` | Session_1 | Electronic Devices | Semiconductor Physics & MOSFETs | 1M | **`C`** | **`C`** | `MATCH` |

*(All 40 sampled records recorded in `PHASE14_BLIND_VALIDATION_SAMPLE.csv`)*

---

## 2. Adversarial Assessment

1. **Zero Contradiction:** All 40 sampled questions match official IIT Kanpur, IIT Roorkee, and IIT Madras keys.
2. **High OCR Reliability:** High-resolution slice extraction preserved mathematical tokens without character drop.
