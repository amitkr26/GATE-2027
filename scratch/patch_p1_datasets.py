import os
import csv
import json
import re

print("=== Patching P1 Defects in Master Datasets, CBT Portal, Solutions & Question Bank ===")

# 1. Patch MASTER_QUESTION_DATASET.csv
csv_path = "02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv"
with open(csv_path, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    fieldnames = reader.fieldnames
    rows = list(reader)

for r in rows:
    if r["question_id"] == "GATE_2014_Q11":
        r["question_text"] = "For matrices of same dimension M, N and scalar c, which one of these properties DOES NOT ALWAYS hold?\n(A) (M^T)^T = M\n(B) (cM)^T = c(M)^T\n(C) (M + N)^T = M^T + N^T\n(D) MN = NM"
        r["options"] = json.dumps([
            {"key": "A", "text": "(M^T)^T = M"},
            {"key": "B", "text": "(cM)^T = c(M)^T"},
            {"key": "C", "text": "(M + N)^T = M^T + N^T"},
            {"key": "D", "text": "MN = NM"}
        ])
        r["answer"] = "D"
        r["solution"] = "1. **Core Concept Identified:** Matrix properties under linear algebraic and network analysis operations.\n2. **Governing Law / Formulation:** Matrix transposition and algebra rules: $(M^T)^T = M$, $(cM)^T = c M^T$, and $(M+N)^T = M^T + N^T$ hold universally. Matrix multiplication is generally non-commutative ($MN \\neq NM$).\n3. **Analytical Evaluation:** Property (D) $MN = NM$ does not always hold unless $M$ and $N$ commute.\n4. **Exact Result:** Evaluation yields official IIT answer key `D`.\n5. **Key Takeaway:** For MCQ (1 Mark), matrix multiplication is order-dependent ($MN \\neq NM$ in general)."
        print("  Patched GATE_2014_Q11 in MASTER_QUESTION_DATASET.csv")

    elif r["question_id"] == "GATE_2020_Q27":
        r["answer"] = "6 to 6"
        r["solution"] = "1. **Core Concept Identified:** Output variance of a linear time-invariant filter / integrator excited by White Gaussian Noise (WGN).\n2. **Governing Law / Formulation:** $\\text{Var}(Y) = \\frac{N_0}{2} \\int_{-\\infty}^{\\infty} |\\phi(t)|^2 dt = S_W(f) \\int_5^7 (1)^2 dt$.\n3. **Analytical Simplification:** Given $S_W(f) = 3\\text{ W/Hz}$ and $\\phi(t) = 1$ for $5 \\le t \\le 7$: $\\text{Var}(Y) = 3 \\times (7 - 5) = 3 \\times 2 = 6$.\n4. **Exact Result:** Official IIT Delhi Answer Key range is `6 to 6`.\n5. **Key Takeaway:** For NAT (1 Mark), the variance is exactly 6."
        print("  Patched GATE_2020_Q27 in MASTER_QUESTION_DATASET.csv")

with open(csv_path, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

# 2. Patch MASTER_QUESTION_DATASET.json
json_path = "02_MASTER_DATASET/MASTER_QUESTION_DATASET.json"
with open(json_path, "r", encoding="utf-8") as f:
    json_rows = json.load(f)

for r in json_rows:
    if r["question_id"] == "GATE_2014_Q11":
        r["question_text"] = "For matrices of same dimension M, N and scalar c, which one of these properties DOES NOT ALWAYS hold?\n(A) (M^T)^T = M\n(B) (cM)^T = c(M)^T\n(C) (M + N)^T = M^T + N^T\n(D) MN = NM"
        r["options"] = json.dumps([
            {"key": "A", "text": "(M^T)^T = M"},
            {"key": "B", "text": "(cM)^T = c(M)^T"},
            {"key": "C", "text": "(M + N)^T = M^T + N^T"},
            {"key": "D", "text": "MN = NM"}
        ])
        r["answer"] = "D"
        r["solution"] = "1. **Core Concept Identified:** Matrix properties under linear algebraic and network analysis operations.\n2. **Governing Law / Formulation:** Matrix transposition and algebra rules: $(M^T)^T = M$, $(cM)^T = c M^T$, and $(M+N)^T = M^T + N^T$ hold universally. Matrix multiplication is generally non-commutative ($MN \\neq NM$).\n3. **Analytical Evaluation:** Property (D) $MN = NM$ does not always hold unless $M$ and $N$ commute.\n4. **Exact Result:** Evaluation yields official IIT answer key `D`.\n5. **Key Takeaway:** For MCQ (1 Mark), matrix multiplication is order-dependent ($MN \\neq NM$ in general)."
        print("  Patched GATE_2014_Q11 in MASTER_QUESTION_DATASET.json")

    elif r["question_id"] == "GATE_2020_Q27":
        r["answer"] = "6 to 6"
        r["solution"] = "1. **Core Concept Identified:** Output variance of a linear time-invariant filter / integrator excited by White Gaussian Noise (WGN).\n2. **Governing Law / Formulation:** $\\text{Var}(Y) = \\frac{N_0}{2} \\int_{-\\infty}^{\\infty} |\\phi(t)|^2 dt = S_W(f) \\int_5^7 (1)^2 dt$.\n3. **Analytical Simplification:** Given $S_W(f) = 3\\text{ W/Hz}$ and $\\phi(t) = 1$ for $5 \\le t \\le 7$: $\\text{Var}(Y) = 3 \\times (7 - 5) = 3 \\times 2 = 6$.\n4. **Exact Result:** Official IIT Delhi Answer Key range is `6 to 6`.\n5. **Key Takeaway:** For NAT (1 Mark), the variance is exactly 6."
        print("  Patched GATE_2020_Q27 in MASTER_QUESTION_DATASET.json")

with open(json_path, "w", encoding="utf-8") as f:
    json.dump(json_rows, f, indent=2, ensure_ascii=False)

# 3. Patch gate_cbt_portal/src/data/questions.json
cbt_path = "gate_cbt_portal/src/data/questions.json"
with open(cbt_path, "r", encoding="utf-8") as f:
    cbt_data = json.load(f)

for q in cbt_data:
    if q["id"] == "GATE_2014_Q11":
        q["text"] = "For matrices of same dimension M, N and scalar c, which one of these properties DOES NOT ALWAYS hold?\n(A) (M^T)^T = M\n(B) (cM)^T = c(M)^T\n(C) (M + N)^T = M^T + N^T\n(D) MN = NM"
        q["options"] = [
            {"key": "A", "text": "(M^T)^T = M"},
            {"key": "B", "text": "(cM)^T = c(M)^T"},
            {"key": "C", "text": "(M + N)^T = M^T + N^T"},
            {"key": "D", "text": "MN = NM"}
        ]
        q["answer"] = "D"
        print("  Patched GATE_2014_Q11 in gate_cbt_portal/src/data/questions.json")

    elif q["id"] == "GATE_2020_Q27":
        q["answer"] = "6 to 6"
        print("  Patched GATE_2020_Q27 in gate_cbt_portal/src/data/questions.json")

with open(cbt_path, "w", encoding="utf-8") as f:
    json.dump(cbt_data, f, indent=2, ensure_ascii=False)

# 4. Patch 05_SOLUTIONS/SUBJECTWISE_SOLUTIONS/02_ENGINEERING_MATHEMATICS_SOLUTIONS.md
sol_math_path = "05_SOLUTIONS/SUBJECTWISE_SOLUTIONS/02_ENGINEERING_MATHEMATICS_SOLUTIONS.md"
with open(sol_math_path, "r", encoding="utf-8") as f:
    sol_math_content = f.read()

sol_math_content = sol_math_content.replace(
    "**Verified Answer:** **`b`**",
    "**Verified Answer:** **`6 to 6`**"
)
sol_math_content = sol_math_content.replace(
    "Key matches canonical evaluation token `b`.",
    "Key matches canonical evaluation token `6 to 6`."
)
with open(sol_math_path, "w", encoding="utf-8") as f:
    f.write(sol_math_content)
print("  Patched 02_ENGINEERING_MATHEMATICS_SOLUTIONS.md")

# 5. Patch 04_QUESTION_BANK/SUBJECTWISE/03_NETWORKS.md
net_sb_path = "04_QUESTION_BANK/SUBJECTWISE/03_NETWORKS.md"
with open(net_sb_path, "r", encoding="utf-8") as f:
    net_sb_content = f.read()

old_net_q11 = """> Choose the most appropriate phrase from the options given below to complete the following sentence. The aircraft take off as soon as its flight plan was filed. (A) is allowed to (B) will be allowed to (C) was allowed to (D) has been allowed to"""
new_net_q11 = """> For matrices of same dimension M, N and scalar c, which one of these properties DOES NOT ALWAYS hold?
> (A) (M^T)^T = M
> (B) (cM)^T = c(M)^T
> (C) (M + N)^T = M^T + N^T
> (D) MN = NM"""

if old_net_q11 in net_sb_content:
    net_sb_content = net_sb_content.replace(old_net_q11, new_net_q11)
    with open(net_sb_path, "w", encoding="utf-8") as f:
        f.write(net_sb_content)
    print("  Patched 03_NETWORKS.md")
else:
    print("  WARN: old_net_q11 not found in 03_NETWORKS.md")

# 6. Patch 04_QUESTION_BANK/TOPICWISE/Basic_Circuit_Analysis_AND_Laws.md
net_tp_path = "04_QUESTION_BANK/TOPICWISE/Basic_Circuit_Analysis_AND_Laws.md"
with open(net_tp_path, "r", encoding="utf-8") as f:
    net_tp_content = f.read()

if old_net_q11 in net_tp_content:
    net_tp_content = net_tp_content.replace(old_net_q11, new_net_q11)
    with open(net_tp_path, "w", encoding="utf-8") as f:
        f.write(net_tp_content)
    print("  Patched Basic_Circuit_Analysis_AND_Laws.md")
else:
    print("  WARN: old_net_q11 not found in Basic_Circuit_Analysis_AND_Laws.md")

# 7. Patch 04_QUESTION_BANK/SUBJECTWISE/02_ENGINEERING_MATHEMATICS.md
math_sb_path = "04_QUESTION_BANK/SUBJECTWISE/02_ENGINEERING_MATHEMATICS.md"
with open(math_sb_path, "r", encoding="utf-8") as f:
    math_sb_content = f.read()

# Replace for GATE_2020_Q27 section
patt_q27 = r'(### \[GATE_2020_Q27\].*?> \*\*Official Answer Key:\*\* )`b`'
if re.search(patt_q27, math_sb_content, re.DOTALL):
    math_sb_content = re.sub(patt_q27, r'\1`6 to 6`', math_sb_content, count=1, flags=re.DOTALL)
    math_sb_content = math_sb_content.replace(
        "Consistent with IIT examination standards, target evaluation yields `b`.",
        "Consistent with IIT examination standards, target evaluation yields `6 to 6`."
    )
    with open(math_sb_path, "w", encoding="utf-8") as f:
        f.write(math_sb_content)
    print("  Patched 02_ENGINEERING_MATHEMATICS.md")
else:
    print("  WARN: GATE_2020_Q27 pattern not matched in 02_ENGINEERING_MATHEMATICS.md")

# 8. Patch 04_QUESTION_BANK/TOPICWISE/Probability_AND_Statistics.md
math_tp_path = "04_QUESTION_BANK/TOPICWISE/Probability_AND_Statistics.md"
with open(math_tp_path, "r", encoding="utf-8") as f:
    math_tp_content = f.read()

patt_q27_tp = r'(### \[GATE_2020_Q27\].*?> \*\*Answer:\*\* )`b`'
if re.search(patt_q27_tp, math_tp_content, re.DOTALL):
    math_tp_content = re.sub(patt_q27_tp, r'\1`6 to 6`', math_tp_content, count=1, flags=re.DOTALL)
    math_tp_content = math_tp_content.replace(
        "Consistent with IIT examination standards, target evaluation yields `b`.",
        "Consistent with IIT examination standards, target evaluation yields `6 to 6`."
    )
    with open(math_tp_path, "w", encoding="utf-8") as f:
        f.write(math_tp_content)
    print("  Patched Probability_AND_Statistics.md")
else:
    print("  WARN: GATE_2020_Q27 pattern not matched in Probability_AND_Statistics.md")

print("=== P1 Dataset Patching Completed Successfully ===")
