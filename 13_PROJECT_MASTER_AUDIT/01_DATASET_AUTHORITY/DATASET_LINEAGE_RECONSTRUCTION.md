# DATASET LINEAGE & VERSION EVOLUTION RECONSTRUCTION

```mermaid
graph TD
  V1[V1 Candidate: Initial Raw Extraction - 780 Qs] --> V2[V2 Audited: Typo & Formatting Fixes - 780 Qs]
  V2 --> V3[V3 Corrected: Answer Key Reconciliation - 780 Qs]
  V3 --> V4_Cand[V4 Candidate: 780 Qs - Pre-Promotion Snapshot]
  V4_Cand --> V4_Final[V4_FINAL_AUDITED: Phase 13 Certified Single-Session Baseline - 780 Qs]
  V4_Final --> V5_Cand[V5_CANDIDATE: Phase 14-16 Multi-Session Expansion - 1,170 Qs]
  V5_Cand --> BookArch[Phase 20 Publishing Taxonomy & Book Architecture - 1,170 Tags]
```

## Detailed Lineage Milestones

- **Phase 1–8:** Initial PDF text extraction yielding 780 single-session questions (`V1`).
- **Phase 9–10:** Systematic answer verification and correction ledger creation (`V2_AUDITED`).
- **Phase 11–13:** Resolution of ambiguous numerical answers and subject-matter reclassification (`V4_FINAL_AUDITED`, SHA: `39fec122...`).
- **Phase 14–16:** Forensic recovery of multi-session papers (2015 Shifts 1–3, 2017 Sessions 1–2, 2019 validation) creating `V5_CANDIDATE` with 1,170 questions (SHA: `5509d447...`).
- **Phase 19–20:** Dataset readiness certification and publication tagging (`GA-VRB-001` through `EMT-ANT-012`).
