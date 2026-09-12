import sys
sys.stdout.reconfigure(encoding="utf-8")
with open("04_QUESTION_BANK/YEARWISE/GATE_2012_EC_QUESTION_PAPER.md", "r", encoding="utf-8") as f:
    lines = [f.readline() for _ in range(50)]
print("".join(lines))
