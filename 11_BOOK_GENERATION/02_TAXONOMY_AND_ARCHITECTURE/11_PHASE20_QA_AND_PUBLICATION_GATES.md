# Phase 20: Quality Control Architecture & Publication Gates

Every generated subject book must pass 8 mandatory QA validation gates before publication.

---

## 1. Mandatory Pre-Publication Validation Gates

```text
GATE 1: RECONCILIATION INTEGRITY
└── Question count in book matches exactly with master dataset subject total.

GATE 2: NUMBERING & TAG STABILITY
└── Zero duplicate book tags (e.g. NET-CIR-001 appears exactly once).

GATE 3: SOURCE PDF TRACEABILITY
└── Every question preserves exact original year, session, and question number.

GATE 4: ANSWER KEY CONCORDANCE
└── 100% concordance between book answer keys and master candidate dataset.

GATE 5: VISUAL ASSET EMBEDDING
└── All Class V4/V5 questions have embedded, crisp, non-distorted diagrams.

GATE 6: MATHEMATICAL TYPOGRAPHY
└── Subscripts, superscripts, Greek symbols, and integrals render cleanly.

GATE 7: FRONT MATTER COMPLETENESS
└── Weightage charts, priority matrices, and syllabi are fully populated.

GATE 8: FILE FORMAT COMPLIANCE
└── Clean DOCX generation without corrupted XML, open tags, or layout overlaps.
```
