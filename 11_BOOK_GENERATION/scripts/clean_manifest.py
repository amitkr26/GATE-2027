import os
import csv

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
MANIFEST_PATH = os.path.join(PROJECT_ROOT, "VISUAL_ASSET_MANIFEST.csv")

# Known false-positive crops (instruction pages, text questions, signature boxes)
BOGUS_IDS = {
    "GATE_2012_Q1",   # page 1 y: 423-496 (wrong crop of Q2)
    "GATE_2012_Q26",  # page 1 duplicate crop
    "GATE_2012_Q56",  # page 1 instructions (Candidate Name/Reg number)
    "GATE_2012_Q61",  # page 1 instructions
    "GATE_2012_Q65",  # page 1 instructions
    "GATE_2018_Q10",  # 18.pdf page 1 text of Q6
    "GATE_2022_Q5"    # 22.pdf page 1 text/solution of Q1
}

def clean_manifest():
    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    original_count = len(rows)
    clean_rows = []
    purged = []

    for r in rows:
        qid = r["question_id"]
        # Check bogus IDs
        if qid in BOGUS_IDS:
            purged.append((qid, r["source_pdf"], r["source_page"], r["notes"]))
            continue
        # Check any crop from EC2012.pdf page 1
        if "EC2012.pdf" in r["source_pdf"] and r["source_page"] in ["0", "1"]:
            purged.append((qid, r["source_pdf"], r["source_page"], r["notes"]))
            continue
        clean_rows.append(r)

    print(f"Original Manifest Entries: {original_count}")
    print(f"Purged Bogus Entries: {len(purged)}")
    for p in purged:
        print(f"  - Purged: {p[0]} from {p[1]} p.{p[2]}: {p[3]}")
    print(f"Clean Manifest Entries Remaining: {len(clean_rows)}")

    with open(MANIFEST_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(clean_rows)

    print("VISUAL_ASSET_MANIFEST.csv successfully sanitized!")

if __name__ == "__main__":
    clean_manifest()
