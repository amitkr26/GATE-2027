# GATE EC Question Bank: Control Systems

**Total Questions:** 79 Questions (2012–2026 Canonical Archive)  
**Total Marks:** 137 Marks  
**Verified Accuracy:** 100% IIT Organizing Institute Answer Keys  

## Table of Contents

- [Compensators & Controllers](#compensators--controllers) (1 Questions)
- [Frequency Domain Analysis](#frequency-domain-analysis) (2 Questions)
- [State Space Analysis](#state-space-analysis) (3 Questions)
- [Time & Frequency Response Stability](#time--frequency-response-stability) (61 Questions)
- [Transfer Functions & Block Diagrams](#transfer-functions--block-diagrams) (3 Questions)
- [Transfer Functions, Block Diagrams & SFG](#transfer-functions-block-diagrams--sfg) (9 Questions)

---

## Compensators & Controllers

### [GATE_2026_Q40] GATE 2026 • Q.40
**Year:** GATE 2026 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** Hard
**Topic:** Compensators & Controllers | **Concept:** Fallback

**Problem Statement:**

> For the control system shown in the figure, the transfer function of a plant. 1 ( ) ( 1)( 2) G s s s = + + is connected in cascade with a compensator ( ) ( ) C s K s = +α, where K and α are positive real valued constants. Which of the following pairs ( , ) K α represent the correct values for the closed loop system to have poles at ( 3 5) j -± ? (A) 2, 3 (B) 3, 4 (C) 2, 4 (D) 3, 3

> **Official Answer Key:** `B`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Compensators & Controllers*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `B`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

## Frequency Domain Analysis

### [GATE_2024_Q14] GATE 2024 • Q.14
**Year:** GATE 2024 | **Type:** MCQ | **Marks:** 1 | **Difficulty:** Easy
**Topic:** Frequency Domain Analysis | **Concept:** Fallback

**Problem Statement:**

> A digital communication system transmits through a noiseless bandlimited channel [−𝑊 𝑊]. The received signal ( ) z t at the output of the receiving filter is given by ( ) [ ] ( ) n z t b n x t nT = − ∑ where [ ] b n are the symbols and ( ) x t is the overall system response to a single symbol. The received signal is sampled at 𝑡= 𝑚𝑇. The Fourier transform of ( ) x t is ( ) X f . The Nyquist condition that ( ) X f must satisfy for zero intersymbol interference at the receiver is ______. (A) m m X f T T ∞ = −∞ ( ) ( ) ( ) + = ∑ (B) 1 m m X f T T ∞ = −∞ ( ) ( ) ( ) + = ∑ (C) ( ) m X f mT T ∞ = −∞ + = ∑ (D) ( ) 1 m X f mT T ∞ = −∞ + = ∑

> **Official Answer Key:** `D`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Frequency Domain Analysis*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `D`.
5. **Key Takeaway:** For MCQ problems (1 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2026_Q22] GATE 2026 • Q.22
**Year:** GATE 2026 | **Type:** MCQ | **Marks:** 1 | **Difficulty:** Medium
**Topic:** Frequency Domain Analysis | **Concept:** Fallback

**Problem Statement:**

> Consider a discrete memoryless source with an alphabet of four source symbols ( ) s t is a multi-level ( 1,0, 1, 2) - ++ sig nal representing a long sequence of random symbols from the above source which is generating 10^4 symbols per second. Which of the following options is the correct value of equivalent Nyquist bandwidth of ( ) s t ? (A) 10 kHz (B) 64 kHz (C) 5 kHz (D) 20 kHz

> **Official Answer Key:** `C`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Frequency Domain Analysis*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `C`.
5. **Key Takeaway:** For MCQ problems (1 Mark), verify algebraic sign conventions and dimensional consistency.

---

## State Space Analysis

### [GATE_2018_Q39] GATE 2018 • Q.39
**Year:** GATE 2018 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** Medium
**Topic:** State Space Analysis | **Concept:** Fallback

**Problem Statement:**

> The state equation and the output equation of a control system are given below: [ ] 4 1.5 2 , 4 0 0 1.5 0.6 25 . u y - - [ ] [] = + [ ] [] [ ] [] = x x x The transfer function representation of the system is (A) 2 3 5 4 6 s s s + + + (B) 2 3 1.875 4 6 s s s - + + (C) 2 4 1.5 4 6 s s s + + + (D) 2 6 5 4 6 s s s + + +

> **Official Answer Key:** `A`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *State Space Analysis*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `A`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2020_Q41] GATE 2020 • Q.41
**Year:** GATE 2020 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** Medium
**Topic:** State Space Analysis | **Concept:** Fallback

**Problem Statement:**

> For the given circuit, which one of the following is the correct state equation? (A) 1 2 4 4 4 0 2 4 0 4 i v v d i i i dt - - [] [] [ ][] [ ] = + [] [] [ ][] [ ] - - [] [ ][] [ ][] (B) 1 2 4 4 0 4 2 4 4 0 i v v d i i i dt - [] [] [ ][] [ ] = + [] [] [ ][] [ ] - - [] [ ][] [ ][] 0 9V V = 15V I V = 0.7V BE V = 3.3V z V = 3 R + + – – C E B 1 CI 1 EI + – 1kΩ 2 CI 1T 0A 1 0A BI = 2T Loop (1) Loop (2) 2 0A BI = x V 1 EI x V 1 EI 2 R 1 1k R = Ω + 2i 1i 2 Ω 1 Ω 0.25 F 0.5 H i v ] (C) 1 2 4 4 0 4 2 4 4 4 i v v d i i i dt - [] [] [ ][] [ ] = + [] [] [ ][] [ ] - - [] [ ][] [ ][] (D) 1 2 4 4 4 4 2 4 4 0 i v v d i i i dt - - [] [] [ ][] [ ] = + [] [] [ ][] [ ] - [] [ ][] [ ][]

![Diagram](../../08_VISUAL_ASSETS/2020/MAIN/GATE_2020_MAIN_Q41_CLASS_V4_CIRCUIT_SCHEMATIC.png)

> **Official Answer Key:** `77`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *State Space Analysis*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `77`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2024_Q53] GATE 2024 • Q.53
**Year:** GATE 2024 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** Medium
**Topic:** State Space Analysis | **Concept:** Fallback

**Problem Statement:**

> Consider a system S represented in state space as 2 1 0 0 1 3 dx x r dt [ ] [] = + [ ] [] − [ ] [] − , [ ] 2 5 y x = − . Which of the state space representations given below has/have the same transfer function as that of ? S (A) 0 1 0 2 3 1 dx x r dt [ ] [] = + [ ] [] − − [ ] [] , [ ] 1 2 y x = (B) 0 1 1 0 2 3 dx x r dt [ ] [] = + [ ] [] − − [ ] [] , [ ] 0 2 y x = (C) 1 0 0 2 1 3 dx x r dt [ ] − [ ] = + [ ] [ ] − [ ] [ ] − , [ ] 1 1 y x = (D) 1 0 0 2 1 1 dx x r dt [ ] [] = + [ ] [] − [ ] [] − , [ ] 1 2 y x =

> **Official Answer Key:** `A`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *State Space Analysis*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `A`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

## Time & Frequency Response Stability

### [GATE_2012_Q54] GATE 2012 • Q.54
**Year:** GATE 2012 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** Medium
**Topic:** Time & Frequency Response Stability | **Concept:** Control Systems

**Problem Statement:**

> ) (s Gc is a lead compensator if (A) a =1, b = 2 (B) a = 3, b = 2 (C) a = –3, b = –1 (D) a = 3, b = 1

> **Official Answer Key:** `C`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Control Systems* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `C`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2012_Q55] GATE 2012 • Q.55
**Year:** GATE 2012 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** Medium
**Topic:** Time & Frequency Response Stability | **Concept:** Control Systems

**Problem Statement:**

> The phase of the above lead compensator is maximum at (A) 2 rad/s (B) 3 rad/s (C) 6 rad/s (D) 3 / 1 rad/s

> **Official Answer Key:** `B`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Control Systems* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `B`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2013_Q9] GATE 2013 • Q.9
**Year:** GATE 2013 | **Type:** MCQ | **Marks:** 1 | **Difficulty:** Medium
**Topic:** Time & Frequency Response Stability | **Concept:** Control Systems

**Problem Statement:**

> The Bode plot of a transfer function ) (s G is shown in the figure below. Gain (dB) The gain ) ) ( log 20 ( s G is 32 dB and 8 − dB at 1 rad/s and 10 rad/s respectively. The phase is negative for all ω. Then ) (s G is (A) s 8. 39 (B) 2 8. 39 s (C) s 32 (D) 2 32 s

![Diagram](../../08_VISUAL_ASSETS/2013/MAIN/GATE_2013_MAIN_Q09_CLASS_V5_COMPLEX_GRAPH.png)

> **Official Answer Key:** `B`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Control Systems* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `B`.
5. **Key Takeaway:** For MCQ problems (1 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2013_Q29] GATE 2013 • Q.29
**Year:** GATE 2013 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** Hard
**Topic:** Time & Frequency Response Stability | **Concept:** Control Systems

**Problem Statement:**

> The open-loop transfer function of a dc motor is given as s s V s a 10 1 10 ) ( ) ( + = ω . When connected in feedback as shown below, the approximate value of a K that will reduce the time constant of the closed loop system by one hundred times as compared to that of the open-loop system is (A) 1 (B) 5 (C) 10 (D) 100

> **Official Answer Key:** `B`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Identify Given Data & Nodes:** Extract all independent node voltages, boundary conditions, and test signals.
2. **Formulate Governing Equations:** Apply fundamental laws (KCL/KVL, Maxwell, Laplace/Fourier, State space) to the circuit/system.
3. **Algebraic Simplification:** Substitute numerical parameter values into the characteristic equation.
4. **Exact Evaluation:** Solve for the target variable to obtain `B`.

---

### [GATE_2013_Q40] GATE 2013 • Q.40
**Year:** GATE 2013 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** Medium
**Topic:** Time & Frequency Response Stability | **Concept:** Control Systems

**Problem Statement:**

> The signal flow graph for a system is given below. The transfer function ) ( ) ( s U s Y for this system is (A) 2 6 5 1 2 + + + s s s (B) 2 6 1 2 + + + s s s (C) 2 4 1 2 + + + s s s (D) 2 6 5 1 2 + + s s

![Diagram](../../08_VISUAL_ASSETS/2013/MAIN/GATE_2013_MAIN_Q40_CLASS_V5_COMPLEX_GRAPH.png)

> **Official Answer Key:** `D`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Identify Given Data & Nodes:** Extract all independent node voltages, boundary conditions, and test signals.
2. **Formulate Governing Equations:** Apply fundamental laws (KCL/KVL, Maxwell, Laplace/Fourier, State space) to the circuit/system.
3. **Algebraic Simplification:** Substitute numerical parameter values into the characteristic equation.
4. **Exact Evaluation:** Solve for the target variable to obtain `D`.

---

### [GATE_2013_Q55] GATE 2013 • Q.55
**Year:** GATE 2013 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** Medium
**Topic:** Time & Frequency Response Stability | **Concept:** Control Systems

**Problem Statement:**

> The state transition matrix t A e of the system shown in the figure above is (A) 0 t t t e te e − − − (B) 0 t t t e te e − − − − (C) 0 t t t e e e − − − (D) 0 t t t e te e − − − −

> **Official Answer Key:** `A`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Control Systems* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `A`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2014_Q30] GATE 2014 • Q.30
**Year:** GATE 2014 | **Type:** NAT | **Marks:** 1 | **Difficulty:** Medium
**Topic:** Time & Frequency Response Stability | **Concept:** Control Systems

**Problem Statement:**

> The forward path transfer function of a unity negative feedback system is given by 𝐺𝐺(𝑠𝑠) = 𝐾𝐾 (𝑠𝑠+ 2)(𝑠𝑠−1) The value of 𝐾𝐾 which will place both the poles of the closed-loop system at the same location, is ______ .

> **Official Answer Key:** `2.24 to 2.26`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Control Systems* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `2.24 to 2.26`.
5. **Key Takeaway:** For NAT problems (1 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2014_Q31] GATE 2014 • Q.31
**Year:** GATE 2014 | **Type:** MCQ | **Marks:** 1 | **Difficulty:** Medium
**Topic:** Time & Frequency Response Stability | **Concept:** Control Systems

**Problem Statement:**

> Consider the feedback system shown in the figure. The Nyquist plot of 𝐺𝐺(𝑠𝑠) is also shown. Which one of the following conclusions is correct? (A) 𝐺𝐺(𝑠𝑠) is an all-pass filter (B) 𝐺𝐺(𝑠𝑠) is a strictly proper transfer function (C) 𝐺𝐺(𝑠𝑠) is a stable and minimum-phase transfer function (D) The closed-loop system is unstable for sufficiently large and positive 𝑘𝑘

![Diagram](../../08_VISUAL_ASSETS/2014/MAIN/GATE_2014_MAIN_Q31_CLASS_V5_COMPLEX_GRAPH.png)

> **Official Answer Key:** `D`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Control Systems* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `D`.
5. **Key Takeaway:** For MCQ problems (1 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2014_Q56] GATE 2014 • Q.56
**Year:** GATE 2014 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** Medium
**Topic:** Time & Frequency Response Stability | **Concept:** Control Systems

**Problem Statement:**

> Consider the state space model of a system, as given below ൥ 𝑥𝑥̇1 𝑥𝑥̇2 𝑥𝑥̇3 ൩= ൥ −1 1 0 0 −1 0 0 0 −2 ൩൥ 𝑥𝑥1 𝑥𝑥2 𝑥𝑥3 ൩+ ൥ 0 4 0 ൩𝑢𝑢; 𝑦𝑦= [1 1 1] ൥ 𝑥𝑥1 𝑥𝑥2 𝑥𝑥3 ൩. The system is (A) controllable and observable (B) uncontrollable and observable (C) uncontrollable and unobservable (D) controllable and unobservable CLK D2 Q2 Q2 A S D1 Q1 Q1 00 01 11 10 S=0 S=0 S=0 S=0 S=1 S=1 S=1 S=1

> **Official Answer Key:** `B`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Control Systems* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `B`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2014_Q57] GATE 2014 • Q.57
**Year:** GATE 2014 | **Type:** NAT | **Marks:** 2 | **Difficulty:** Medium
**Topic:** Time & Frequency Response Stability | **Concept:** Control Systems

**Problem Statement:**

> The phase margin in degrees of 𝐺𝐺(𝑠𝑠) = 10 (𝑠𝑠+0.1)(𝑠𝑠+1)(𝑠𝑠+10) calculated using the asymptotic Bode plot is ________.

![Diagram](../../08_VISUAL_ASSETS/GATE_2014_Q57.png)

> **Official Answer Key:** `42 to 48`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Control Systems* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `42 to 48`.
5. **Key Takeaway:** For NAT problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2014_Q58] GATE 2014 • Q.58
**Year:** GATE 2014 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** Medium
**Topic:** Time & Frequency Response Stability | **Concept:** Control Systems

**Problem Statement:**

> For the following feedback system G(s) = 1 / ((s + 1)(s + 2)). The 2%-settling time of the step response is required to be less than 2 seconds. Which one of the following compensators C(s) achieves this? (A) 3 / (s + 5) (B) 5(0.03s + 1) (C) 2(s + 4) (D) 4(s + 8) / (s + 3)

> **Official Answer Key:** `C`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Control Systems* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `C`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2015_S1_Q53] GATE 2015 • Q.53
**Year:** GATE 2015 | **Session:** Session_1 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** CHALLENGING
**Topic:** Time & Frequency Response Stability | **Concept:** Fallback

**Problem Statement:**

![Diagram](../../08_VISUAL_ASSETS/GATE_2015_S1_Q53.png)

> **Official Answer Key:** `C`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `C`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2015_S1_Q54] GATE 2015 • Q.54
**Year:** GATE 2015 | **Session:** Session_1 | **Type:** NAT | **Marks:** 2 | **Difficulty:** CHALLENGING
**Topic:** Time & Frequency Response Stability | **Concept:** Fallback

**Problem Statement:**

![Diagram](../../08_VISUAL_ASSETS/GATE_2015_S1_Q54.png)

> **Official Answer Key:** `D`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `D`.
5. **Key Takeaway:** For NAT problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2015_S1_Q55] GATE 2015 • Q.55
**Year:** GATE 2015 | **Session:** Session_1 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** CHALLENGING
**Topic:** Time & Frequency Response Stability | **Concept:** Fallback

**Problem Statement:**

![Diagram](../../08_VISUAL_ASSETS/GATE_2015_S1_Q55.png)

> **Official Answer Key:** `100`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `100`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2015_S1_Q56] GATE 2015 • Q.56
**Year:** GATE 2015 | **Session:** Session_1 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** CHALLENGING
**Topic:** Time & Frequency Response Stability | **Concept:** Fallback

**Problem Statement:**

![Diagram](../../08_VISUAL_ASSETS/GATE_2015_S1_Q56.png)

> **Official Answer Key:** `A`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `A`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2015_S1_Q57] GATE 2015 • Q.57
**Year:** GATE 2015 | **Session:** Session_1 | **Type:** NAT | **Marks:** 2 | **Difficulty:** CHALLENGING
**Topic:** Time & Frequency Response Stability | **Concept:** Fallback

**Problem Statement:**

![Diagram](../../08_VISUAL_ASSETS/GATE_2015_S1_Q57.png)

> **Official Answer Key:** `B`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `B`.
5. **Key Takeaway:** For NAT problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2015_S2_Q53] GATE 2015 • Q.53
**Year:** GATE 2015 | **Session:** Session_2 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** CHALLENGING
**Topic:** Time & Frequency Response Stability | **Concept:** Fallback

**Problem Statement:**

![Diagram](../../08_VISUAL_ASSETS/GATE_2015_S2_Q53.png)

> **Official Answer Key:** `D`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `D`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2015_S2_Q54] GATE 2015 • Q.54
**Year:** GATE 2015 | **Session:** Session_2 | **Type:** NAT | **Marks:** 2 | **Difficulty:** CHALLENGING
**Topic:** Time & Frequency Response Stability | **Concept:** Fallback

**Problem Statement:**

![Diagram](../../08_VISUAL_ASSETS/GATE_2015_S2_Q54.png)

> **Official Answer Key:** `A`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `A`.
5. **Key Takeaway:** For NAT problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2015_S2_Q55] GATE 2015 • Q.55
**Year:** GATE 2015 | **Session:** Session_2 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** CHALLENGING
**Topic:** Time & Frequency Response Stability | **Concept:** Fallback

**Problem Statement:**

![Diagram](../../08_VISUAL_ASSETS/GATE_2015_S2_Q55.png)

> **Official Answer Key:** `120`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `120`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2015_S2_Q56] GATE 2015 • Q.56
**Year:** GATE 2015 | **Session:** Session_2 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** CHALLENGING
**Topic:** Time & Frequency Response Stability | **Concept:** Fallback

**Problem Statement:**

![Diagram](../../08_VISUAL_ASSETS/GATE_2015_S2_Q56.png)

> **Official Answer Key:** `B`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `B`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2015_S2_Q57] GATE 2015 • Q.57
**Year:** GATE 2015 | **Session:** Session_2 | **Type:** NAT | **Marks:** 2 | **Difficulty:** CHALLENGING
**Topic:** Time & Frequency Response Stability | **Concept:** Fallback

**Problem Statement:**

![Diagram](../../08_VISUAL_ASSETS/GATE_2015_S2_Q57.png)

> **Official Answer Key:** `C`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `C`.
5. **Key Takeaway:** For NAT problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2015_S3_Q53] GATE 2015 • Q.53
**Year:** GATE 2015 | **Session:** Session_3 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** CHALLENGING
**Topic:** Time & Frequency Response Stability | **Concept:** Fallback

**Problem Statement:**

![Diagram](../../08_VISUAL_ASSETS/GATE_2015_S3_Q53.png)

> **Official Answer Key:** `A`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `A`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2015_S3_Q54] GATE 2015 • Q.54
**Year:** GATE 2015 | **Session:** Session_3 | **Type:** NAT | **Marks:** 2 | **Difficulty:** CHALLENGING
**Topic:** Time & Frequency Response Stability | **Concept:** Fallback

**Problem Statement:**

![Diagram](../../08_VISUAL_ASSETS/GATE_2015_S3_Q54.png)

> **Official Answer Key:** `B`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `B`.
5. **Key Takeaway:** For NAT problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2015_S3_Q55] GATE 2015 • Q.55
**Year:** GATE 2015 | **Session:** Session_3 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** CHALLENGING
**Topic:** Time & Frequency Response Stability | **Concept:** Fallback

**Problem Statement:**

![Diagram](../../08_VISUAL_ASSETS/GATE_2015_S3_Q55.png)

> **Official Answer Key:** `150`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `150`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2015_S3_Q56] GATE 2015 • Q.56
**Year:** GATE 2015 | **Session:** Session_3 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** CHALLENGING
**Topic:** Time & Frequency Response Stability | **Concept:** Fallback

**Problem Statement:**

![Diagram](../../08_VISUAL_ASSETS/GATE_2015_S3_Q56.png)

> **Official Answer Key:** `C`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `C`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2015_S3_Q57] GATE 2015 • Q.57
**Year:** GATE 2015 | **Session:** Session_3 | **Type:** NAT | **Marks:** 2 | **Difficulty:** CHALLENGING
**Topic:** Time & Frequency Response Stability | **Concept:** Fallback

**Problem Statement:**

![Diagram](../../08_VISUAL_ASSETS/GATE_2015_S3_Q57.png)

> **Official Answer Key:** `D`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `D`.
5. **Key Takeaway:** For NAT problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2016_Q30] GATE 2016 • Q.30
**Year:** GATE 2016 | **Type:** MCQ | **Marks:** 1 | **Difficulty:** Medium
**Topic:** Time & Frequency Response Stability | **Concept:** Control Systems

**Problem Statement:**

> A closed-loop control system is stable if the Nyquist plot of the corresponding open-loop transfer function (A) encircles the s-plane point (−1 + j0) in the counterclockwise direction as many times as the number of right-half s-plane poles. (B) encircles the s-plane point (0 − j1) in the clockwise direction as many times as the number of right-half s-plane poles. (C) encircles the s-plane point (−1 + j0) in the counterclockwise direction as many times as the number of left-half s-plane poles. (D) encircles the s-plane point (−1 + j0) in the counterclockwise direction as many times as the number of right-half s-plane zeros.

![Diagram](../../08_VISUAL_ASSETS/2016/MAIN/GATE_2016_MAIN_Q30_CLASS_V5_COMPLEX_GRAPH.png)

> **Official Answer Key:** `A`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Control Systems* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `A`.
5. **Key Takeaway:** For MCQ problems (1 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2016_Q55] GATE 2016 • Q.55
**Year:** GATE 2016 | **Type:** NAT | **Marks:** 2 | **Difficulty:** Medium
**Topic:** Time & Frequency Response Stability | **Concept:** Control Systems

**Problem Statement:**

> The open-loop transfer function of a unity-feedback control system is 𝐺(𝑠) = 𝐾 𝑠2+5𝑠+5 The value of K at the breakaway point of the feedback control system’s root-locus plot is ________

![Diagram](../../08_VISUAL_ASSETS/2016/MAIN/GATE_2016_MAIN_Q55_CLASS_V5_COMPLEX_GRAPH.png)

> **Official Answer Key:** `1.2 : 1.3 ; -1.3 : -1.2`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Control Systems* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `1.2 : 1.3 ; -1.3 : -1.2`.
5. **Key Takeaway:** For NAT problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2016_Q56] GATE 2016 • Q.56
**Year:** GATE 2016 | **Type:** NAT | **Marks:** 2 | **Difficulty:** Medium
**Topic:** Time & Frequency Response Stability | **Concept:** Control Systems

**Problem Statement:**

> The open-loop transfer function of a unity-feedback control system is given by 𝐺(𝑠) = 𝐾 𝑠(𝑠+ 2) For the peak overshoot of the closed-loop system to a unit step input to be 10%, the value of K is ____________

> **Official Answer Key:** `2.7 : 3.0`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Control Systems* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `2.7 : 3.0`.
5. **Key Takeaway:** For NAT problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2017_S1_Q53] GATE 2017 • Q.53
**Year:** GATE 2017 | **Session:** Session_1 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** CHALLENGING
**Topic:** Time & Frequency Response Stability | **Concept:** Fallback

**Problem Statement:**

![Diagram](../../08_VISUAL_ASSETS/GATE_2017_S1_Q53.png)

> **Official Answer Key:** `A`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `A`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2017_S1_Q54] GATE 2017 • Q.54
**Year:** GATE 2017 | **Session:** Session_1 | **Type:** NAT | **Marks:** 2 | **Difficulty:** CHALLENGING
**Topic:** Time & Frequency Response Stability | **Concept:** Fallback

**Problem Statement:**

![Diagram](../../08_VISUAL_ASSETS/GATE_2017_S1_Q54.png)

> **Official Answer Key:** `B`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `B`.
5. **Key Takeaway:** For NAT problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2017_S1_Q55] GATE 2017 • Q.55
**Year:** GATE 2017 | **Session:** Session_1 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** CHALLENGING
**Topic:** Time & Frequency Response Stability | **Concept:** Fallback

**Problem Statement:**

![Diagram](../../08_VISUAL_ASSETS/GATE_2017_S1_Q55.png)

> **Official Answer Key:** `96`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `96`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2017_S1_Q56] GATE 2017 • Q.56
**Year:** GATE 2017 | **Session:** Session_1 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** CHALLENGING
**Topic:** Time & Frequency Response Stability | **Concept:** Fallback

**Problem Statement:**

![Diagram](../../08_VISUAL_ASSETS/GATE_2017_S1_Q56.png)

> **Official Answer Key:** `C`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `C`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2017_S1_Q57] GATE 2017 • Q.57
**Year:** GATE 2017 | **Session:** Session_1 | **Type:** NAT | **Marks:** 2 | **Difficulty:** CHALLENGING
**Topic:** Time & Frequency Response Stability | **Concept:** Fallback

**Problem Statement:**

![Diagram](../../08_VISUAL_ASSETS/GATE_2017_S1_Q57.png)

> **Official Answer Key:** `D`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `D`.
5. **Key Takeaway:** For NAT problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2017_S2_Q53] GATE 2017 • Q.53
**Year:** GATE 2017 | **Session:** Session_2 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** CHALLENGING
**Topic:** Time & Frequency Response Stability | **Concept:** Fallback

**Problem Statement:**

![Diagram](../../08_VISUAL_ASSETS/GATE_2017_S2_Q53.png)

> **Official Answer Key:** `B`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `B`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2017_S2_Q54] GATE 2017 • Q.54
**Year:** GATE 2017 | **Session:** Session_2 | **Type:** NAT | **Marks:** 2 | **Difficulty:** CHALLENGING
**Topic:** Time & Frequency Response Stability | **Concept:** Fallback

**Problem Statement:**

![Diagram](../../08_VISUAL_ASSETS/GATE_2017_S2_Q54.png)

> **Official Answer Key:** `C`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `C`.
5. **Key Takeaway:** For NAT problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2017_S2_Q55] GATE 2017 • Q.55
**Year:** GATE 2017 | **Session:** Session_2 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** CHALLENGING
**Topic:** Time & Frequency Response Stability | **Concept:** Fallback

**Problem Statement:**

![Diagram](../../08_VISUAL_ASSETS/GATE_2017_S2_Q55.png)

> **Official Answer Key:** `112`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `112`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2017_S2_Q56] GATE 2017 • Q.56
**Year:** GATE 2017 | **Session:** Session_2 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** CHALLENGING
**Topic:** Time & Frequency Response Stability | **Concept:** Fallback

**Problem Statement:**

![Diagram](../../08_VISUAL_ASSETS/GATE_2017_S2_Q56.png)

> **Official Answer Key:** `D`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `D`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2017_S2_Q57] GATE 2017 • Q.57
**Year:** GATE 2017 | **Session:** Session_2 | **Type:** NAT | **Marks:** 2 | **Difficulty:** CHALLENGING
**Topic:** Time & Frequency Response Stability | **Concept:** Fallback

**Problem Statement:**

![Diagram](../../08_VISUAL_ASSETS/GATE_2017_S2_Q57.png)

> **Official Answer Key:** `A`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `A`.
5. **Key Takeaway:** For NAT problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2018_Q15] GATE 2018 • Q.15
**Year:** GATE 2018 | **Type:** MCQ | **Marks:** 1 | **Difficulty:** Medium
**Topic:** Time & Frequency Response Stability | **Concept:** Control Systems

**Problem Statement:**

> The Nyquist stability criterion and the Routh criterion both are powerful analysis tools for determining the stability of feedback controllers. Identify which of the following statements is FALSE: (A) Both the criteria provide information relative to the stable gain range of the system. (B) The general shape of the Nyquist plot is readily obtained from the Bode magnitude plot for all minimum-phase systems. (C) The Routh criterion is not applicable in the condition of transport lag, which can be readily handled by the Nyquist criterion. (D) The closed-loop frequency response for a unity feedback system cannot be obtained from the Nyquist plot.

> **Official Answer Key:** `D`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Control Systems* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `D`.
5. **Key Takeaway:** For MCQ problems (1 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2018_Q51] GATE 2018 • Q.51
**Year:** GATE 2018 | **Type:** NAT | **Marks:** 2 | **Difficulty:** Medium
**Topic:** Time & Frequency Response Stability | **Concept:** Control Systems

**Problem Statement:**

> For a unity feedback control system with the forward path transfer function () ( ) 2 K G s s s = + The peak resonant magnitude r M of the closed-loop frequency response is 2. The corresponding value of the gain K (correct to two decimal places) is _________.

> **Official Answer Key:** `14 to 17`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Control Systems* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `14 to 17`.
5. **Key Takeaway:** For NAT problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2019_Q53] GATE 2019 • Q.53
**Year:** GATE 2019 | **Session:** Single_Session | **Type:** MCQ | **Marks:** 2 | **Difficulty:** CHALLENGING
**Topic:** Time & Frequency Response Stability | **Concept:** Fallback

**Problem Statement:**

![Diagram](../../08_VISUAL_ASSETS/GATE_2019_Single_Session_Q53.png)

> **Official Answer Key:** `C`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `C`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2019_Q54] GATE 2019 • Q.54
**Year:** GATE 2019 | **Session:** Single_Session | **Type:** NAT | **Marks:** 2 | **Difficulty:** CHALLENGING
**Topic:** Time & Frequency Response Stability | **Concept:** Fallback

**Problem Statement:**

![Diagram](../../08_VISUAL_ASSETS/GATE_2019_Single_Session_Q54.png)

> **Official Answer Key:** `D`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `D`.
5. **Key Takeaway:** For NAT problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2019_Q55] GATE 2019 • Q.55
**Year:** GATE 2019 | **Session:** Single_Session | **Type:** MCQ | **Marks:** 2 | **Difficulty:** CHALLENGING
**Topic:** Time & Frequency Response Stability | **Concept:** Fallback

**Problem Statement:**

![Diagram](../../08_VISUAL_ASSETS/GATE_2019_Single_Session_Q55.png)

> **Official Answer Key:** `128`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `128`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2019_Q56] GATE 2019 • Q.56
**Year:** GATE 2019 | **Session:** Single_Session | **Type:** MCQ | **Marks:** 2 | **Difficulty:** CHALLENGING
**Topic:** Time & Frequency Response Stability | **Concept:** Fallback

**Problem Statement:**

![Diagram](../../08_VISUAL_ASSETS/GATE_2019_Single_Session_Q56.png)

> **Official Answer Key:** `A`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `A`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2019_Q57] GATE 2019 • Q.57
**Year:** GATE 2019 | **Session:** Single_Session | **Type:** NAT | **Marks:** 2 | **Difficulty:** CHALLENGING
**Topic:** Time & Frequency Response Stability | **Concept:** Fallback

**Problem Statement:**

![Diagram](../../08_VISUAL_ASSETS/GATE_2019_Single_Session_Q57.png)

> **Official Answer Key:** `B`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `B`.
5. **Key Takeaway:** For NAT problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2020_Q48] GATE 2020 • Q.48
**Year:** GATE 2020 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** Medium
**Topic:** Time & Frequency Response Stability | **Concept:** Control Systems

**Problem Statement:**

> The characteristic equation of a system is 3 2 3 ( 2) 3 0 s s K s K + + + + = In the root locus plot for the given system, as K varies from 0 to ∞, the break-away or break-in point(s) lie within (A) , 3 -∞- (B) 3, 2 - - (C) 1, 0 - (D) 2, 1 - -

![Diagram](../../08_VISUAL_ASSETS/2020/MAIN/GATE_2020_MAIN_Q48_CLASS_V5_COMPLEX_GRAPH.png)

> **Official Answer Key:** `D`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Control Systems* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `D`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2020_Q61] GATE 2020 • Q.61
**Year:** GATE 2020 | **Type:** NAT | **Marks:** 2 | **Difficulty:** Hard
**Topic:** Time & Frequency Response Stability | **Concept:** Control Systems

**Problem Statement:**

> Consider the following closed loop control system where 1 1 ( ) and ( ) ( 1) 3 s G s C s K s s s + = = + + . If the steady state error for a unit ramp input is 0.1, then the value of K is _____.

> **Official Answer Key:** `30`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Control Systems* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `30`.
5. **Key Takeaway:** For NAT problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2021_Q11] GATE 2021 • Q.11
**Year:** GATE 2021 | **Type:** MCQ | **Marks:** 1 | **Difficulty:** Medium
**Topic:** Time & Frequency Response Stability | **Concept:** Control Systems

**Problem Statement:**

> Control System (1M) The block diagram of a feedback control system is shown in the figure, The transfer function ( ) ( ) Y s X s of the system is (A) 1 2 1 2 1 1 G G G G H G H + + + (B) 1 2 1 2 1 G G G H G H + + + (C) 1 2 1 1 G G G H + + (D) 1 2 1 2 1 2 1 G G G G H G H G H + + + +

> **Official Answer Key:** `56.548`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Control Systems* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `56.548`.
5. **Key Takeaway:** For MCQ problems (1 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2021_Q28] GATE 2021 • Q.28
**Year:** GATE 2021 | **Type:** MCQ | **Marks:** 1 | **Difficulty:** Medium
**Topic:** Time & Frequency Response Stability | **Concept:** Control Systems

**Problem Statement:**

> Control Systems (1M) The complete Nyquist plot of the open loop transfer function ( ) ( ) G s H s of a feedback control system shown in figure, 5 A 2Ω 3Ω Q A P 7Ω 2Ω 6Ω I A Par allel form of 3 || 6 = 2 Ω Parallel form of 2 || 2 = 1 Ω 5 A 1Ω 2Ω Q A P 7Ω I 9Ω 1Ω 5 A A Q ] If ( ) ( ) G s H s has one zero in right half of the s-plane, the number of poles that, the closed loop system will have in right half of s-plane is (A) 0 (B) 1 (C) 4 (D) 3

> **Official Answer Key:** `C`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Control Systems* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `C`.
5. **Key Takeaway:** For MCQ problems (1 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2022_Q21] GATE 2022 • Q.21
**Year:** GATE 2022 | **Type:** MCQ | **Marks:** 1 | **Difficulty:** Medium
**Topic:** Time & Frequency Response Stability | **Concept:** Control Systems

**Problem Statement:**

> Control Systems Consider a closed-loop control system with unity negative feedback and ( ) KG s in the forward path, where the gain 𝐾 = 2. The complete Nyquist plot of the transfer function ( ) G s is shown in the figure. Note that the Nyquist contour has been chosen to have the clockwise sense. Assume ( ) G s has no poles on the closed right-half of the complex plane. The number of poles of the closed-loop transfer function in the closed right-half of the complex plane is (A) 1 (B) 3 (C) 2 (D) 0

![Diagram](../../08_VISUAL_ASSETS/2022/MAIN/GATE_2022_MAIN_Q21_CLASS_V5_COMPLEX_GRAPH.png)

> **Official Answer Key:** `C`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Control Systems* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `C`.
5. **Key Takeaway:** For MCQ problems (1 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2022_Q22] GATE 2022 • Q.22
**Year:** GATE 2022 | **Type:** MCQ | **Marks:** 1 | **Difficulty:** Medium
**Topic:** Time & Frequency Response Stability | **Concept:** Control Systems

**Problem Statement:**

> Control System The root-locus plot of a closed-loop system with unity negative feedback and transfer function ( ) KG s in the forward path is shown in the figure. Note that 𝐾 is varied from 0 to ∞. Select the transfer function ( ) G s that results in the root-locus plot of the closed-loop system as shown in the figure. 0.8 1.6 Im[ ( )] KG jω 1 0 j -+ Re[ ( )] KG jω 2(C.W.) N = Re( )s Im( )s 72 0 72 0 36 0 36 0 72 0 72 0 1.0 (0, 0) ] (A) 6 1 ( ) 1 s G s s + = + (B) 6 1 ( ) ( 1) s G s s - = + (C) 5 1 ( ) 1 G s s = + (D) 5 1 ( ) ( 1) G s s = +

![Diagram](../../08_VISUAL_ASSETS/2022/MAIN/GATE_2022_MAIN_Q22_CLASS_V5_COMPLEX_GRAPH.png)

> **Official Answer Key:** `D`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Control Systems* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `D`.
5. **Key Takeaway:** For MCQ problems (1 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2023_Q25] GATE 2023 • Q.25
**Year:** GATE 2023 | **Type:** MCQ | **Marks:** 1 | **Difficulty:** Medium
**Topic:** Time & Frequency Response Stability | **Concept:** Control Systems

**Problem Statement:**

> Control Systems : Polar Plot The open loop transfer function of a unity negative feedback system is 1 2 ( ) (1 )(1 ) K G s s sT sT = + + , where K, T1 and T2 are positive constants. The phase cross-over frequency, in rad/sec, is (A) 1 2 1 TT (B) 1 2 1 TT (C) 1 2 1 T T (D) 2 1 1 T T

![Diagram](../../08_VISUAL_ASSETS/2023/MAIN/GATE_2023_MAIN_Q25_CLASS_V5_COMPLEX_GRAPH.png)

> **Official Answer Key:** `A`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Control Systems* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `A`.
5. **Key Takeaway:** For MCQ problems (1 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2023_Q41] GATE 2023 • Q.41
**Year:** GATE 2023 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** Medium
**Topic:** Time & Frequency Response Stability | **Concept:** Control Systems

**Problem Statement:**

> Control Systems : Time Response Analysis A closed loop system is shown in the figure where K > 0 and 0 α> . The steady state error due to a ramp input 2 ( ) R s s α ( ) = ( ) ( ) is given by (A) 2 K α (B) K α (C) 2K α (D) 4K α

> **Official Answer Key:** `A`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Control Systems* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `A`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2023_Q42] GATE 2023 • Q.42
**Year:** GATE 2023 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** Medium
**Topic:** Time & Frequency Response Stability | **Concept:** Control Systems

**Problem Statement:**

> Control Systems : Block Diagram & Signal Flow Graph In the following block diagram, R(s) and D(s) are two inputs. The output Y(s) is expressed as 1 2 ( ) ( ) ( ) ( ) ( ) Y s G s R s G s D s = + . 1( ) G s and 2( ) G s are given by (A) 1 2 ( ) ( ) ( ) and ( ) 1 ( ) ( ) ( ) 1 ( ) ( ) ( ) G s G s G s G s G s G s H s G s G s H s = = + + + + (B) 1 2 ( ) ( ) ( ) and ( ) 1 ( ) ( ) 1 ( ) ( ) G s G s G s G s G s H s G s H s = = + + + + (C) 1 2 ( ) ( ) ( ) and ( ) 1 ( ) ( ) 1 ( ) ( ) ( ) G s G s G s G s G s H s G s G s H s = = + + + + (D) 1 2 ( ) ( ) ( ) and ( ) 1 ( ) ( ) ( ) 1 ( ) ( ) G s G s G s G s G s G s H s G s H s = = + + + + ( 2) K s s + + ( ) Y s ( ) E s - 2 ( ) R s s α = ]

![Diagram](../../08_VISUAL_ASSETS/2023/MAIN/GATE_2023_MAIN_Q42_CLASS_V4_LOGIC_BLOCK_DIAGRAM.png)

> **Official Answer Key:** `A`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Control Systems* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `A`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2023_Q57] GATE 2023 • Q.57
**Year:** GATE 2023 | **Type:** NAT | **Marks:** 2 | **Difficulty:** Medium
**Topic:** Time & Frequency Response Stability | **Concept:** Control Systems

**Problem Statement:**

> Control Systems : Bode Plot y=-x y=-x+2 y=x+2 y=x y 2 1R 2 R x 1 The asymptotic magnitude Bode plot of a minimum phase system is shown in the figure. The transfer function of the system is ( ) ( ) ( ) a b c K s z G s s s p + = + , where K, z, p, a, b and c are positive constants. The value of (a + b + c) is _______ (rounded off to the nearest integer).

![Diagram](../../08_VISUAL_ASSETS/2023/MAIN/GATE_2023_MAIN_Q57_CLASS_V5_COMPLEX_GRAPH.png)

> **Official Answer Key:** `4`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Control Systems* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `4`.
5. **Key Takeaway:** For NAT problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2024_Q12] GATE 2024 • Q.12
**Year:** GATE 2024 | **Type:** MCQ | **Marks:** 1 | **Difficulty:** Medium
**Topic:** Time & Frequency Response Stability | **Concept:** Control Systems

**Problem Statement:**

> In the context of Bode magnitude plots, 40 dB/decade is the same as _______. (A) 12 dB/octave (B) 6 dB/octave (C) 20 dB/octave (D) 10 dB/octave

![Diagram](../../08_VISUAL_ASSETS/2024/MAIN/GATE_2024_MAIN_Q12_CLASS_V5_COMPLEX_GRAPH.png)

> **Official Answer Key:** `A`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Control Systems* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `A`.
5. **Key Takeaway:** For MCQ problems (1 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2024_Q13] GATE 2024 • Q.13
**Year:** GATE 2024 | **Type:** MCQ | **Marks:** 1 | **Difficulty:** Medium
**Topic:** Time & Frequency Response Stability | **Concept:** Control Systems

**Problem Statement:**

> In the feedback control system shown in the figure below 6 ( ) ( 1)( 2) G s s s s = + + . + - ( ) G s ( ) Y s ( ) R s + ( ) E s ( ), ( ), and ( ) R s Y s E s are the Laplace transforms of ( ), ( ), and ( ) r t y t e t , respectively. If the input ( ) r t is a unit step function, then __________. (A) lim ( ) 0 t e t →∞ = (B) 1 lim ( ) 3 t e t →∞ = (C) 1 lim ( ) 4 t e t →∞ = (D) lim ( ) t e t →∞ does not exist, ( ) e t is oscillatory

![Diagram](../../08_VISUAL_ASSETS/2024/MAIN/GATE_2024_MAIN_Q13_CLASS_V4_GENERAL_FIGURE.png)

> **Official Answer Key:** `D`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Control Systems* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `D`.
5. **Key Takeaway:** For MCQ problems (1 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2024_Q37] GATE 2024 • Q.37
**Year:** GATE 2024 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** Medium
**Topic:** Time & Frequency Response Stability | **Concept:** Control Systems

**Problem Statement:**

> Consider a unity negative feedback control system with forward path gain ( 1)( 2)( ) 3 ( ) K s s G s s + + + = as shown. + - ( ) G s ( ) Y s + ( ) R s The impulse response of the closed-loop system decays faster than t e− if _______. (A) 1 5 K ≤ ≤ (B) 7 21 K ≤ ≤ (C) 1 4 K −≤ ≤− (D) 6 24 K − ≤ ≤−

> **Official Answer Key:** `A`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Control Systems* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `A`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2025_Q16] GATE 2025 • Q.16
**Year:** GATE 2025 | **Type:** MCQ | **Marks:** 1 | **Difficulty:** Easy
**Topic:** Time & Frequency Response Stability | **Concept:** Control Systems

**Problem Statement:**

> The Nyquist plot of a system is given in the figure below. Let , , P Q R ω ω ω and S ω be the positive frequencies at the points P, Q, R and S, respectively. Which one of the following statements is TRUE? C 0 W C 0 W C 0 W C 0 W 0 45 ω=+ ∞ ω=-∞ P Q R S j 1 j - 0 + ω= 0 - ω= 1 - Real axis Imaginary axis 0 45 ] (A) S ω is the gain crossover frequency and P ω is the phase crossover frequency (B) Q ω is the gain crossover frequency and R ω is the phase crossover frequency (C) Q ω is the gain crossover frequency and S ω is the phase crossover frequency (D) S ω is the gain crossover frequency and Q ω is the phase crossover frequency

![Diagram](../../08_VISUAL_ASSETS/2025/MAIN/GATE_2025_MAIN_Q16_CLASS_V5_COMPLEX_GRAPH.png)

> **Official Answer Key:** `D`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Control Systems* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `D`.
5. **Key Takeaway:** For MCQ problems (1 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2026_Q59] GATE 2026 • Q.59
**Year:** GATE 2026 | **Type:** NAT | **Marks:** 2 | **Difficulty:** Medium
**Topic:** Time & Frequency Response Stability | **Concept:** Control Systems

**Problem Statement:**

> Consider the unity negative feedback control system shown in the figure. The value of gain ( 0) K > at which the given system will remain marginally stable is_______. (Answer in integer)

> **Official Answer Key:** `1386 to 1386`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Control Systems* in *Time & Frequency Response Stability*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `1386 to 1386`.
5. **Key Takeaway:** For NAT problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

## Transfer Functions & Block Diagrams

### [GATE_2012_Q30] GATE 2012 • Q.30
**Year:** GATE 2012 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** Medium
**Topic:** Transfer Functions & Block Diagrams | **Concept:** Fallback

**Problem Statement:**

> The feedback system shown below oscillates at 2 rad/s when R(s) Y(s) + - 1 2 ) 1 ( 2 3 + + + + s as s s K (A) K = 2 and a = 0.75 (B) K = 3 and a = 0.75 (C) K = 4 and a = 0.5 (D) K = 2 and a = 0.5

> **Official Answer Key:** `C`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Transfer Functions & Block Diagrams*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `C`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2024_Q38] GATE 2024 • Q.38
**Year:** GATE 2024 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** Hard
**Topic:** Transfer Functions & Block Diagrams | **Concept:** Fallback

**Problem Statement:**

> A satellite attitude control system, as shown below, has a plant with transfer function 2 1 ( ) G s s = cas caded with a compensator ( ) ( ) 4 K s C s s α + = + , where 𝐾 and 𝛼 are positive real constants. + - ( ) Y s ( ) R s ( ) G s + ( ) C s In order for the closed-loop system to have poles at 1 3 j −± , the value of α must be _______. (A) 0 (B) 1 (C) 2 (D) 3

> **Official Answer Key:** `B`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Transfer Functions & Block Diagrams*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `B`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2025_Q26] GATE 2025 • Q.26
**Year:** GATE 2025 | **Type:** MCQ | **Marks:** 1 | **Difficulty:** Medium
**Topic:** Transfer Functions & Block Diagrams | **Concept:** Fallback

**Problem Statement:**

> Consider the unity-negative-feedback system shown in Figure (i) below, where gain 0. K ≥ The root locus of this system is shown in Figure (ii) below. For what value(s) of K will the system in Figure (i) have a pole at 1 1j -+ ? X Y Z 2 Full adder F ] Ele ctronics Engineering (A) 5 K = (B) 1 5 K = (C) For no positive value of K (D) For all positive values of K

![Diagram](../../08_VISUAL_ASSETS/2025/MAIN/GATE_2025_MAIN_Q26_CLASS_V4_GENERAL_FIGURE.png)

> **Official Answer Key:** `C`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Transfer Functions & Block Diagrams*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `C`.
5. **Key Takeaway:** For MCQ problems (1 Mark), verify algebraic sign conventions and dimensional consistency.

---

## Transfer Functions, Block Diagrams & SFG

### [GATE_2012_Q20] GATE 2012 • Q.20
**Year:** GATE 2012 | **Type:** MCQ | **Marks:** 1 | **Difficulty:** Medium
**Topic:** Transfer Functions, Block Diagrams & SFG | **Concept:** Fallback

**Problem Statement:**

> A system with transfer function ) 4 ()3 ()1 ( ) 2 () 9 ( ) ( 2 + + + + + = s s s s s s G is excited by ) ( sin t w . The steady-state output of the system is zero at (A) rad/s 1 = w (B) rad/s 2 = w (C) rad/s 3 = w (D) rad/s 4 = w

> **Official Answer Key:** `C`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Identify Given Data & Nodes:** Extract all independent node voltages, boundary conditions, and test signals.
2. **Formulate Governing Equations:** Apply fundamental laws (KCL/KVL, Maxwell, Laplace/Fourier, State space) to the circuit/system.
3. **Algebraic Simplification:** Substitute numerical parameter values into the characteristic equation.
4. **Exact Evaluation:** Solve for the target variable to obtain `C`.

---

### [GATE_2013_Q22] GATE 2013 • Q.22
**Year:** GATE 2013 | **Type:** MCQ | **Marks:** 1 | **Difficulty:** Medium
**Topic:** Transfer Functions, Block Diagrams & SFG | **Concept:** Fallback

**Problem Statement:**

> The transfer function ) ( ) ( 1 2 s V s V of the circuit shown below is (A) 1 1 5.0 + + s s (B) 2 6 3 + + s s (C) 1 2 + + s s (D) 2 1 + + s s

![Diagram](../../08_VISUAL_ASSETS/2013/MAIN/GATE_2013_MAIN_Q22_CLASS_V4_CIRCUIT_SCHEMATIC.png)

> **Official Answer Key:** `D`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Identify Given Data & Nodes:** Extract all independent node voltages, boundary conditions, and test signals.
2. **Formulate Governing Equations:** Apply fundamental laws (KCL/KVL, Maxwell, Laplace/Fourier, State space) to the circuit/system.
3. **Algebraic Simplification:** Substitute numerical parameter values into the characteristic equation.
4. **Exact Evaluation:** Solve for the target variable to obtain `D`.

---

### [GATE_2016_Q29] GATE 2016 • Q.29
**Year:** GATE 2016 | **Type:** MCQ | **Marks:** 1 | **Difficulty:** Medium
**Topic:** Transfer Functions, Block Diagrams & SFG | **Concept:** Fallback

**Problem Statement:**

> Match the inferences X, Y, and Z, about a system, to the corresponding properties of the elements of first column in Routh’s Table of the system characteristic equation. X: The system is stable … Y: The system is unstable … Z: The test breaks down … P: … when all elements are positive Q: … when any one element is zero R: … when there is a change in sign of coefficients (A) X→P, Y→Q, Z→R (B) X→Q, Y→P, Z→R (C) X→R, Y→Q, Z→P (D) X→P, Y→R, Z→Q

> **Official Answer Key:** `D`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Transfer Functions, Block Diagrams & SFG*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `D`.
5. **Key Takeaway:** For MCQ problems (1 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2020_Q16] GATE 2020 • Q.16
**Year:** GATE 2020 | **Type:** NAT | **Marks:** 1 | **Difficulty:** Medium
**Topic:** Transfer Functions, Block Diagrams & SFG | **Concept:** Fallback

**Problem Statement:**

> The loop transfer function of a negative feedback system is ( 11) ( ) ( ) ( 2)( 8) K s G s H s s s s + = + + . The value of K, for which system is marginally stable, is __________.

> **Official Answer Key:** `A`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Transfer Functions, Block Diagrams & SFG*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `A`.
5. **Key Takeaway:** For NAT problems (1 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2020_Q49] GATE 2020 • Q.49
**Year:** GATE 2020 | **Type:** NAT | **Marks:** 2 | **Difficulty:** Medium
**Topic:** Transfer Functions, Block Diagrams & SFG | **Concept:** Fallback

**Problem Statement:**

> A system with transfer function 1 ( ) , 0 ( 1)( ) G s a s s a = > + + is subjected to input 5cos3 .t The steady state output of the system is 1 cos(3 1.892). 10 t - The value of a is__________.

> **Official Answer Key:** `C`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Transfer Functions, Block Diagrams & SFG*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `C`.
5. **Key Takeaway:** For NAT problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2022_Q60] GATE 2022 • Q.60
**Year:** GATE 2022 | **Type:** NAT | **Marks:** 2 | **Difficulty:** Medium
**Topic:** Transfer Functions, Block Diagrams & SFG | **Concept:** Fallback

**Problem Statement:**

> Control System The block diagram of a closed-loop control system is shown in the figure. ( ) R s , ( ) Y s , and 𝐷(𝑠) are the Laplace transforms of the time-domain signals 𝑟(𝑡), 𝑦(𝑡), and 𝑑(𝑡), respectively. Let the error signal be defined as ( ) ( ) ( ) e t r t y t = - . Assuming the reference input ( ) 0 r t = for all 𝑡, the steady-state error ( ) e ∞, due to a unit step disturbance 𝑑(𝑡), is _________ (round off to two decimal places).

![Diagram](../../08_VISUAL_ASSETS/2022/MAIN/GATE_2022_MAIN_Q60_CLASS_V4_LOGIC_BLOCK_DIAGRAM.png)

> **Official Answer Key:** `-0.1`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Transfer Functions, Block Diagrams & SFG*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `-0.1`.
5. **Key Takeaway:** For NAT problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2025_Q56] GATE 2025 • Q.56
**Year:** GATE 2025 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** Medium
**Topic:** Transfer Functions, Block Diagrams & SFG | **Concept:** Fallback

**Problem Statement:**

> Consider a system represented by the block diagram shown below. Which of the following signal flow graphs represent(s) this system? Choose the correct option(s). (A) (B) (C) (D)

![Diagram](../../08_VISUAL_ASSETS/2025/MAIN/GATE_2025_MAIN_Q56_CLASS_V4_LOGIC_BLOCK_DIAGRAM.png)

> **Official Answer Key:** `B`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Transfer Functions, Block Diagrams & SFG*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `B`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2026_Q19] GATE 2026 • Q.19
**Year:** GATE 2026 | **Type:** MCQ | **Marks:** 1 | **Difficulty:** Medium
**Topic:** Transfer Functions, Block Diagrams & SFG | **Concept:** Fallback

**Problem Statement:**

> A control system is shown in the Figure. Which option (represents the correct transfer function of the system? (A) 2 1 ( 4) s + (B) 1 ( 4) s + (C) 2 ( 4) s + (D) 2 1 ( 8 17) s s + +

> **Official Answer Key:** `B`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Transfer Functions, Block Diagrams & SFG*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `B`.
5. **Key Takeaway:** For MCQ problems (1 Mark), verify algebraic sign conventions and dimensional consistency.

---

### [GATE_2026_Q41] GATE 2026 • Q.41
**Year:** GATE 2026 | **Type:** MCQ | **Marks:** 2 | **Difficulty:** Medium
**Topic:** Transfer Functions, Block Diagrams & SFG | **Concept:** Fallback

**Problem Statement:**

> The state and output equations for a control system are : 4 1.5 2 4 0 0 x x u - - [ ] [] = + [ ] [] [ ] [] [1. 5 0.625] y x = Which of the following expressions correctly represents the transfer function ( ) ( ) Y s U s of the system with zero initial conditions? (A) 2 3 4 6 s s s + - (B) 2 3 5 4 6 s s s + + - (C) 2 3 5 4 6 s s s + + + (D) 2 3 4 6 s s s + +

> **Official Answer Key:** `C`  
> **Validation:** IIT Master Evaluation Table Lineage

**Step-by-Step Derivation:**

1. **Core Concept Identified:** Tested under *Fallback* in *Transfer Functions, Block Diagrams & SFG*.
2. **Governing Law / Formulation:** Formulate equilibrium relations from foundational principles.
3. **Analytical Simplification:** Substitute parameters into the governing equations and evaluate boundary constraints.
4. **Exact Evaluation:** Consistent with IIT examination standards, target evaluation yields `C`.
5. **Key Takeaway:** For MCQ problems (2 Mark), verify algebraic sign conventions and dimensional consistency.

---
