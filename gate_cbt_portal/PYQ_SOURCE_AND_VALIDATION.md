# PYQ portal coverage and authenticity policy (20 December 2026)

## What the website provides
The Vite React CBT app lives in `gate_cbt_portal/`. It now includes:
- a year-wise, session-aware paper selector (2007–2026);
- a filterable year/subject/topic/concept dashboard calculated from playable records;
- topic-practice launches into the existing CBT runner;
- links to repository source PDFs and a per-session completeness audit;
- a visible distinction between indexed records, machine-playable records, and quarantined records.

## Data provenance: important limitations
The browser question bank (`gate_cbt_portal/src/data/questions.json`) currently contains **1,555 indexed records**. This is not an authoritative count of every question administered across all GATE EC sessions. Some of the pre-2012 material is represented only by placeholder options or generic question text, and some later papers retain incomplete mathematical transcription. The app's `partitionQuestions` routine *automatically excludes* inconsistent records, but passing that check does **not** independently prove a question, answer, topic label, or diagram is authentic.

The repo includes original-source PDFs for many years and some coaching solution PDFs. Compilation options can differ from those of the original exam. Never merge an option-letter answer from a coaching booklet onto a differently ordered original question without manually aligning all four options.

The 2017 S1 material is present in the repository's `EC_SOURCE/EC1-2017.pdf`, but the existing CBT dataset flags that session for verification. That remains intentionally quarantined pending a question-by-question source review.

## What a complete paper means
A session is eligible to be described as a complete historical paper only when **65 distinct, playable questions** worth **100 marks** are available *for that same session*. Otherwise the button explicitly launches a **partial PYQ drill** (not a historical full-paper simulation). The generated 65-question mock is a *practice mock*, not an original past-year paper.

## What must be verified before claiming 100% authenticity
1. Reconcile every official year/session with an official paper inventory; include missing sessions or mark gaps explicitly.
2. Compare source PDF question statement, all options, circuit/graph/image, question type, marks and answer key at the question level.
3. Normalize the year/session/question identifier independently from coaching compilation numbering.
4. Identify duplicate/reordered booklets, special accepted responses and marks-to-all cases.
5. Attach a source PDF/page and answer-key document to each canonical question.
6. Mark each question `verified` only after this cross-check, with an auditable reviewer/date.
7. Recompute subject/chapter/topic weightage only from the chosen, nonduplicated session inventory. Track missing coverage as a denominator so gaps cannot masquerade as trends.
8. Validate accessibility, mobile usability, timer and test scoring; run `npm test` and `npm run build` in `gate_cbt_portal`.

## Operational notes
The "Year-wise & Topic Analysis" dashboard intentionally calculates distribution from the *playable subset*. It is useful for exploring current data, **not** for claiming the official historical syllabus distribution until source reconciliation is complete. The old `/analytics.html` view is labeled legacy/provisional.

Keep the primary `master` branch and production Vercel deployment unchanged until CI and review pass. The implementation is staged as a pull request.
