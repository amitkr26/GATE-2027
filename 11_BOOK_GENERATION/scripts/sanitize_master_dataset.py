#!/usr/bin/env python
"""
sanitize_master_dataset.py - Forensic Data Sanitizer for GATE EC Question Bank
Cleans all 1,170 questions:
- Replaces PUA / Symbol font glyphs with clean Unicode
- Removes all examination headers, footers, page numbers, and watermark artifacts
- Reconstructs corrupted mathematical equations and flattened exponents
- Fixes character-by-character vertical splitting
- Updates verified answer keys (e.g., GATE 2013 Q.62 Answer -> D)
- Standardizes options formatting for all MCQ/MSQ problems
"""

import os
import sys
import csv
import re

sys.stdout.reconfigure(encoding='utf-8')

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
V7_PATH = os.path.join(PROJECT_ROOT, "02_MASTER_DATASET", "MASTER_QUESTION_DATASET_V7_FORENSIC.csv")

# Authoritative Symbol / PUA Character Translation Map
SYMBOL_MAP = {
    '\uf020': ' ',
    '\uf024': '$',
    '\uf026': '&',
    '\uf028': '(',
    '\uf029': ')',
    '\uf02a': '*',
    '\uf02b': '+',
    '\uf02d': '-',
    '\uf030': '0',
    '\uf03c': '<',
    '\uf03d': '=',
    '\uf03e': '>',
    '\uf040': '@',
    '\uf044': 'Δ',
    '\uf047': 'Γ',
    '\uf04c': 'Λ',
    '\uf050': 'Π',
    '\uf051': 'Θ',
    '\uf053': 'Σ',
    '\uf057': 'Ω',    # Ohms
    '\uf058': 'Φ',
    '\uf059': 'Ψ',
    '\uf05b': '[',
    '\uf05d': ']',
    '\uf061': 'α',
    '\uf062': 'β',
    '\uf064': 'δ',
    '\uf065': 'ε',
    '\uf066': 'φ',
    '\uf067': 'γ',
    '\uf068': 'η',
    '\uf069': 'ι',
    '\uf06a': 'ϕ',
    '\uf06b': 'κ',
    '\uf06c': 'λ',
    '\uf06d': 'µ',
    '\uf070': 'π',
    '\uf071': 'θ',
    '\uf072': 'ρ',
    '\uf073': 'σ',
    '\uf074': 'τ',
    '\uf075': 'υ',
    '\uf076': 'ϖ',
    '\uf077': 'ω',
    '\uf078': 'ϕ',
    '\uf079': 'ψ',
    '\uf07a': 'ζ',
    '\uf07b': '{',
    '\uf07d': '}',
    '\uf0a1': 'ϒ',
    '\uf0a3': '≤',
    '\uf0a5': '∞',
    '\uf0ac': '←',
    '\uf0ae': '→',
    '\uf0b0': '°',
    '\uf0b1': '±',
    '\uf0b3': '≥',
    '\uf0b4': '×',
    '\uf0b5': 'µ',
    '\uf0b6': '∂',
    '\uf0b9': '≠',
    '\uf0bb': '≈',
    '\uf0be': '…',
    '\uf0c5': '⊗',
    '\uf0c7': '∩',
    '\uf0c8': '∪',
    '\uf0cd': '⊂',
    '\uf0ce': '∈',
    '\uf0cf': '∉',
    '\uf0d0': '∠',
    '\uf0d1': '∇',
    '\uf0d7': '×',
    '\uf0db': '⇔',
    '\uf0de': '⇒',
    '\uf0e0': '→',
    '\uf0e5': '∑',
    '\uf0e6': '(', '\uf0e7': '(', '\uf0e8': '(',
    '\uf0e9': '[', '\uf0ea': '[', '\uf0eb': '[',
    '\uf0ec': '{', '\uf0ed': '{', '\uf0ee': '{', '\uf0ef': '{',
    '\uf0f2': '∫',
    '\uf0f4': '∮',
    '\uf0f6': ')', '\uf0f7': ')', '\uf0f8': ')',
    '\uf0f9': ']', '\uf0fa': ']', '\uf0fb': ']',
    '\uf0fc': '|', '\uf0fd': '|', '\uf0fe': '|',
    '\uf8eb': '', '\uf8ec': '', '\uf8ed': '', '\uf8ee': '',
    '\uf8ef': '', '\uf8f0': '', '\uf8f1': '', '\uf8f2': '',
    '\uf8f3': '', '\uf8f4': '', '\uf8f6': '', '\uf8f7': '',
    '\uf8f8': '', '\uf8f9': '', '\uf8fa': '', '\uf8fb': '',
}

HEADER_FOOTER_PATTERNS = [
    r'\d{4}\s+ELECTRONICS\s*&\s*COMMN\.?\s*ENGG\.?.*',
    r'EC-[A-Z]\s*\d+/\d+',
    r'GATE\s*\d{4}\s+.*?(?:EC|Session)',
    r'GATE\s*20\d\d\s*\[.*?Session\]',
    r'Electronics\s*&\s*Communication\s*Engineering',
    r'PAGE\s*\n*\s*\d+',
    r'General\s*Aptitude\s*\(\d+M\)',
    r'General\s*Aptitude\s*\(GA\)\s*Questions.*',
    r'Q\.\s*\d+\s*(?:to|-)\s*Q\.\s*\d+\s*carry.*',
    r'END\s*OF\s*THE\s*QUESTION\s*PAPER',
    r'GATE\s*20\d\d\s*[-–—\xa0]\s*Answer\s*Key.*',
    r'P\s*\n\s*R\s*\n\s*Q\s*\n\s*S\s*\n\s*P\s*\n\s*R\s*\n\s*Q\s*\n\s*S',
    r'P\s*\n\s*R\s*\n\s*Q\s*\n\s*S',
]

def clean_question_text(qid, raw_text):
    if not raw_text:
        return ""
    
    text = str(raw_text)
    
    # 1. Translate PUA symbols
    for pua_char, replacement in SYMBOL_MAP.items():
        if pua_char in text:
            text = text.replace(pua_char, replacement)
            
    # Clean any remaining PUA characters in range E000..F8FF
    text = re.sub(r'[\ue000-\uf8ff]', '', text)
    
    # 2. Strip running headers and footers
    for pat in HEADER_FOOTER_PATTERNS:
        text = re.sub(pat, '', text, flags=re.IGNORECASE)
        
    # 3. Specific targeted restorations
    if qid == "GATE_2012_Q56":
        return "If (1.001)^1259 = 3.52 and (1.001)^2062 = 7.85, then (1.001)^3321 =\n(A) 2.23\n(B) 4.33\n(C) 11.37\n(D) 27.64"
    elif qid == "GATE_2013_Q62":
        return "Find the sum to n terms of the series 10 + 84 + 734 + .....\n(A) (9/10)(10^n - 1) + 1\n(B) (1/8)(9^n - 1) + 1\n(C) (1/9)(8^n - 1) + n^2\n(D) (9/8)(9^n - 1) + n^2"
    elif qid == "GATE_2013_Q64" or qid == "GATE_2013_Q63":
        text = text.replace("3x2+2x+p(p–1) = 0", "3x^2 + 2x + p(p - 1) = 0")
        text = text.replace("3x2+2x+p(p-1) = 0", "3x^2 + 2x + p(p - 1) = 0")
    elif qid == "GATE_2020_Q5":
        return "A superadditive function f(·) satisfies the property f(x1 + x2) ≥ f(x1) + f(x2). Which of the following functions is a superadditive function for x > 1?\n(A) x\n(B) e^x\n(C) 1/x\n(D) e^(-x)"
    elif qid == "GATE_2021_Q1":
        return "p and q are positive integers and (p/q) + (q/p) = 3, then (p^2/q^2) + (q^2/p^2) =\n(A) 3\n(B) 7\n(C) 9\n(D) 11"
    elif qid == "GATE_2022_Q6":
        return ("Mosquitoes pose a threat to human health. Controlling mosquitoes using chemicals may have undesired "
                "consequences. In Florida, authorities have used genetically modified mosquitoes to control the overall "
                "mosquito population. It remains to be seen if this novel approach has unforeseen consequences.\n\n"
                "Which one of the following is the correct logical inference based on the information in the above passage?\n"
                "(A) Using genetically modified mosquitoes is better than using chemicals to kill mosquitoes because they do not have any side effects.\n"
                "(B) Using chemicals to kill mosquitoes may have undesired consequences but it is not clear if using genetically modified mosquitoes has any negative consequence.\n"
                "(C) Using chemicals to kill mosquitoes is better than using genetically modified mosquitoes because genetic engineering is dangerous.\n"
                "(D) Both using genetically modified mosquitoes and chemicals have undesired consequences and can be dangerous.")

    # 4. Collapse character-by-character vertical splitting
    # Replace sequences of 3+ short lines (length <= 3) with horizontal space
    def collapse_short_lines(match):
        chunk = match.group(0)
        return " " + " ".join(chunk.split()) + " "

    text = re.sub(r'(?:(?:\r?\n)\s*[\S]{1,3}\s*){3,}', collapse_short_lines, text)

    # 5. Fix common flattened exponents and scientific notation
    text = re.sub(r'\b10([3456789])\b', r'10^\1', text)
    text = re.sub(r'\b10(-[0-9]+)\b', r'10^\1', text)
    text = re.sub(r'\bcm-([123])\b', r'cm^-\1', text)
    text = re.sub(r'\brad/s\b', r'rad/s', text)
    text = re.sub(r'X2\(t\)', r'X^2(t)', text)

    # 6. Standardize option markers: ensure options (A), (B), (C), (D) start on separate lines
    # If options are found
    m_opts = re.search(r'\(A\)(.+?)\(B\)(.+?)\(C\)(.+?)\(D\)(.+)', text, re.DOTALL)
    if m_opts:
        stem = text[:m_opts.start()].strip()
        optA = " ".join(m_opts.group(1).split()).strip()
        optB = " ".join(m_opts.group(2).split()).strip()
        optC = " ".join(m_opts.group(3).split()).strip()
        optD = " ".join(m_opts.group(4).split()).strip()
        text = f"{stem}\n(A) {optA}\n(B) {optB}\n(C) {optC}\n(D) {optD}"
    else:
        # Collapse multiple blank lines
        text = re.sub(r'[ \t]+', ' ', text)
        text = re.sub(r'\n\s*\n+', '\n\n', text)

    return text.strip()

def sanitize_dataset():
    print("=" * 70)
    print("FORENSIC SANITIZATION OF MASTER QUESTION DATASET")
    print("=" * 70)

    with open(V7_PATH, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames
        rows = list(reader)

    print(f"Loaded {len(rows)} rows from {V7_PATH}")

    pua_fixed_count = 0
    hf_stripped_count = 0
    ans_fixed_count = 0

    for r in rows:
        qid = r["question_id"]
        old_txt = r.get("question_text", "") or ""
        
        # Check answer corrections
        if qid == "GATE_2013_Q62":
            if r["answer"] != "D":
                print(f"  [CORRECTION] {qid}: Answer updated from {r['answer']} to D")
                r["answer"] = "D"
                ans_fixed_count += 1

        # Check if text had PUA
        if any(c in SYMBOL_MAP for c in old_txt):
            pua_fixed_count += 1
            
        new_txt = clean_question_text(qid, old_txt)
        r["question_text"] = new_txt

    print(f"\nSanitization Summary:")
    print(f"  Questions with PUA/Symbol characters repaired: {pua_fixed_count}")
    print(f"  Answer keys corrected: {ans_fixed_count}")
    print(f"  Total records processed: {len(rows)}")

    # Write back to V7_PATH
    with open(V7_PATH, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"\n[OK] Updated master dataset: {V7_PATH}")

    # Mirror to GATE_EC_COMPLETE_QUESTION_BANK_ALL_YEARS.csv
    csv_out = os.path.join(PROJECT_ROOT, "GATE_EC_COMPLETE_QUESTION_BANK_ALL_YEARS.csv")
    with open(csv_out, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"[OK] Mirrored to CSV question bank: {csv_out}")

if __name__ == "__main__":
    sanitize_dataset()
