import json, csv

with open("02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv", "r", encoding="utf-8") as f:
    master_csv = list(csv.DictReader(f))

with open("02_MASTER_DATASET/MASTER_QUESTION_DATASET.json", "r", encoding="utf-8") as f:
    master_json = json.load(f)

print(f"Master CSV length: {len(master_csv)}, Master JSON length: {len(master_json)}")

csv_map = {r["question_id"]: r for r in master_csv}
json_map = {r["question_id"]: r for r in master_json}

print(f"Unique IDs in CSV: {len(csv_map)}, Unique IDs in JSON: {len(json_map)}")

diffs = []
for qid, rc in csv_map.items():
    if qid not in json_map:
        diffs.append((qid, "missing_in_json"))
        continue
    rj = json_map[qid]
    for k, v in rc.items():
        v_j = str(rj.get(k, "")) if rj.get(k) is not None else ""
        v_c = str(v) if v is not None else ""
        if v_c != v_j and not (v_c == "None" and v_j == "") and not (v_c == "" and v_j == "None"):
            diffs.append((qid, k, v_c, v_j))

print(f"Total non-trivial field differences between CSV and JSON: {len(diffs)}")
if diffs:
    print("Sample differences:", diffs[:10])
