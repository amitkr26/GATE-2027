# Project Risk Register & Open Issues

**Current Status:** All Phase 0–20 forensic and architectural issues resolved.  

---

## 1. Categorized Risk Matrix

### [MEDIUM RISK] Diagram Asset Extraction for Technical Subject Books
* **Context:** Approximately 425 questions across core electronics subjects (Networks, Analog Circuits, Electronic Devices, Control Systems) contain circuit diagrams, Bode plots, or waveforms.
* **Mitigation:** The architecture plan (`10_PHASE20_VISUAL_QUESTION_PRODUCTION_PLAN.md`) defines a 300 DPI high-res PDF figure clipping pipeline.
* **Pilot Strategy:** General Aptitude (180 questions) has < 5% diagram dependency and avoids this bottleneck entirely for initial book validation.

### [LOW RISK] Candidate Dataset Naming Precision
* **Context:** The working dataset is physically named `MASTER_QUESTION_DATASET_V5_CANDIDATE.csv`.
* **Mitigation:** Do NOT rename or delete it. All tools and Phase 20 taxonomy mappings reference this exact filename.

### [LOW RISK] Solution Formatting Complexity
* **Context:** Detailed explanations for mathematical questions require clean LaTeX / Unicode formatting.
* **Mitigation:** Standard styling tokens and callout badges are specified in `08_PHASE20_QUESTION_DISPLAY_STANDARD.md`.
