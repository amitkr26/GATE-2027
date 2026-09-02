import sys, json, hashlib, csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT.parent

print("=== GATE EC 2027 System Integrity Verification Tool ===")
print(f"Project Root: {ROOT}")

# Check critical datasets
v5 = ROOT / "02_MASTER_DATASET" / "MASTER_QUESTION_DATASET_V5_CANDIDATE.csv"
v4 = ROOT / "02_MASTER_DATASET" / "MASTER_QUESTION_DATASET_V4_FINAL_AUDITED.csv"

assert v5.exists(), "ERROR: V5 Candidate missing!"
assert v4.exists(), "ERROR: V4 Audited missing!"

with open(v5, "r", encoding="utf-8") as fp:
    v5_rows = list(csv.DictReader(fp))
with open(v4, "r", encoding="utf-8") as fp:
    v4_rows = list(csv.DictReader(fp))

print(f"V5 Candidate: {len(v5_rows)} rows (Expected 1170)")
print(f"V4 Audited:   {len(v4_rows)} rows (Expected 780)")

# Check 28 PDFs
pdfs = sorted([f for f in SRC.iterdir() if f.is_file() and f.suffix.lower() == ".pdf"])
print(f"Source PDFs:  {len(pdfs)} files (Expected 28)")
assert len(pdfs) == 28, "Source PDF count mismatch!"

print("Integrity Status: PASS")
