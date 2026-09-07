import os
import csv
import hashlib
from datetime import datetime

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

TARGET_FILES = [
    "GATE_EC_2027_COMPLETE_PREPARATION_GUIDE.pdf",
    "GATE_EC_2027_COMPLETE_PREPARATION_GUIDE.docx",
    "GATE_EC_COMPLETE_QUESTION_BANK_ALL_YEARS.xlsx",
    "GATE_EC_COMPLETE_QUESTION_BANK_ALL_YEARS.csv",
    "VISUAL_ASSET_MANIFEST.csv",
    "FINAL_PUBLICATION_VALIDATION_REPORT.md",
    "11_BOOK_GENERATION/output/GATE_EC_2027_COMPLETE_PREPARATION_GUIDE.docx",
    "11_BOOK_GENERATION/output/GATE_EC_2027_COMPLETE_PREPARATION_GUIDE.pdf",
    "02_MASTER_DATASET/MASTER_QUESTION_DATASET_V7_FORENSIC.csv",
    "11_BOOK_GENERATION/scripts/07_build_docx.py",
    "11_BOOK_GENERATION/scripts/08_convert_to_pdf.py",
    "11_BOOK_GENERATION/scripts/09_validate_publication.py"
]

def compute_sha256(filepath):
    h = hashlib.sha256()
    with open(filepath, "rb") as f:
        while chunk := f.read(8192 * 1024):
            h.update(chunk)
    return h.hexdigest()

def inventory():
    records = []
    for rel_path in TARGET_FILES:
        full_path = os.path.join(PROJECT_ROOT, rel_path.replace("/", os.sep))
        if os.path.exists(full_path):
            stat = os.stat(full_path)
            size = stat.st_size
            ctime = datetime.fromtimestamp(stat.st_ctime).isoformat()
            mtime = datetime.fromtimestamp(stat.st_mtime).isoformat()
            sha256 = compute_sha256(full_path)
            records.append({
                "Filename": os.path.basename(full_path),
                "Relative_Path": rel_path,
                "Absolute_Path": full_path,
                "File_Size_Bytes": size,
                "Creation_Time": ctime,
                "Modification_Time": mtime,
                "SHA256": sha256
            })
        else:
            records.append({
                "Filename": os.path.basename(full_path),
                "Relative_Path": rel_path,
                "Absolute_Path": full_path,
                "File_Size_Bytes": -1,
                "Creation_Time": "MISSING",
                "Modification_Time": "MISSING",
                "SHA256": "MISSING"
            })

    out_csv_reports = os.path.join(PROJECT_ROOT, "12_PUBLICATION_AUDIT", "reports", "FILE_INVENTORY.csv")
    out_csv_root = os.path.join(PROJECT_ROOT, "12_PUBLICATION_AUDIT", "FILE_INVENTORY.csv")

    fieldnames = ["Filename", "Relative_Path", "Absolute_Path", "File_Size_Bytes", "Creation_Time", "Modification_Time", "SHA256"]
    for out_path in [out_csv_reports, out_csv_root]:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(records)

    print(f"Inventory completed: {len(records)} files recorded to {out_csv_reports} and {out_csv_root}")
    for r in records:
        print(f" - {r['Filename']}: {r['File_Size_Bytes']:,} bytes | SHA256: {r['SHA256'][:16]}...")

if __name__ == "__main__":
    inventory()
