import json, sys

sys.stdout.reconfigure(encoding="utf-8")

with open("gate_cbt_portal/src/data/questions.json", "r", encoding="utf-8") as f:
    cbt = json.load(f)

has_text = sum(1 for q in cbt if q.get("text"))
empty_text = sum(1 for q in cbt if not q.get("text"))
has_image = sum(1 for q in cbt if q.get("image"))
neither = sum(1 for q in cbt if not q.get("text") and not q.get("image"))

print(f"CBT total questions: {len(cbt)}")
print(f"Has non-empty 'text': {has_text}")
print(f"Empty/None 'text': {empty_text}")
print(f"Has image: {has_image}")
print(f"Neither text nor image: {neither}")

# check sample texts
print("\nSample text for Q0 (GATE_2012_Q1):")
print(cbt[0].get("text"))

