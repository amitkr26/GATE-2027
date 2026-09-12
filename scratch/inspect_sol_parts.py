import sys

sys.stdout.reconfigure(encoding="utf-8")

with open("05_SOLUTIONS/SUBJECTWISE_SOLUTIONS/01_GENERAL_APTITUDE_SOLUTIONS.md", "r", encoding="utf-8") as f:
    text = f.read()

parts = text.split("### GATE_")
print(f"Total parts: {len(parts)}")
for i in range(1, 4):
    print(f"\n--- Part {i} ---")
    print(parts[i][:500])

