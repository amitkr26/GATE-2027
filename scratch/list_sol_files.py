import os, sys

sys.stdout.reconfigure(encoding="utf-8")

sol_files = []
for root, dirs, files in os.walk("05_SOLUTIONS"):
    for f in files:
        if f.endswith(".md"):
            sol_files.append(os.path.join(root, f))

print(f"Total markdown files in 05_SOLUTIONS: {len(sol_files)}")
for sf in sol_files:
    print(f"  {sf}")

