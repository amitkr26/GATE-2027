import json

with open("gate_cbt_portal/src/data/questions.json", "r", encoding="utf-8") as f:
    cbt = json.load(f)

print("CBT question 0 keys:", list(cbt[0].keys()))
for k, v in cbt[0].items():
    print(f"  {k}: {repr(v)}")

# check how many have 'text' vs 'question'
has_text = sum(1 for q in cbt if "text" in q)
has_question = sum(1 for q in cbt if "question" in q)
print(f"Has 'text': {has_text}, Has 'question': {has_question}")
