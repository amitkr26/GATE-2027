import json, csv, sys

sys.stdout.reconfigure(encoding="utf-8")

with open("02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv", "r", encoding="utf-8") as f:
    master = list(csv.DictReader(f))

with open("gate_cbt_portal/src/data/questions.json", "r", encoding="utf-8") as f:
    cbt = json.load(f)

cbt_by_id = {q["id"]: q for q in cbt}

# Check GATE 2007 Q1 in CBT
print("--- GATE 2007 Q1 in Master vs CBT ---")
for r in master:
    if r["question_id"] == "GATE_2007_Q1":
        print("Master text:", r["question_text"])
        print("Master options:", r["options"])
        print("Master answer:", r["answer"])
if "GATE_2007_Q1" in cbt_by_id:
    cq = cbt_by_id["GATE_2007_Q1"]
    print("CBT text:", cq.get("question"))
    print("CBT options:", cq.get("options"))
    print("CBT answer:", cq.get("answer"))

# Check GATE 2015 S1 Q1 in Master vs CBT
print("\n--- GATE 2015 S1 Q1 in Master vs CBT ---")
for r in master:
    if r["question_id"] == "GATE_2015_S1_Q1":
        print("Master text:", r["question_text"][:100])
        print("Master options:", r["options"])
        print("Master answer:", r["answer"])
if "GATE_2015_S1_Q1" in cbt_by_id:
    cq = cbt_by_id["GATE_2015_S1_Q1"]
    print("CBT text:", cq.get("question")[:100] if cq.get("question") else None)
    print("CBT options:", cq.get("options"))
    print("CBT answer:", cq.get("answer"))

# Check how many questions in CBT have real text and real options
cbt_placeholder_opts = 0
cbt_placeholder_ans = 0
for q in cbt:
    opts = q.get("options", [])
    if opts == ["Option A", "Option B", "Option C", "Option D"]:
        cbt_placeholder_opts += 1
    ans = str(q.get("answer", ""))
    if "Refer" in ans:
        cbt_placeholder_ans += 1

print(f"\nCBT total questions: {len(cbt)}")
print(f"CBT questions with placeholder options: {cbt_placeholder_opts}")
print(f"CBT questions with 'Refer' in answer: {cbt_placeholder_ans}")

