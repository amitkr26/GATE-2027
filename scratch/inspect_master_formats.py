import csv

with open("02_MASTER_DATASET/MASTER_QUESTION_DATASET.csv", "r", encoding="utf-8") as f:
    master = list(csv.DictReader(f))

print("Sample row 0:")
for k, v in master[0].items():
    print(f"  {k}: {repr(v)[:100]}")

print("\nSample row 50:")
for k, v in master[50].items():
    print(f"  {k}: {repr(v)[:100]}")

print("\nSample row 500:")
for k, v in master[500].items():
    print(f"  {k}: {repr(v)[:100]}")

print("\nDistinct answers:")
answers = set(r.get("answer") for r in master)
print("Total distinct answers:", len(answers))
print("Sample answers:", sorted(list(answers))[:30])

print("\nSample options:")
for r in master[:5]:
    print(f"QID: {r['question_id']} | Type: {r['question_type']} | Options: {repr(r['options'])[:120]}")

