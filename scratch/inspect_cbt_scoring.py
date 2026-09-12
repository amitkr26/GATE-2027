import os

files = [
    "gate_cbt_portal/src/components/Exam/CbtExamScreen.jsx",
    "gate_cbt_portal/src/components/Results/ResultDashboard.jsx",
    "gate_cbt_portal/src/App.jsx"
]

for fp in files:
    if os.path.exists(fp):
        with open(fp, "r", encoding="utf-8") as f:
            content = f.read()
        print(f"File: {fp} ({len(content)} bytes)")
        # check for score calculation
        for line in content.split("\n"):
            if "score" in line.lower() or "negative" in line.lower() or "marks" in line.lower():
                if any(kw in line for kw in ["+", "-", "*", "/", "calc", "result", "total"]):
                    print("  ", line.strip()[:100])
