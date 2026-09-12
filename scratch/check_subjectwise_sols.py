import os, sys, re

sys.stdout.reconfigure(encoding="utf-8")

sub_dir = "05_SOLUTIONS/SUBJECTWISE_SOLUTIONS"
q_count = 0
for f in os.listdir(sub_dir):
    if f.endswith(".md"):
        with open(os.path.join(sub_dir, f), "r", encoding="utf-8", errors="ignore") as file_in:
            text = file_in.read()
        matches = re.findall(r"###\s*Question\s*\d+|##\s*GATE_\d+", text)
        q_count += len(matches)
        print(f"  {f}: {len(matches)} questions")

print(f"\nTotal questions found across SUBJECTWISE_SOLUTIONS: {q_count}")

