import sys

sys.stdout.reconfigure(encoding="utf-8")

with open("05_SOLUTIONS/SUBJECTWISE_SOLUTIONS/01_GENERAL_APTITUDE_SOLUTIONS.md", "r", encoding="utf-8") as f:
    text = f.read()

parts = text.split("### Question")
print("Header of 01_GENERAL_APTITUDE_SOLUTIONS.md:")
print(parts[0][:300])

print("\nSample Solution 1:")
if len(parts) > 1:
    print(parts[1][:600])

print("\nSample Solution 2:")
if len(parts) > 2:
    print(parts[2][:600])
