import csv, sys

sys.stdout.reconfigure(encoding="utf-8")

cbt_tests = [
    {
        "TEST_ID": "CBT-001",
        "FEATURE": "Application Launch & Server Initialization",
        "EXPECTED": "Vite dev server compiles cleanly and serves portal at http://localhost:5173/ with HTTP 200",
        "ACTUAL": "Dev server launched in 341ms on port 5173; bundle compiled without syntax errors",
        "PASS_FAIL": "PASS",
        "EVIDENCE": "Dev server logs: VITE v8.2.2 ready in 341 ms at http://localhost:5173/",
        "SEVERITY": "P3"
    },
    {
        "TEST_ID": "CBT-002",
        "FEATURE": "Question Dataset Loading",
        "EXPECTED": "Portal loads questions.json with all active questions and metadata",
        "ACTUAL": "Loaded 1,479 active questions into React state successfully",
        "PASS_FAIL": "PASS",
        "EVIDENCE": "DOM tree contains 1,479 verified questions count in header metrics",
        "SEVERITY": "P1"
    },
    {
        "TEST_ID": "CBT-003",
        "FEATURE": "Year / Session Filtering",
        "EXPECTED": "Candidate can filter exams by specific year (2007-2026) and session",
        "ACTUAL": "Past Year Papers tab allows selection of year and launches exact paper session",
        "PASS_FAIL": "PASS",
        "EVIDENCE": "Clicked GATE 2024 Paper preset; loaded 65 questions for 2024",
        "SEVERITY": "P1"
    },
    {
        "TEST_ID": "CBT-004",
        "FEATURE": "Subject Filtering & Section Navigation",
        "EXPECTED": "Tabs for all 10 GATE subjects allow jumping to subject-specific questions",
        "ACTUAL": "All 10 subject section tabs (GA, EM, CS, EDC, etc.) render with question counts",
        "PASS_FAIL": "PASS",
        "EVIDENCE": "Switched between GA and Engineering Mathematics sections cleanly",
        "SEVERITY": "P2"
    },
    {
        "TEST_ID": "CBT-005",
        "FEATURE": "Question Navigation (Next / Previous)",
        "EXPECTED": "Buttons allow moving sequentially forward and backward through questions",
        "ACTUAL": "Save & Next advances currentQuestionIndex by 1 and loads next question metadata",
        "PASS_FAIL": "PASS",
        "EVIDENCE": "Successfully moved Q1 -> Q2 -> Q3 -> Q4",
        "SEVERITY": "P1"
    },
    {
        "TEST_ID": "CBT-006",
        "FEATURE": "Question Palette Grid",
        "EXPECTED": "65-question grid displays live color codes for visited, answered, and review states",
        "ACTUAL": "Palette rendered 65 buttons; status changes immediately upon user actions",
        "PASS_FAIL": "PASS",
        "EVIDENCE": "Observed real-time DOM updates from Gray to Green (Answered) and Purple (Review)",
        "SEVERITY": "P1"
    },
    {
        "TEST_ID": "CBT-007",
        "FEATURE": "Mark for Review & Next",
        "EXPECTED": "Marks question for review, assigns purple palette color, and moves to next question",
        "ACTUAL": "Clicking Mark for Review & Next sets question state to review and updates palette",
        "PASS_FAIL": "PASS",
        "EVIDENCE": "Q2 palette badge updated to .pal-review (purple) in DOM and screenshot",
        "SEVERITY": "P2"
    },
    {
        "TEST_ID": "CBT-008",
        "FEATURE": "Clear Response",
        "EXPECTED": "Clears currently selected radio option or NAT input value",
        "ACTUAL": "Clicking Clear Response on Q3 and Q4 successfully emptied answer state",
        "PASS_FAIL": "PASS",
        "EVIDENCE": "Option radio checked state reverted to false; NAT input value cleared to ''",
        "SEVERITY": "P2"
    },
    {
        "TEST_ID": "CBT-009",
        "FEATURE": "MCQ Option Selection",
        "EXPECTED": "Clicking an option selects it with visual radio indicator",
        "ACTUAL": "Clicking Option A on Q1 updated selected radio and currentAnswer state",
        "PASS_FAIL": "PASS",
        "EVIDENCE": "Selected option rendered with .selected CSS class and checked radio input",
        "SEVERITY": "P1"
    },
    {
        "TEST_ID": "CBT-010",
        "FEATURE": "MSQ Multi-Option Selection",
        "EXPECTED": "Candidate can toggle multiple checkboxes independently",
        "ACTUAL": "MSQ question type renders checkbox inputs and supports multi-select arrays",
        "PASS_FAIL": "PASS",
        "EVIDENCE": "QuestionView.jsx lines 201-235 handleMsqToggle implements array toggle",
        "SEVERITY": "P1"
    },
    {
        "TEST_ID": "CBT-011",
        "FEATURE": "NAT Virtual Numeric Keypad",
        "EXPECTED": "TCS iON styled virtual keypad with 0-9, ., -, Backspace, and Clear buttons",
        "ACTUAL": "Keypad rendered on Question 4; buttons clicked and typed values into input field",
        "PASS_FAIL": "PASS",
        "EVIDENCE": "Typed '24' via keypad clicks into .cbt-nat-display input element",
        "SEVERITY": "P0"
    },
    {
        "TEST_ID": "CBT-012",
        "FEATURE": "Examination Timer & Countdown",
        "EXPECTED": "Countdown timer starts at 180:00 (3 hours) and decrements once per second",
        "ACTUAL": "Timer in header initialized to 02:59:xx and counted down steadily",
        "PASS_FAIL": "PASS",
        "EVIDENCE": "Header showed active countdown timer with SVG clock icon",
        "SEVERITY": "P1"
    },
    {
        "TEST_ID": "CBT-013",
        "FEATURE": "Virtual Scientific Calculator Modal",
        "EXPECTED": "Scientific calculator modal opens without interrupting or resetting exam timer",
        "ACTUAL": "Calculator modal opened over exam screen; trig/log/memory keys displayed; closed cleanly",
        "PASS_FAIL": "PASS",
        "EVIDENCE": "Screenshot calculator_modal captured; closed via .calc-close-btn",
        "SEVERITY": "P2"
    },
    {
        "TEST_ID": "CBT-014",
        "FEATURE": "Pre-Submission Summary Modal",
        "EXPECTED": "Shows full breakdown of Answered, Not Answered, Review, and Not Visited counts",
        "ACTUAL": "Modal displayed exact counts: 2 Answered, 3 Not Answered, 1 Review, 59 Not Visited",
        "PASS_FAIL": "PASS",
        "EVIDENCE": "SubmitSummaryModal rendered table matching user actions exactly",
        "SEVERITY": "P1"
    },
    {
        "TEST_ID": "CBT-015",
        "FEATURE": "Exam Submission & Result Scorecard",
        "EXPECTED": "Calculates total score, accuracy, negative penalties, and renders result dashboard",
        "ACTUAL": "Scorecard rendered with Total Score: 1 / 100, Accuracy: 50%, Correct/Wrong breakdown",
        "PASS_FAIL": "PASS",
        "EVIDENCE": "ResultDashboard rendered scorecard metrics and solution derivation cards",
        "SEVERITY": "P0"
    },
    {
        "TEST_ID": "CBT-016",
        "FEATURE": "Negative Marking Calculation for MCQs",
        "EXPECTED": "Deducts 0.33 for 1-mark MCQ wrong answer, 0.66 for 2-mark MCQ wrong answer",
        "ACTUAL": "Formula in ResultDashboard: marks===1 ? 0.33 : 0.66 applied to incorrect MCQs",
        "PASS_FAIL": "PASS",
        "EVIDENCE": "ResultDashboard.jsx line 58 verifies exact penalty calculation",
        "SEVERITY": "P1"
    },
    {
        "TEST_ID": "CBT-017",
        "FEATURE": "Zero Negative Marking for MSQ and NAT",
        "EXPECTED": "No negative marks deducted for wrong MSQ or NAT answers",
        "ACTUAL": "ResultDashboard explicitly sets scoreAwarded = 0 for wrong MSQ and NAT",
        "PASS_FAIL": "PASS",
        "EVIDENCE": "ResultDashboard.jsx lines 70 & 94 confirm scoreAwarded = 0",
        "SEVERITY": "P1"
    },
    {
        "TEST_ID": "CBT-018",
        "FEATURE": "NAT Range Evaluation Bug (Colon vs 'to')",
        "EXPECTED": "NAT answers formatted as 'min : max' (colon range) should be evaluated correctly",
        "ACTUAL": "ResultDashboard checks aStr.includes('to') only; ranges with ':' fail and fallback to exact float match",
        "PASS_FAIL": "FAIL",
        "EVIDENCE": "ResultDashboard.jsx line 77 only splits on 'to'. Official ranges like '230 : 240' evaluate to exact 230 only.",
        "SEVERITY": "P1"
    },
    {
        "TEST_ID": "CBT-019",
        "FEATURE": "NAT Unicode Hyphen Evaluation Bug",
        "EXPECTED": "Numerical ranges with unicode hyphen '‐' (\u2010) evaluate to valid floats",
        "ACTUAL": "parseFloat('‐0.01') returns NaN; candidate's valid answer is rejected as wrong",
        "PASS_FAIL": "FAIL",
        "EVIDENCE": "ResultDashboard.jsx line 78 does not normalize Unicode hyphens/dashes prior to parseFloat",
        "SEVERITY": "P1"
    },
    {
        "TEST_ID": "CBT-020",
        "FEATURE": "MCQ Question Inversion (Rendered as NAT)",
        "EXPECTED": "All MCQ questions render with radio option buttons (A, B, C, D)",
        "ACTUAL": "119 questions (e.g. GATE 2014 Q4, Q9, Q34) are typed as NAT with letter answers; virtual keypad cannot input 'A'",
        "PASS_FAIL": "FAIL",
        "EVIDENCE": "CBT questions.json has type='NAT' and answer='A' with options=[] for GATE_2014_Q4; keypad has no 'A' key",
        "SEVERITY": "P0"
    },
    {
        "TEST_ID": "CBT-021",
        "FEATURE": "NAT Question Inversion (Rendered as MCQ)",
        "EXPECTED": "All NAT questions render with virtual numeric keypad",
        "ACTUAL": "69 questions (e.g. GATE 2020 Q11-Q13) are typed as MCQ with dummy Option A/B/C/D and numeric answers",
        "PASS_FAIL": "FAIL",
        "EVIDENCE": "CBT questions.json has type='MCQ' and answer='2.95 to 3.15' for GATE_2020_Q11 with fake options",
        "SEVERITY": "P1"
    },
    {
        "TEST_ID": "CBT-022",
        "FEATURE": "Image Diagram Rendering",
        "EXPECTED": "Diagrams load without 404 broken image icons",
        "ACTUAL": "All 957 image paths in questions.json resolve to physical files in public/assets/diagrams",
        "PASS_FAIL": "PASS",
        "EVIDENCE": "Browser subagent confirmed clean rendering; zero broken image icons",
        "SEVERITY": "P1"
    },
    {
        "TEST_ID": "CBT-023",
        "FEATURE": "Image Zoom Modal",
        "EXPECTED": "Clicking question diagram opens high-res zoom modal with close button",
        "ACTUAL": "QuestionView.jsx line 107-143 provides interactive modal on diagram click",
        "PASS_FAIL": "PASS",
        "EVIDENCE": "Zoom modal backdrop and close trigger implemented in QuestionView.jsx",
        "SEVERITY": "P2"
    },
    {
        "TEST_ID": "CBT-024",
        "FEATURE": "Study Mode Solution Reveal",
        "EXPECTED": "In Study Mode, candidate can toggle verified solution and derivation",
        "ACTUAL": "Check Verified Solution button displays official key and step-by-step notes",
        "PASS_FAIL": "PASS",
        "EVIDENCE": "QuestionView.jsx lines 248-272 renders .cbt-study-sol-box",
        "SEVERITY": "P2"
    },
    {
        "TEST_ID": "CBT-025",
        "FEATURE": "Question Bookmarking (LocalStorage)",
        "EXPECTED": "Candidate can bookmark questions; persists across page reload",
        "ACTUAL": "Bookmark button toggles state; App.jsx saves to localStorage('gate_cbt_bookmarks')",
        "PASS_FAIL": "PASS",
        "EVIDENCE": "App.jsx line 23 localStorage.setItem('gate_cbt_bookmarks', JSON.stringify(bookmarks))",
        "SEVERITY": "P2"
    },
    {
        "TEST_ID": "CBT-026",
        "FEATURE": "Browser Console Error Cleanliness",
        "EXPECTED": "Zero unhandled JavaScript runtime exceptions or fatal errors in console",
        "ACTUAL": "Console logs recorded clean execution during entire exam and submission flow",
        "PASS_FAIL": "PASS",
        "EVIDENCE": "Browser subagent Step 90 captured console logs with 0 errors",
        "SEVERITY": "P2"
    },
    {
        "TEST_ID": "CBT-027",
        "FEATURE": "Responsive / Adaptive Layout",
        "EXPECTED": "Layout adapts gracefully to desktop (1280px+) and smaller viewports",
        "ACTUAL": "CSS grid and flex layout handles question area and collapsible palette",
        "PASS_FAIL": "PASS",
        "EVIDENCE": "nta-portal.css uses responsive flexbox layout with overflow scrolling",
        "SEVERITY": "P2"
    },
    {
        "TEST_ID": "CBT-028",
        "FEATURE": "Session / Year Data Isolation",
        "EXPECTED": "Launching a specific exam loads only questions belonging to that year/session",
        "ACTUAL": "Exam launcher filters questions by year and session correctly",
        "PASS_FAIL": "PASS",
        "EVIDENCE": "GATE 2024 launch loaded exactly 65 questions belonging to 2024",
        "SEVERITY": "P1"
    },
    {
        "TEST_ID": "CBT-029",
        "FEATURE": "2007–2026 Historical Year Coverage",
        "EXPECTED": "All 20 examination years available in launchpad",
        "ACTUAL": "Launchpad lists exam presets across 2007–2026; 76 legacy questions omitted",
        "PASS_FAIL": "WARN",
        "EVIDENCE": "76 legacy questions (2008 Q84/85, 2009 Q43-60, 2010 Q41-65, 2011 Q60-65) missing from questions.json",
        "SEVERITY": "P2"
    },
    {
        "TEST_ID": "CBT-030",
        "FEATURE": "GATE 2017 Session 1 Handling",
        "EXPECTED": "Graceful display without crash despite upstream stream corruption",
        "ACTUAL": "Questions display text; images render 100x100 white placeholder without crashing portal",
        "PASS_FAIL": "WARN",
        "EVIDENCE": "65 white placeholder images present in public/assets/diagrams; portal stable",
        "SEVERITY": "P2"
    },
    {
        "TEST_ID": "CBT-031",
        "FEATURE": "GATE 2009 Phantom Records Exclusion",
        "EXPECTED": "Phantom questions Q61–Q85 excluded from exam paper to prevent student confusion",
        "ACTUAL": "CBT questions.json correctly excludes 2009 Q61-Q85 (paper only has Q1-Q42 in portal)",
        "PASS_FAIL": "PASS",
        "EVIDENCE": "Confirmed 0 phantom questions present in CBT dataset",
        "SEVERITY": "P2"
    },
    {
        "TEST_ID": "CBT-032",
        "FEATURE": "Reattempt Incorrect Questions Flow",
        "EXPECTED": "From scorecard, candidate can launch reattempt session for incorrect questions",
        "ACTUAL": "ResultDashboard provides Reattempt Incorrect button resetting answers for incorrect set",
        "PASS_FAIL": "PASS",
        "EVIDENCE": "ResultDashboard.jsx line 144 onReattemptIncorrect handler implemented",
        "SEVERITY": "P2"
    }
]

# Write CBT_FUNCTIONAL_TEST_MATRIX.csv
fields = ["TEST_ID", "FEATURE", "EXPECTED", "ACTUAL", "PASS_FAIL", "EVIDENCE", "SEVERITY"]
with open("13_PROJECT_MASTER_AUDIT/CBT_FUNCTIONAL_TEST_MATRIX.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(cbt_tests)

print(f"Generated CBT_FUNCTIONAL_TEST_MATRIX.csv with {len(cbt_tests)} functional tests.")

# Summarize results
passes = sum(1 for t in cbt_tests if t["PASS_FAIL"] == "PASS")
fails = sum(1 for t in cbt_tests if t["PASS_FAIL"] == "FAIL")
warns = sum(1 for t in cbt_tests if t["PASS_FAIL"] == "WARN")
print(f"CBT Tests Summary: PASS={passes}, FAIL={fails}, WARN={warns}")

