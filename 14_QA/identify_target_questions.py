import csv
import collections

# Load questions exactly as 07_build_docx.py
v7_path = "02_MASTER_DATASET/MASTER_QUESTION_DATASET_V7_FORENSIC.csv"
questions_by_subject = collections.defaultdict(lambda: collections.defaultdict(list))

with open(v7_path, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        subj = row["subject"].strip()
        topic = row["topic"].strip()
        questions_by_subject[subj][topic].append(row)

# Prefix map from 07_build_docx.py
SUBJ_PREFIX = {
    "Networks": "NET",
    "Signals and Systems": "SIG",
    "Electronic Devices": "EDC",
    "Analog Circuits": "ANA",
    "Digital Circuits": "DIG",
    "Control Systems": "CTL",
    "Communications": "COM",
    "Electromagnetics": "EMF",
    "Engineering Mathematics": "MTH",
    "General Aptitude": "APT",
}

target_tags = {"Q-NET-162", "Q-CTL-052", "Q-COM-023"}

# Subject order
SUBJECT_ORDER = [
    "General Aptitude", "Engineering Mathematics", "Networks",
    "Signals and Systems", "Electronic Devices", "Analog Circuits",
    "Digital Circuits", "Control Systems", "Communications", "Electromagnetics"
]

manifest = {}
with open("VISUAL_ASSET_MANIFEST.csv", "r", encoding="utf-8") as f:
    r = csv.DictReader(f)
    for row in r:
        manifest[row["question_id"]] = row

subj_counter = collections.defaultdict(int)
for subj_name in SUBJECT_ORDER:
    topics_dict = questions_by_subject.get(subj_name, {})
    if not topics_dict:
        continue
    for topic_name, q_list in sorted(topics_dict.items()):
        q_list.sort(key=lambda x: (int(x["year"]), x.get("session", ""), int(x["question_number"])))
        for q_row in q_list:
            subj_counter[subj_name] += 1
            q_idx = subj_counter[subj_name]
            prefix = SUBJ_PREFIX.get(subj_name, "Q")
            tag = f"Q-{prefix}-{q_idx:03d}"
            if tag in target_tags:
                qid = q_row["question_id"]
                m_row = manifest.get(qid)
                print(f"Tag: {tag} | QID: {qid} | Year: {q_row['year']} | QNum: {q_row['question_number']} | Subj: {subj_name} | Topic: {topic_name}")
                if m_row:
                    print(f"   Manifest Image: {m_row['relative_path']}")
                else:
                    print(f"   Manifest Image: NONE (Check if card crop exists)")
