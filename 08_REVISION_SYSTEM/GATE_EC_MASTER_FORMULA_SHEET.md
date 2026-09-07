# GATE EC 2027 Master Formula Sheet & High-Yield Concept Handbook

**Target Examination:** GATE Electronics & Communication Engineering 2027  
**Coverage:** Complete 10-Subject Formula Reference, Standard Shortcuts, and Trap Warnings  

---

## 1. Engineering Mathematics

### Linear Algebra
- **Eigenvalues & Trace/Det:**
  $$\sum \lambda_i = \text{Trace}(A) = \sum a_{ii}, \quad \prod \lambda_i = \det(A)$$
- **Cayley-Hamilton Theorem:** Every square matrix satisfies its own characteristic equation: $P(A) = 0$.
- **Properties of Special Matrices:**
  - *Symmetric / Hermitian:* All eigenvalues are strictly real; eigenvectors corresponding to distinct eigenvalues are orthogonal.
  - *Skew-Symmetric:* Eigenvalues are either 0 or purely imaginary.
  - *Orthogonal / Unitary:* $|\det(A)| = 1$; eigenvalues have unit magnitude $|\lambda| = 1$.

### Calculus & Vector Calculus
- **Taylor Series Expansion:**
  $$f(x) = f(a) + f'(a)(x-a) + \frac{f''(a)}{2!}(x-a)^2 + \dots$$
- **Vector Theorems:**
  - *Green's Theorem:* $\oint_C (P dx + Q dy) = \iint_R \left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right) dx dy$
  - *Stokes' Theorem:* $\oint_C \vec{A} \cdot d\vec{l} = \iint_S (\nabla \times \vec{A}) \cdot d\vec{s}$
  - *Divergence Theorem:* $\oiint_S \vec{A} \cdot d\vec{s} = \iiint_V (\nabla \cdot \vec{A}) dv$

---

## 2. Networks & Circuit Theory

### Fundamental Laws & Equivalents
- **Maximum Power Transfer Theorem:**
  - DC: $R_L = R_{th} \implies P_{max} = \frac{V_{th}^2}{4 R_{th}}$
  - AC (Complex Load): $Z_L = Z_{th}^* \implies P_{max} = \frac{|V_{th}|^2}{4 R_{th}}$
  - AC (Pure Resistive Load): $R_L = |Z_{th}| = \sqrt{R_{th}^2 + X_{th}^2}$

### First-Order Transients (RC / RL)
- **Standard Step Response Formula:**
  $$x(t) = x(\infty) + [x(0^+) - x(\infty)] e^{-t/\tau}$$
  $$\tau_{RC} = R_{eq} C, \quad \tau_{RL} = \frac{L}{R_{eq}}$$

### Resonant Circuits (Series & Parallel RLC)
- **Resonant Frequency:** $\omega_0 = \frac{1}{\sqrt{LC}}$
- **Quality Factor ($Q$):**
  - *Series RLC:* $Q = \frac{\omega_0 L}{R} = \frac{1}{\omega_0 R C} = \frac{1}{R}\sqrt{\frac{L}{C}}$
  - *Parallel RLC:* $Q = \frac{R}{\omega_0 L} = \omega_0 R C = R\sqrt{\frac{C}{L}}$
- **Bandwidth:** $BW = \frac{\omega_0}{Q} = \frac{R}{L}\text{ (Series)}, \quad BW = \frac{1}{RC}\text{ (Parallel)}$

---

## 3. Signals & Systems

### LTI Properties & Transforms
- **Continuous-Time Fourier Transform (CTFT):**
  $$X(\omega) = \int_{-\infty}^{\infty} x(t) e^{-j\omega t} dt, \quad x(t) = \frac{1}{2\pi}\int_{-\infty}^{\infty} X(\omega) e^{j\omega t} d\omega$$
  - Duality: $x(t) \leftrightarrow X(\omega) \implies X(t) \leftrightarrow 2\pi x(-\omega)$
  - Parseval's Energy Theorem: $E = \int_{-\infty}^{\infty} |x(t)|^2 dt = \frac{1}{2\pi} \int_{-\infty}^{\infty} |X(\omega)|^2 d\omega$
- **Nyquist Sampling Theorem:**
  $$f_s \ge 2 f_{max}, \quad T_s \le \frac{1}{2 f_{max}}$$

---

## 4. Electronic Devices (EDC)

### Semiconductor Physics
- **Mass Action Law:** $n \cdot p = n_i^2 = N_C N_V e^{-E_g / (kT)}$
- **Einstein Relation:** $\frac{D_n}{\mu_n} = \frac{D_p}{\mu_p} = V_T = \frac{kT}{q} \approx 25.86\text{ mV at } 300\text{ K}$
- **Built-in Potential ($V_{bi}$):**
  $$V_{bi} = V_T \ln\left(\frac{N_A N_D}{n_i^2}\right)$$
- **MOSFET Drain Current Equations:**
  - *Triode / Linear:* $I_D = \mu_n C_{ox} \frac{W}{L} \left[(V_{GS} - V_{th})V_{DS} - \frac{V_{DS}^2}{2}\right]$
  - *Saturation:* $I_D = \frac{1}{2} \mu_n C_{ox} \frac{W}{L} (V_{GS} - V_{th})^2 (1 + \lambda V_{DS})$
  - *Transconductance:* $g_m = \sqrt{2 \mu_n C_{ox} \frac{W}{L} I_D} = \frac{2 I_D}{V_{GS} - V_{th}}$

---

## 5. Analog Circuits

### Operational Amplifiers
- **Inverting Amplifier:** $A_v = -\frac{R_f}{R_1}, \quad R_{in} = R_1$
- **Non-Inverting Amplifier:** $A_v = 1 + \frac{R_f}{R_1}, \quad R_{in} = \infty$
- **Gain-Bandwidth Product (GBW):** $\text{GBW} = A_{v0} \cdot f_{3dB} = \text{Unity Gain Bandwidth (UGB)}$
- **Slew Rate Limitation:** $SR = \left.\frac{dV_o}{dt}\right|_{max} = 2\pi f_{max} V_p \implies f_{max} = \frac{SR}{2\pi V_p}$

---

## 6. Digital Circuits

### Combinational & Sequential Logic
- **De Morgan's Laws:** $\overline{A + B} = \bar{A} \bar{B}, \quad \overline{A B} = \bar{A} + \bar{B}$
- **Multiplexer Expansion:** Number of $2^n \times 1$ MUX required to make $2^m \times 1$ MUX: $\lceil \frac{2^m}{2^n} \rceil + \dots + 1$
- **Flip-Flop Characteristic Equations:**
  - JK-FF: $Q_{next} = J \bar{Q} + \bar{K} Q$
  - T-FF: $Q_{next} = T \oplus Q$
  - D-FF: $Q_{next} = D$
- **Clock Timing / Setup & Hold Time:**
  $$T_{clk} \ge T_{cq} + T_{comb} + T_{setup} - T_{skew}$$
  $$T_{hold} \le T_{cq} + T_{comb} - T_{skew}$$

---

## 7. Control Systems

### Time-Domain & Frequency-Domain
- **Second-Order Prototype Transfer Function:**
  $$T(s) = \frac{\omega_n^2}{s^2 + 2\zeta \omega_n s + \omega_n^2}$$
  - Damped Frequency: $\omega_d = \omega_n \sqrt{1 - \zeta^2}$
  - Peak Time: $t_p = \frac{\pi}{\omega_d}$
  - Maximum Peak Overshoot: $M_p = e^{-\frac{\pi \zeta}{\sqrt{1 - \zeta^2}}} \times 100\%$
  - Settling Time (2% tolerance): $t_s \approx \frac{4}{\zeta \omega_n}$
- **Bode & Nyquist Stability:**
  - Gain Margin: $GM = \frac{1}{|G(j\omega_{pc})|}, \quad \text{Phase Margin: } PM = 180^\circ + \angle G(j\omega_{gc})$
  - Nyquist Criterion: $N = P - Z \implies Z = P - N$ ($N$ = clockwise encirclements of $-1+j0$)

---

## 8. Communications

### Analog & Digital Communications
- **AM Power:** $P_t = P_c \left(1 + \frac{\mu^2}{2}\right), \quad \eta = \frac{\mu^2}{2 + \mu^2}$
- **Carson's Rule for FM Bandwidth:** $BW_{FM} = 2(\Delta f + f_m) = 2(\beta + 1) f_m$
- **Bit Error Rates for Digital Modulation:**
  - *BPSK:* $P_e = Q\left(\sqrt{\frac{2E_b}{N_0}}\right)$
  - *QPSK:* $P_e = Q\left(\sqrt{\frac{2E_b}{N_0}}\right)$ (same BER as BPSK per bit!)
  - *BFSK (Coherent):* $P_e = Q\left(\sqrt{\frac{E_b}{N_0}}\right)$
- **Shannon Channel Capacity:**
  $$C = B \log_2\left(1 + \frac{S}{N}\right) = B \log_2(1 + \text{SNR})\text{ bits/sec}$$

---

## 9. Electromagnetics (EMFT)

### Transmission Lines & Wave Propagation
- **Characteristic Impedance:** $Z_0 = \sqrt{\frac{R + j\omega L}{G + j\omega C}} \xrightarrow{\text{Lossless}} \sqrt{\frac{L}{C}}$
- **Reflection Coefficient ($\Gamma$):** $\Gamma = \frac{Z_L - Z_0}{Z_L + Z_0}, \quad \text{VSWR} = \frac{1 + |\Gamma|}{1 - |\Gamma|}$
- **Quarter-Wave Transformer:** $Z_{in} = \frac{Z_0^2}{Z_L} \implies Z_0 = \sqrt{Z_{in} Z_L}$
- **Intrinsic Wave Impedance:** $\eta = \sqrt{\frac{\mu}{\varepsilon}} \xrightarrow{\text{Free Space}} 120\pi \approx 377\,\Omega$
