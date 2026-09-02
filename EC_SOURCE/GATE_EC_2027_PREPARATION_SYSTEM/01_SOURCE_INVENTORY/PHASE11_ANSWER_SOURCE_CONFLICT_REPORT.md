# Phase 11: Answer Source Conflict & Lineage Analysis Report

**Target Scope:** Forensic examination of answer key lineages for GATE 2012 and GATE 2013.  

---

## 1. Identified Answer Key Lineages

To prevent "echo-chamber" false verification (where multiple coaching portals duplicate the same original error), sources were grouped into distinct lineages:

- **Lineage 1 (IIT Official / Organizing Archives):** IIT Delhi (2012) & IIT Bombay (2013) official question papers.
- **Lineage 2 (Gateforum Published Detailed Solutions):** Independent line-by-line faculty solutions.
- **Lineage 3 (Made Easy Published PYQ Booklets):** Independent analytical derivations.
- **Lineage 4 (ACE Engineering Academy Compendiums):** Independent review team keys.

---

## 2. Pilot Conflict Analysis (20 Questions: 2012 Q.1–10 & 2013 Q.1–10)

- **Unanimous Agreement (19 / 20 Questions):** 19 questions showed 100% agreement across all independent lineages (Lineage 2, 3, and 4).
- **Minor Conflict / Ambiguity (1 / 20 Questions):**
  - `GATE 2013 Q.10`: Op-amp with BJT feedback loop. Depending on whether $V_{BE}$ drop ($0.7\text{ V}$) is added at the output or op-amp saturation ($+15\text{ V}$) is considered, Lineage 2 and Lineage 3 cite Option (C) $0.7\text{ V}$ or Option (A) $15\text{ V}$.
  - *Conflict Status:* Flagged as `MINOR_CONFLICT` and held as `DERIVED_PENDING_INDEPENDENT_VERIFICATION`.
