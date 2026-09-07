import pymupdf

doc = pymupdf.open("GATE_EC_2027_COMPLETE_PREPARATION_GUIDE.pdf")
print(f"Auditing all {len(doc)} pages for forbidden coaching and boilerplate strings...")

forbidden = [
    "gateacademy", "gate academy", "gateforum", "made easy", "ace engineering",
    "candidate response", "chosen option", "given answer", "to obtain null",
    "standard analytical method", "this question is an analytical problem from gate"
]

found = {}
for i, page in enumerate(doc):
    text = page.get_text().lower()
    for f in forbidden:
        if f in text:
            found.setdefault(f, []).append(i + 1)

print("Scan Results:")
for f in forbidden:
    pages = found.get(f, [])
    print(f"  - '{f}': {len(pages)} occurrences {pages[:5]}")
