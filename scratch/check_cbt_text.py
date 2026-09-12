import json

with open("gate_cbt_portal/src/data/questions.json", "r", encoding="utf-8") as f:
    cbt = json.load(f)

none_text = sum(1 for q in cbt if not q.get("question"))
has_image = sum(1 for q in cbt if q.get("image"))
both_none_and_no_image = sum(1 for q in cbt if not q.get("question") and not q.get("image"))

print(f"CBT total questions: {len(cbt)}")
print(f"CBT questions with no/None question text: {none_text}")
print(f"CBT questions with image: {has_image}")
print(f"CBT questions with neither text nor image: {both_none_and_no_image}")
