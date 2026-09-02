import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
v5 = ROOT / "02_MASTER_DATASET" / "MASTER_QUESTION_DATASET_V5_CANDIDATE.csv"
tax = ROOT / "11_BOOK_GENERATION" / "02_TAXONOMY_AND_ARCHITECTURE" / "01_PHASE20_MASTER_BOOK_TAXONOMY.csv"

with open(v5, "r", encoding="utf-8") as fp:
    v5_rows = list(csv.DictReader(fp))
with open(tax, "r", encoding="utf-8") as fp:
    tax_rows = list(csv.DictReader(fp))

print(f"Reconciling V5 ({len(v5_rows)} rows) with Book Taxonomy ({len(tax_rows)} rows)...")
assert len(v5_rows) == len(tax_rows) == 1170, "Count mismatch!"

v5_qids = set(r["question_id"] for r in v5_rows)
tax_qids = set(r["question_id"] for r in tax_rows)
assert v5_qids == tax_qids, "QID mismatch between dataset and taxonomy!"

print("Taxonomy Reconciliation: 100% PERFECT MATCH (1,170 / 1,170)")
