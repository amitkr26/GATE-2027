# MASTER REMEDIATION & EXECUTION PLAN

## 1. Remediation Priorities

1. **Stage 1 (Immediate - P1): Fix Blogger Theme `gate.xml` Syntax:**
   - Correct XML entities and wrap scripts in CDATA.
   - Test clean XML validation.

2. **Stage 2 (High - P1): Produce General Aptitude Pilot DOCX Book:**
   - Execute python-docx generation script for Subject 01 (`GA-VRB-001` through `GA-SPA-015`).
   - Validate pagination, typography, table layouts, and answer key formatting.

3. **Stage 3 (High - P2): Deploy Visual Extraction Pipeline:**
   - Extract circuit/waveform images for the 425 visual questions.

4. **Stage 4 (Medium - P2): Regenerate Markdown Question Banks:**
   - Rebuild `04_QUESTION_BANK/` to reflect all 1,170 questions across 18 examination papers.

5. **Stage 5 (High - P2): Produce Remaining Subject Books & Master Guide:**
   - Generate Subjects 02 through 10 and the Master Preparation Guide.
