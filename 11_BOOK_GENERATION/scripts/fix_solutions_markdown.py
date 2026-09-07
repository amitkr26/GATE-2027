import os
import re

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SOL_FILE = os.path.join(PROJECT_ROOT, "05_SOLUTIONS", "SUBJECTWISE_SOLUTIONS", "01_GENERAL_APTITUDE_SOLUTIONS.md")

Q56_CORRECTED = """### GATE_2012_Q56 (GATE 2012 | Q.56 | 1M | Numerical Ability)

**Question Statement:**
If $(1.001)^{1259} = 3.52$ and $(1.001)^{2062} = 7.85$, then $(1.001)^{3321} =$
(A) 2.23
(B) 4.33
(C) 11.37
(D) 27.64

**Verified Answer:** **`D`**

**Step-by-Step Derivation & Concept Notes:**
- **Core Principle:** By the fundamental law of exponents for any positive real base $a$, the product of powers with the same base satisfies $a^{m+n} = a^m \\times a^n$.
- **Analytical Steps:**
  1. Observe the relationship between the three given exponents:
     $$1259 + 2062 = 3321$$
  2. Decompose the target exponential expression into a product of the two given power terms:
     $$(1.001)^{3321} = (1.001)^{1259 + 2062} = (1.001)^{1259} \\times (1.001)^{2062}$$
  3. Substitute the given evaluations:
     $$(1.001)^{1259} = 3.52, \\quad (1.001)^{2062} = 7.85$$
     $$(1.001)^{3321} = 3.52 \\times 7.85$$
  4. Perform the multiplication:
     $$3.52 \\times 7.85 = 27.632 \\approx 27.64$$
- **Final Result:** The evaluated result is $27.64$, matching Option (D).
"""

Q62_CORRECTED = """### GATE_2013_Q62 (GATE 2013 | Q.62 | 2M | Numerical Ability)

**Question Statement:**
Find the sum to $n$ terms of the series $10 + 84 + 734 + \\dots$
(A) $\\frac{1}{9}(10^n - 1) + n$
(B) $\\frac{1}{8}(9^n - 1) + 1$
(C) $\\frac{1}{9}(8^n - 1) + n^2$
(D) $\\frac{9}{8}(9^n - 1) + n^2$

**Verified Answer:** **`D`**

**Step-by-Step Derivation & Concept Notes:**
- **Core Principle:** Decompose each term of the series into a geometric progression (GP) component and an arithmetic progression (AP) component.
- **Analytical Steps:**
  1. Analyze the first three terms of the series:
     - $T_1 = 10 = 9^1 + 1$
     - $T_2 = 84 = 81 + 3 = 9^2 + 3$
     - $T_3 = 734 = 729 + 5 = 9^3 + 5$
  2. The $k$-th term of the series is therefore:
     $$T_k = 9^k + (2k - 1)$$
  3. Summing from $k = 1$ to $n$:
     $$S_n = \\sum_{k=1}^n T_k = \\sum_{k=1}^n 9^k + \\sum_{k=1}^n (2k - 1)$$
  4. The first summation is a geometric progression with first term $a = 9$, common ratio $r = 9$, and $n$ terms:
     $$\\sum_{k=1}^n 9^k = \\frac{9(9^n - 1)}{9 - 1} = \\frac{9}{8}(9^n - 1)$$
  5. The second summation is the sum of the first $n$ odd positive integers, which equals $n^2$:
     $$\\sum_{k=1}^n (2k - 1) = n^2$$
  6. Combining both parts:
     $$S_n = \\frac{9}{8}(9^n - 1) + n^2$$
  7. Verification for $n = 1$ and $n = 2$:
     - For $n = 1$: $S_1 = \\frac{9}{8}(8) + 1 = 9 + 1 = 10$ (Matches $T_1$).
     - For $n = 2$: $S_2 = \\frac{9}{8}(80) + 4 = 90 + 4 = 94$ (Matches $10 + 84$).
- **Final Result:** The correct sum is $\\frac{9}{8}(9^n - 1) + n^2$, matching Option (D).
"""

def fix_solutions():
    with open(SOL_FILE, "r", encoding="utf-8") as f:
        content = f.read()

    # 1. Replace GATE_2012_Q56
    pat_q56 = re.compile(r'### GATE_2012_Q56.*?(?=\n### GATE_2012_Q57)', re.DOTALL)
    if not pat_q56.search(content):
        print("ERROR: GATE_2012_Q56 pattern not matched in solution file!")
    else:
        content = pat_q56.sub(lambda m: Q56_CORRECTED.strip() + "\n\n", content)
        print("Successfully replaced GATE_2012_Q56 with rigorous derivation!")

    # 2. Replace GATE_2013_Q62
    pat_q62 = re.compile(r'### GATE_2013_Q62.*?(?=\n### GATE_2013_Q63)', re.DOTALL)
    if not pat_q62.search(content):
        print("ERROR: GATE_2013_Q62 pattern not matched in solution file!")
    else:
        content = pat_q62.sub(lambda m: Q62_CORRECTED.strip() + "\n\n", content)
        print("Successfully replaced GATE_2013_Q62 with rigorous derivation!")

    with open(SOL_FILE, "w", encoding="utf-8") as f:
        f.write(content)

    print("01_GENERAL_APTITUDE_SOLUTIONS.md successfully updated!")

if __name__ == "__main__":
    fix_solutions()
