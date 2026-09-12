# Data Dictionary: Canonical Question Schema

This document defines the schema, data types, allowable values, and semantic rules for `02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv`.

---

| Column Name | Type | Allowed Values / Format | Description |
|:---|:---:|:---|:---|
| `question_id` | String | `GATE_<YYYY>_[<SESS>_]Q<NUM>` | Unique primary identifier for every examination question. |
| `year` | Integer | `2007` to `2026` | Official examination year. |
| `session` | String | `S1`, `S2`, `S3`, or empty `""` | Examination session/shift identifier for multi-session exams. |
| `question_number` | Integer | `1` to `85` (legacy) or `1` to `65` (modern) | Official question number as printed in the exam paper. |
| `subject` | String | 10 Canonical Subjects | Standardized subject name (e.g., `Network_Theory`, `Analog_Circuits`). |
| `topic` | String | Taxonomy Term | High-level topic category within the subject. |
| `subtopic` | String | Taxonomy Term | Specific granular subtopic concept. |
| `marks` | Integer | `1` or `2` | Mark value assigned to the question in the official exam. |
| `question_type` | String | `MCQ`, `NAT`, `MSQ` | Multiple Choice, Numerical Answer Type, or Multiple Select. |
| `negative_marks` | Float | `0.33`, `0.66`, or `0.0` | Negative penalty for incorrect response. |
| `difficulty` | String | `EASY`, `MEDIUM`, `HARD` | Evaluated conceptual difficulty tier. |
| `status` | String | `INDEXED_ACTIVE`, `UPSTREAM_SLICING_GAP` | Operational status of question record in the system. |
| `visual_required` | Boolean | `True` or `False` | Declares whether understanding problem requires a diagram/image. |
| `image_status` | String | `OK`, `DIAGRAM_ONLY`, `MULTIPLE_IMAGES`, `MISSING_IMAGE`, `NOT_VISUAL_QUESTION` | Forensic image mapping status. |
| `image_path` | String | Relative Path in `08_VISUAL_ASSETS/` | Path to associated primary visual asset on disk. |
| `question_text` | String | UTF-8 String | Complete question stem text. |
| `options` | JSON String | Array of `{"key": "A", "text": "..."}` | Selectable options for MCQ/MSQ questions. |
| `answer` | String | String or Float Range | Official IIT answer key or numerical acceptance range. |
| `solution` | String | Markdown String | Step-by-step analytical derivation and explanation. |
| `source_file` | String | Relative Path in `EC_SOURCE/` | Path to original authentic examination PDF. |
| `source_page` | String | Page number or Reference | Exact page or reference in source document. |
