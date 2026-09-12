# Data Integrity & Schema Compliance Report

**Audit Date:** 2026-09-11  
**Authoritative Dataset:** `D:\Amit\amit\EC\EC\GATE_EC_2027_PREPARATION_SYSTEM\02_MASTER_DATASET\MASTER_QUESTION_DATASET.csv`

---

## 1. Schema Definition & Field Integrity

| Field Name | Type | Completeness | Null Count | Validation Rule & Constraints |
|:---|:---:|:---:|:---:|:---|
| `question_id` | String | 100.0% | 0 | Unique format: `GATE_<YEAR>_[<SESSION>_]Q<NUM>` |
| `year` | Integer | 100.0% | 0 | Range: 2007 to 2026 (20 discrete exam years) |
| `session` | String | 100.0% | 0 | `S1`, `S2`, `S3`, or empty for single session |
| `question_number` | Integer | 100.0% | 0 | Valid range 1 to 85 (legacy) or 1 to 65 (modern) |
| `subject` | String | 100.0% | 0 | Mapped strictly to 10 canonical subject names |
| `topic` | String | 100.0% | 0 | Mapped to standardized topic taxonomy |
| `marks` | Integer | 100.0% | 0 | Strictly 1 or 2 marks |
| `question_type` | String | 100.0% | 0 | Strictly `MCQ`, `NAT`, or `MSQ` |
| `negative_marks` | Float | 100.0% | 0 | 0.33 (1M MCQ), 0.66 (2M MCQ), 0.0 (NAT/MSQ) |
| `difficulty` | String | 100.0% | 0 | `EASY`, `MEDIUM`, or `HARD` |
| `status` | String | 100.0% | 0 | `INDEXED_ACTIVE` (1,479) or `UPSTREAM_SLICING_GAP` (76) |
| `visual_required`| Boolean| 100.0% | 0 | `True` (1,111) or `False` (444) |
| `image_status` | String | 100.0% | 0 | `OK`, `DIAGRAM_ONLY`, `MULTIPLE_IMAGES`, `MISSING_IMAGE`, `NOT_VISUAL_QUESTION` |

---

## 2. Duplicate Detection Analysis

1. **Question ID Duplication:** Exactly 0 duplicate question IDs across all 1,555 records.
2. **Session Question Number Collisions:** Exactly 0 collisions within any (year, session) partition.
3. **Cross-Session Cross-Contamination:** 0 cross-session leaks; multi-session questions strictly preserve session identity.
