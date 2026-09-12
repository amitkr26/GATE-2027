import os, sys, re

sys.stdout.reconfigure(encoding="utf-8")

qb_dir = "04_QUESTION_BANK/YEARWISE"
corrupted_q1 = []
for f in os.listdir(qb_dir):
    if f.endswith(".md"):
        with open(os.path.join(qb_dir, f), "r", encoding="utf-8", errors="ignore") as file_in:
            text = file_in.read()
        if "### Question 1" in text:
            # get the text under Question 1
            part = text.split("### Question 1")[1][:800]
            if "examination hall" in part.lower() or "rough work" in part.lower() or "registration number" in part.lower() or "carry 1 mark each" in part.lower():
                corrupted_q1.append(f)

print(f"Total yearwise question papers with instructions in Question 1: {len(corrupted_q1)}")
for f in corrupted_q1:
    print(f"  {f}")

