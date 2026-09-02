# Dataset Lineage, Evolution & Version Map

**Target System:** `D:\Amit\amit\EC\EC\GATE_EC_2027_PREPARATION_SYSTEM\02_MASTER_DATASET\`  

---

## 1. Physical Dataset Verification & Checksums

| Dataset Filename | Row Count | Column Count | File Size (Bytes) | SHA-256 Checksum | Historical Purpose & Current Role |
|:---|:---:|:---:|:---:|:---:|:---|
| `MASTER_QUESTION_DATASET_V5_CANDIDATE.csv` | **1,170** | **25** | 1,046,829 | `5509d44701ff2354a151bd70660afe9fd2df3248bd82a7608439d395842ce36f` | **PRIMARY AUTHORITATIVE DATASET** (All 18 Papers, 15 Years, 100% Verified). |
| `MASTER_QUESTION_DATASET_V4_FINAL_AUDITED.csv` | **780** | **22** | 829,442 | `39fec122c0f2644196614424002773746ec3bfe0538e306fda82949dc7189a46` | **CERTIFIED IMMUTABLE BASELINE** (Phase 13 Certified Core 12 Papers). |
| `MASTER_QUESTION_DATASET_FINAL.csv` | **780** | **21** | 818,618 | `771b3a3d13af9c437004c4e3c8b9d891a90142b867e5c433b6a362254012b614` | **Historical V4 Candidate** (Pre-Phase 13 Baseline). |
| `MASTER_QUESTION_DATASET.csv` | **780** | **21** | 818,618 | `771b3a3d13af9c437004c4e3c8b9d891a90142b867e5c433b6a362254012b614` | **Historical V4 Candidate** (Pre-Phase 13 Baseline). |

---

## 2. Dataset Evolution Timeline

```text
V1 / V2 Baseline (Phases 0–10)
└── 780 Questions across 12 Papers (130 unanswered gaps)

V3 Recovery (Phases 11–12)
└── 780 Questions (19 pilot recoveries + 110 batch recoveries)

V4 Final Audited (Phase 13)
└── 780 Questions, 100% Verified, Certified Single-Session Baseline (SHA-256: 39fec122...)

V5 Candidate (Phase 14–20)
└── 1,170 Questions across 18 Papers (Recovered 2015 3 Shifts, 2017 2 Shifts, 2019 1 Shift)
└── 100% Corroborated Answers, 0 Duplicates, Reconciled with Publishing Taxonomy
```
