# Berojgar Academy — GATE EC CBT & PYQ Portal

A React + Vite GATE Electronics & Communication (EC) practice portal.

The portal indexes historical GATE EC material from **2007–2026**. It offers a searchable question library, CBT-style timed practice, topic drills, analytics, an adjustable 30–120-day study planner, local bookmarks, an exam timer and subject-wise result review.

> **Accuracy notice:** The question bank is **not yet a fully independently verified record of every official session**. Some old records contain placeholder text/options, OCR issues, or missing/uncertain keys. The portal does not claim that passing its structural integrity check proves official authenticity.

## Quick start

```bash
cd gate_cbt_portal
npm ci
npm run dev
```

Visit the local Vite URL printed by npm.

## Build, test & quality audit

```bash
npm test
npm run audit
npm run build
```

- `npm test`: Node test runner; validates MCQ/NAT/MSQ/MTA marking and source-quality policy.
- `npm run audit`: year/session counts, playable marks, quarantined counts and reasons.
- `npm run build`: Vite production bundle.
- The `.github/workflows/integrity.yml` job runs these commands on pull requests and pushes to `master`.

## Main features

| Screen | Purpose |
|---|---|
| Year-wise & Topic Analysis | Filter playable subset by year/subject/keyword; see counts and coverage audit |
| Question Library | Browse indexed questions including read-only historical source-image cards; search, filter, bookmark and launch playable individual questions |
| Study Planner | Foundation-first 30/60/90/120-day preparation outline, local topic checklist and quick chapter drills |
| Topic & Subject Practice | Choose subject, chapter/topic, marks and question type |
| Full CBT Practice Mock | Generate 65 questions / 100 marks from playable records, not an original historical paper |
| Past Year Papers | Session-aware selection. 65 playable questions / 100 marks required for full paper; otherwise marked partial |
| Test Results | MCQ negative penalty, no negative for MSQ/NAT, MTA recognition, subject-level revision breakdown |
| Bookmarks & History | Stored locally in the browser; score and accuracy are saved for recent attempts |

## Project code map

- `src/data/questions.json` — current indexed data export.
- `src/examIntegrity.js` — structural validation, quarantine and mock sampling.
- `src/scoring.js` — shared, tested GATE mark-calculation rules.
- `src/contentQuality.js` — detect generic question/solution templates.
- `src/components/Library/QuestionLibrary.jsx` — searchable reading library.
- `src/components/Study/StudyPlanner.jsx` — adjustable foundation-first study and revision checklist.
- `src/components/Insights/CoverageAnalytics.jsx` — audit and year/topic analysis.
- `src/components/Exam/` — timed CBT-like interface and answer tracking.
- `src/components/Results/` — score and revision breakdown.
- `scripts/audit_question_bank.mjs` — reproducible data-readiness report.
- `scripts/export_cbt_dataset.py` — master CSV → JSON and source image export. Requires Python packages `pymupdf` and `Pillow` and the sibling repository source folders. Regeneration no longer fabricates generic derivations.
- `PYQ_SOURCE_AND_VALIDATION.md` — verification standards.

## Scoring rules used in practice

- **MCQ:** positive marks on a correct answer; one-third of question marks deducted for a wrong answer.
- **MSQ:** only an exact accepted option set scores; no partial/negative marking.
- **NAT:** an exact number or inclusive accepted range scores; no negative marking.
- **MTA:** full allocated marks to all, separate from attempted accuracy.
- All scores are **raw practice marks**, not GATE normalized scores, ranks or admissions predictions.

## Truthfulness / publishing gates

A test can be described as a full past-year paper only when 65 questions from the **same year and session** pass integrity checks and total 100 marks. Generated full mocks combine questions and must never be labeled as the original examination paper.

Some displayed key values, topics and available explanations are from compilations and remain **provisional** until independently checked against source papers and official answer keys. Do not publish claims such as “100% authentic solutions” based on these automated checks. See `PYQ_SOURCE_AND_VALIDATION.md`.

## Deployment

The GitHub repository contains `vercel.json` for building `gate_cbt_portal` on Vercel. Deployment through GitHub Actions requires valid GitHub Actions secrets `VERCEL_TOKEN`, `VERCEL_ORG_ID` and `VERCEL_PROJECT_ID`. Do not commit secrets or tokens.

If a production deployment fails at `vercel pull`, check [deployment issue #4](https://github.com/amitkr26/GATE-2027/issues/4). A passing CI build does not by itself mean the production website was deployed.

## Accessibility and privacy

Local practice history and bookmarks use browser localStorage; there is no account sync or cloud backup. Avoid deleting browser site data if you need to retain local progress. Source images are shown where available and can be inspected through their originating PDFs.
