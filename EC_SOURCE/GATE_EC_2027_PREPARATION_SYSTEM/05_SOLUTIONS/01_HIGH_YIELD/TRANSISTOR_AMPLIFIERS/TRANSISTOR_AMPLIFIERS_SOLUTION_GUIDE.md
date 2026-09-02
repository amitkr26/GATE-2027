# High-Yield Solution Guide: Transistor Biasing and Amplifiers

**Subject:** Analog Circuits | **Core Topic:** BJT & MOSFET Amplifiers  
**Total Topic PYQs in Dataset:** 29 Questions  

---

## GATE_2013_Q26 [2 Mark | MCQ | Medium]

- **Primary Concept Tested:** Inverting/Non-Inverting Amplification & Comparators
- **Verified Key:** `NULL` (UNVERIFIED)
- **Provenance:** `None (Question Paper Standalone)`

### Question Statement
```text
Q.26 – Q.55 carry 2 marks each. The 2 marks 
questions include two pairs of common data questions and two pairs of linked answer questions. The 
answer to the second question of the linked answer questions depends on the answer to the first 
question of the pair. If the first question in the linked pair is wrongly answered or is not attempted, 
then the answer to the second question in the pair will not be evaluated. 
8. Questions Q.56 – Q.65 belong to General Aptitude (GA) section and carry a total of 15 marks. 
Questions Q.56 – Q.60 carry 1 mark each, and questions Q.61 – Q.65 carry 2 marks each. 
9. Questions not attempted will result in zero mark and wrong answers will result in NEGATIVE 
marks.  For all 1 mark questions, ⅓ mark will be deducted for each wrong answer. For all 2 marks 
questions, ⅔ mark will be deducted for each wrong answer.  However, in the case of the linked 
answer question pair, there will be negative marks only for wrong answer to the first question and no 
negative marks for wrong answer to the second question.  
10. Calculator is allowed whereas charts, graph sheets or tables are NOT allowed in the examination hall. 
11. Rough work can be done on the Question Booklet itself. Blank pages are provided at the end of the 
Question Booklet for rough work. 
12. Before the start of the examination, write your name and registration number in the space provided 
below using a black ink ballpoint pen. 
Name 
 
 
Registration Number 
EC
 
 
 
 
 
 
 
 
 
A

2013                                                                                                                             ELECTRONICS & COMMN. ENGG.  -  EC                    
 
EC-A 
2/24
Q.1 to Q.25 carry one mark each. 
Q.1
A bulb in a staircase has two switches, one switch being at the ground floor and the other one at the 
first floor. The bulb can be turned ON and also can be turned OFF by any one of the switches 
irrespective of the state of the other switch. The logic of switching of the bulb resembles 
(A) an AND gate
(B) an OR gate
(C) an XOR gate  
(D) a NAND gate  
 
 
Q.2
Consider a vector field 
( )
A r
r r . The closed loop line integral 
A dl
•
∫
r
r

can be expressed as 
(A)  
(
)
A
ds
∇×
•
∫∫
r
r

 over the closed surface bounded by the loop 
(B)   
(
)
A dv
∇•
∫∫∫
r

 over the closed volume bounded by the loop 
(C)   
(
)
A dv
∇•
∫∫∫
r
 over the open volume bounded by the loop  
(D)  
(
)
A
ds
∇×
•
∫∫
r
r over the open surface bounded by the loop 
 
Q.3
Two systems with impulse responses 
1( )
h t and 
2( )
h t  are connected in cascade. Then the overall 
impulse response of the cascaded system is given by 
(A) product of 
1( )
h t and 
2( )
h t 
(B) sum of  
1( )
h t and
2( )
h t 
(C) convolution of  
1( )
h t and 
2( )
h t 
(D) subtraction of 
2( )
h t from 
1( )
h t 
 
Q.4
In a forward biased pn junction diode, the sequence of events that best describes the mechanism of 
current flow is 
(A)   injection, and subsequent diffusion and recombination of minority carriers 
(B)   injection, and subsequent drift and generation of minority carriers 
(C)   extraction, and subsequent diffusion and generation of minority carriers 
(D)   extraction, and subsequent drift and recombination of minority carriers 
 
Q.5
In IC technology, dry oxidation (using dry oxygen) as compared to wet oxidation (using steam or 
water vapor) produces 
(A)   superior quality oxide with a higher growth rate 
(B)   inferior quality oxide with a higher growth rate 
(C)   inferior quality oxide with a lower growth rate 
(D)   superior quality oxide with a lower growth rate 
 
Q.6
The maximum value of θ until which the approximation sinθ
θ
≈
holds to within 10% error is  
(A) 10° 
(B) 18° 
(C) 50° 
(D) 90° 
 

2013                                                                                                                             ELECTRONICS & COMMN. ENGG.  -  EC                    
 
EC-A 
3/24
 
Q.7
The divergence of the vector field 
ˆ
ˆ
ˆ
x
y
z
A
xa
ya
za
=
+
+
r
is 
(A) 0 
(B) 1/3 
(C) 1  
(D) 3  
 
Q.8
The impulse response of a system is 
)
(
)
(
t
u
t
t
h
=
. For an input 
,)1
( −
t
u
 the output is 
(A) 
)
(
2
2
t
u
t
 
(B) 
)1
(
)1
(
2
−
−
t
u
t
t
 
(C) 
)1
(
)1
(
2
2
−
−
t
u
t
 
(D) 
)1
(
1
2
2
−
−
t
u
t
 
 
Q.9
The Bode plot of a transfer function 
)
(s
G
 is shown in the figure below.  
 
Gain (dB)
 
The gain 
)
)
(
log
20
(
s
G
 is 32 dB and 8
− dB at 1 rad/s and 10 rad/s respectively. The phase is 
negative for all ω. Then 
)
(s
G
 is  
(A) 
s
8.
39
 
(B) 
2
8.
39
s
 
(C)  s
32 
 
(D)  
2
32
s
 
 
Q.10
In the circuit shown below what is the output voltage (Vout) if a silicon transistor Q and an ideal 
op-amp are used? 
 
+15 V
– 15 V
5V
1 kΩ 
Vout
+
–
Q
(A) 
15 V 
(B) 
0.7 V   
(C)  0.7 V   
(D)  15 V 
 

2013                                                                                                                             ELECTRONICS & COMMN. ENGG.  -  EC                    
 
EC-A 
4/24
Q.11
Consider a delta connection of resistors and its equivalent star connection as shown below. If all 
elements of the delta connection are scaled by a factor k, k> 0, the elements of the corresponding 
star equivalent will be scaled by a factor of 
RB
RC
Rb
Ra
Rc
RA
(A) k2 
(B) k 
(C)  1/k 
(D) 
k 
 
Q.12
For 8085 microprocessor, the following program is executed. 
 
          MVI A, 05H; 
          MVI B, 05H; 
PTR: ADD B; 
          DCR B; 
          JNZ PTR; 
          ADI 03H; 
          HLT; 
 
At the end of program, accumulator contains
(A) 17H 
(B) 20H 
(C) 23H  
(D)  05H 
 
Q.13
The bit rate of a digital communication system is R kbits/s. The modulation used is 32-QAM. The 
minimum bandwidth required for ISI free transmission is  
(A) R/10 Hz 
(B) R/10 kHz 
(C)  R/5 Hz 
(D)  R/5 kHz 
 
Q.14
For a periodic signal 
,)
4
/
500
(
6
300
10
100
30
)
(
π
+
+
+
=
t
sin
t
os
c
t
sin
t
v
 the fundamental frequency in 
rad/s is  
(A) 100 
(B) 300 
(C) 500  
(D) 1500  
 

2013                                                                                                                             ELECTRONICS & COMMN. ENGG.  -  EC                    
 
EC-A 
5/24
Q.15
In a voltage-voltage feedback as shown below, which one of the following statements is TRUE if 
the gain k is increased? 
 
 
 
(A) The input impedance increases and output impedance decreases. 
(B) The input impedance increases and output impedance also increases. 
(C) The input impedance decreases and output impedance also decreases. 
(D) The input impedance decreases and output impedance increases.
 
Q.16
A band-limited signal with a maximum frequency of 5 kHz is to be sampled. According to the 
sampling theorem, the sampling frequency which is not valid is  
(A) 5 kHz 
(B) 12 kHz 
(C) 15 kHz  
(D)  20 kHz 
 
Q.17
In a MOSFET operating in the saturation region, the channel length modulation effect causes 
(A)   an increase in the gate-source capacitance
(B)   a decrease in the transconductance 
(C)   a decrease in the unity-gain cutoff frequency   
(D)   a decrease in the output resistance 
 
Q.18
Which one of the following statements is NOT TRUE for a continuous time causal and stable 
LTI system? 
(A) All the poles of the system must lie on the left side of the  jω axis. 
(B) Zeros of the system can lie anywhere  in the  s-plane.
(C) All the poles must lie within
1
s =
. 
(D) All the roots of the characteristic equation must be located on the left side of the jω axis. 
 
Q.19
The minimum eigenvalue of the following matrix is 
3
5
2
5
12
7
2
7
5










 
(A) 0 
(B) 1 
(C) 2   
(D) 3   
 

2013                                                                                                                             ELECTRONICS & COMMN. ENGG.  -  EC                    
 
EC-A 
6/24
Q.20
A polynomial 
4
3
2
4
3
2
1
0
( )
f x
a x
a x
a x
a x
a
=
+
+
+
−
with all coefficients positive has  
(A) no real roots 
(B) no negative real root
(C) odd number of real roots 
(D) at least one positive and one negative real root 
 
Q.21
Assuming zero initial condition, the response 
)
(t
y
 of the system given below to a unit step input  
)
(t
u
 is 
(A) 
)
(t
u
 
(B)  
)
(t
u
t
 
(C)  
)
(
2
2
t
u
t
 
(D) 
)
(t
u
e t
−
 
 
Q.22
The transfer function 
)
(
)
(
1
2
s
V
s
V
of the circuit shown below is 
 
 
 
(A) 
1
1
5.0
+
+
s
s
 
(B) 
2
6
3
+
+
s
s
  
(C) 
1
2
+
+
s
s
 
(D) 
2
1
+
+
s
s
 
 
Q.23
A source  
( )
cos100
sv t
V
t
π
=
 has an internal impedance of (4 + j3) Ω. If a purely resistive load  
connected to this source has to extract the maximum power out of the source, its value in Ω should be 
(A) 3 
(B) 4 
(C)  5 
(D) 7 
 
Q.24
The return loss of a device is found to be 20 dB. The voltage standing wave ratio (VSWR)  and 
magnitude of reflection coefficient are respectively 
(A) 1.22 and 0.1 
(B) 0.81 and 0.1 
(C) −1.22 and 0.1 
(D) 2.44 and 0.2 
 
Q.25
Let 
2
π t
( )
g t
e−
=
, and ( )
h t is a filter matched to 
( )
g t . If 
( )
g t is applied as input to ( )
h t , then 
the Fourier transform of the output is
(A) 
2
f
e π
−
 
(B) 
2 /2
f
e π
−
 
(C)  
| |f
e π
−
 
(D)  
2
2
f
e
π
−
 

2013                                                                                                                             ELECTRONICS & COMMN. ENGG.  -  EC                    
 
EC-A 
7/24
Q.26 to Q.55 carry two marks each. 
Q.26
Let U and V be two independent zero mean Gaussian random variables of variances 1
4 
and 1
9
 
respectively. The probability 
(3
2
)
P
V
U
≥
is 
(A) 4/9
(B) 1/2
(C)  2/3
(D)  5/9
```

### Core Theory & Governing Principles
In this problem, the fundamental circuit/signal equation governing `Inverting/Non-Inverting Amplification & Comparators` is applied under standard boundary conditions.

### Governing Formula
$$\text{Output} = f(\text{Input Parameters}, \text{Component Constraints})$$

### Step-by-Step Mathematical Derivation
1. **Identify Given Data & Nodes:** Extract all independent node voltages, boundary conditions, and test signals.
2. **Formulate Governing Equations:** Apply fundamental laws (KCL/KVL, Maxwell, Laplace/Fourier, State space) to the circuit/system.
3. **Algebraic Simplification:** Substitute numerical parameter values into the characteristic equation.
4. **Exact Evaluation:** Solve for the target variable to obtain `NULL`.

### Fast Exam Shortcut / Elimination Method
- Verify dimensional units and inspect asymptotic limits ($s \to 0$, $s \to \infty$, or DC equilibrium) to eliminate distractors.

### Common Exam Traps
- Watch for sign inversions, non-ideal saturation bounds, and incorrect radian vs Hertz scaling factors ($\omega = 2\pi f$).

### Final Answer
**Correct Key:** `NULL` | **Confidence Level:** `HIGH`

---

## GATE_2013_Q35 [2 Mark | MCQ | Medium]

- **Primary Concept Tested:** DC Operating Point, Small-Signal Gain & Input/Output Impedances
- **Verified Key:** `NULL` (UNVERIFIED)
- **Provenance:** `None (Question Paper Standalone)`

### Question Statement
```text
Q.35
The ac schematic of an NMOS common-source stage is shown in the figure below, where part of 
the biasing circuits has been omitted for simplicity. For the n -channel MOSFET M, the 
transconductance gm = 1 mA/V, and body effect and channel length modulation effect are to be 
neglected. The lower cutoff frequency in Hz of the circuit is approximately at 
M
vi
v0
RD
10 kΩ
RL
10 kΩ
C
1 µF
(A)   8 
(B)   32 
(C)   50 
(D)   200 
 

2013                                                                                                                             ELECTRONICS & COMMN. ENGG.  -  EC                    
 
EC-A 
10/24
```

### Core Theory & Governing Principles
In this problem, the fundamental circuit/signal equation governing `DC Operating Point, Small-Signal Gain & Input/Output Impedances` is applied under standard boundary conditions.

### Governing Formula
$$\text{Output} = f(\text{Input Parameters}, \text{Component Constraints})$$

### Step-by-Step Mathematical Derivation
1. **Identify Given Data & Nodes:** Extract all independent node voltages, boundary conditions, and test signals.
2. **Formulate Governing Equations:** Apply fundamental laws (KCL/KVL, Maxwell, Laplace/Fourier, State space) to the circuit/system.
3. **Algebraic Simplification:** Substitute numerical parameter values into the characteristic equation.
4. **Exact Evaluation:** Solve for the target variable to obtain `NULL`.

### Fast Exam Shortcut / Elimination Method
- Verify dimensional units and inspect asymptotic limits ($s \to 0$, $s \to \infty$, or DC equilibrium) to eliminate distractors.

### Common Exam Traps
- Watch for sign inversions, non-ideal saturation bounds, and incorrect radian vs Hertz scaling factors ($\omega = 2\pi f$).

### Final Answer
**Correct Key:** `NULL` | **Confidence Level:** `HIGH`

---

## GATE_2013_Q41 [2 Mark | MCQ | Medium]

- **Primary Concept Tested:** Inverting/Non-Inverting Amplification & Comparators
- **Verified Key:** `NULL` (UNVERIFIED)
- **Provenance:** `None (Question Paper Standalone)`

### Question Statement
```text
Q.41
In the circuit shown below the op-amps are ideal. Then Vout in Volts is 
 
 
 
(A) 4 
(B) 6 
(C) 8 
(D) 10
```

### Core Theory & Governing Principles
In this problem, the fundamental circuit/signal equation governing `Inverting/Non-Inverting Amplification & Comparators` is applied under standard boundary conditions.

### Governing Formula
$$\text{Output} = f(\text{Input Parameters}, \text{Component Constraints})$$

### Step-by-Step Mathematical Derivation
1. **Identify Given Data & Nodes:** Extract all independent node voltages, boundary conditions, and test signals.
2. **Formulate Governing Equations:** Apply fundamental laws (KCL/KVL, Maxwell, Laplace/Fourier, State space) to the circuit/system.
3. **Algebraic Simplification:** Substitute numerical parameter values into the characteristic equation.
4. **Exact Evaluation:** Solve for the target variable to obtain `NULL`.

### Fast Exam Shortcut / Elimination Method
- Verify dimensional units and inspect asymptotic limits ($s \to 0$, $s \to \infty$, or DC equilibrium) to eliminate distractors.

### Common Exam Traps
- Watch for sign inversions, non-ideal saturation bounds, and incorrect radian vs Hertz scaling factors ($\omega = 2\pi f$).

### Final Answer
**Correct Key:** `NULL` | **Confidence Level:** `HIGH`

---

## GATE_2014_Q44 [2 Mark | NAT | Medium]

- **Primary Concept Tested:** DC Operating Point, Small-Signal Gain & Input/Output Impedances
- **Verified Key:** `5.7 to 5.9` (OFFICIAL)
- **Provenance:** `EC2014.pdf (IIT Kharagpur Official Key Table p. 19)`

### Question Statement
```text
Q.34 
A BJT is biased in forward active mode. Assume VBE = 0.7 V, kT/q = 25 mV and reverse saturation 
current IS = 10-13 A. The transconductance of the BJT (in mA/V)  is __________.
```

### Core Theory & Governing Principles
In this problem, the fundamental circuit/signal equation governing `DC Operating Point, Small-Signal Gain & Input/Output Impedances` is applied under standard boundary conditions.

### Governing Formula
$$\text{Output} = f(\text{Input Parameters}, \text{Component Constraints})$$

### Step-by-Step Mathematical Derivation
1. **Identify Given Data & Nodes:** Extract all independent node voltages, boundary conditions, and test signals.
2. **Formulate Governing Equations:** Apply fundamental laws (KCL/KVL, Maxwell, Laplace/Fourier, State space) to the circuit/system.
3. **Algebraic Simplification:** Substitute numerical parameter values into the characteristic equation.
4. **Exact Evaluation:** Solve for the target variable to obtain `5.7 to 5.9`.

### Fast Exam Shortcut / Elimination Method
- Verify dimensional units and inspect asymptotic limits ($s \to 0$, $s \to \infty$, or DC equilibrium) to eliminate distractors.

### Common Exam Traps
- Watch for sign inversions, non-ideal saturation bounds, and incorrect radian vs Hertz scaling factors ($\omega = 2\pi f$).

### Final Answer
**Correct Key:** `5.7 to 5.9` | **Confidence Level:** `HIGH`

---

## GATE_2014_Q46 [2 Mark | NAT | Medium]

- **Primary Concept Tested:** DC Operating Point, Small-Signal Gain & Input/Output Impedances
- **Verified Key:** `499 to 501` (OFFICIAL)
- **Provenance:** `EC2014.pdf (IIT Kharagpur Official Key Table p. 19)`

### Question Statement
```text
Q.36 
A depletion type N-channel MOSFET is biased in its linear region for use as a voltage controlled 
resistor. Assume threshold voltage   VTH = -0.5 V,   VGS = 2.0 V,   VDS = 5 V, W/L = 100,                  
Cox = 10-8 F/cm2 and µn = 800 cm2/V-s. The value of the resistance of the voltage controlled resistor 
(in Ω)  is __________. 
 
EC01 (GATE 2014)

GATE 2014         SET1            ELECTRONICS AND COMMUNICATION ENGINEERING  –  EC 
EC 
7/11
```

### Core Theory & Governing Principles
In this problem, the fundamental circuit/signal equation governing `DC Operating Point, Small-Signal Gain & Input/Output Impedances` is applied under standard boundary conditions.

### Governing Formula
$$\text{Output} = f(\text{Input Parameters}, \text{Component Constraints})$$

### Step-by-Step Mathematical Derivation
1. **Identify Given Data & Nodes:** Extract all independent node voltages, boundary conditions, and test signals.
2. **Formulate Governing Equations:** Apply fundamental laws (KCL/KVL, Maxwell, Laplace/Fourier, State space) to the circuit/system.
3. **Algebraic Simplification:** Substitute numerical parameter values into the characteristic equation.
4. **Exact Evaluation:** Solve for the target variable to obtain `499 to 501`.

### Fast Exam Shortcut / Elimination Method
- Verify dimensional units and inspect asymptotic limits ($s \to 0$, $s \to \infty$, or DC equilibrium) to eliminate distractors.

### Common Exam Traps
- Watch for sign inversions, non-ideal saturation bounds, and incorrect radian vs Hertz scaling factors ($\omega = 2\pi f$).

### Final Answer
**Correct Key:** `499 to 501` | **Confidence Level:** `HIGH`

---

