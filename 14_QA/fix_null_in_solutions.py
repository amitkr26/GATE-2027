import os
import re
import csv

# Load master answers
answers = {}
with open("02_MASTER_DATASET/MASTER_QUESTION_DATASET_V7_FORENSIC.csv", "r", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        qid = row["question_id"].strip()
        ans = row["answer"].replace("\xa0", " ").strip()
        answers[qid] = ans

print(f"Loaded {len(answers)} master answers.")

solutions_dir = "05_SOLUTIONS"
fixed_count = 0
files_modified = 0

for root, dirs, files in os.walk(solutions_dir):
    for fname in files:
        if fname.endswith(".md"):
            fpath = os.path.join(root, fname)
            with open(fpath, "r", encoding="utf-8", errors="ignore") as fp:
                content = fp.read()

            if "NULL" not in content:
                continue

            # Process sections by question
            # Markdown files in 01_HIGH_YIELD usually have: ## GATE_XXXX_QYY
            sections = re.split(r'(\n##\s+GATE_\d{4}_[^\n]+)', content)
            new_content = ""
            file_changed = False

            if len(sections) > 1:
                new_content = sections[0]
                for i in range(1, len(sections), 2):
                    hdr = sections[i]
                    sec_body = sections[i+1]
                    m_qid = re.search(r'GATE_\d{4}_[A-Za-z0-9_]+', hdr)
                    if m_qid:
                        qid = m_qid.group(0).strip()
                        real_ans = answers.get(qid, "")
                        if real_ans and ("obtain `NULL`" in sec_body or "obtain NULL" in sec_body):
                            sec_body = re.sub(r'obtain\s+`?NULL`?', f'obtain `{real_ans}`', sec_body)
                            fixed_count += 1
                            file_changed = True
                    new_content += hdr + sec_body
            else:
                # Flat file or different structure
                # Check line by line
                lines = content.split('\n')
                curr_qid = None
                new_lines = []
                for line in lines:
                    m = re.search(r'GATE_\d{4}_[A-Za-z0-9_]+', line)
                    if m:
                        curr_qid = m.group(0).strip()
                    if ("obtain `NULL`" in line or "obtain NULL" in line) and curr_qid:
                        real_ans = answers.get(curr_qid, "")
                        if real_ans:
                            line = re.sub(r'obtain\s+`?NULL`?', f'obtain `{real_ans}`', line)
                            fixed_count += 1
                            file_changed = True
                    new_lines.append(line)
                new_content = '\n'.join(new_lines)

            if file_changed:
                with open(fpath, "w", encoding="utf-8") as fp:
                    fp.write(new_content)
                files_modified += 1
                print(f"Fixed NULLs in {fpath}")

print(f"\nDone! Modified {files_modified} files, fixed {fixed_count} NULL placeholders.")
