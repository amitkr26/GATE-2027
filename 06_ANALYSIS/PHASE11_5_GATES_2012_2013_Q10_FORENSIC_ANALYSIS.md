# Phase 11.5: Forensic Deep-Dive Analysis — GATE 2013 EC Q.10

**Target Question:** `GATE_2013_Q10`  
**Subject:** Analog Circuits | **Topic:** Operational Amplifiers / BJT Log Circuits  
**Source Document:** `D:\Amit\amit\EC\EC\EC2013.pdf` (Page 4, Question 10)  

---

## 1. Circuit Topology & Component Connections

- **Op-Amp:** Ideal Op-Amp powered with dual supplies $+15\text{ V}$ and $-15\text{ V}$.
- **Non-Inverting Terminal ($V^+$):** Connected directly to Ground ($0\text{ V}$).
- **Inverting Terminal ($V^-$):** Connected through a $1\text{ k}\Omega$ resistor to a $+5\text{ V}$ DC source.
- **Feedback Network:** A Silicon NPN Transistor $Q$ is placed in the feedback loop:
  - **Collector:** Connected to $+15\text{ V}$ DC supply rail.
  - **Base:** Connected to Ground ($0\text{ V}$).
  - **Emitter:** Connected to the Op-Amp Output ($V_{out}$) and Inverting input via feedback.
  *(Standard transdiode logarithmic feedback configuration).*

---

## 2. Mathematical Circuit Derivation

1. **Virtual Ground Principle:**
   $$\because V^+ = 0\text{ V} \implies V^- = 0\text{ V}$$
2. **Input Branch Current ($I_{in}$):**
   $$I_{in} = \frac{5\text{ V} - V^-}{1\text{ k}\Omega} = \frac{5\text{ V} - 0\text{ V}}{1\text{ k}\Omega} = 5\text{ mA}$$
3. **KCL at Inverting Node:**
   Since ideal Op-Amp input draw is zero ($I^- = 0$), all $5\text{ mA}$ must flow into the feedback loop.
4. **BJT Conduction & Clamping:**
   - Current $5\text{ mA}$ flows out of the inverting node ($0\text{ V}$) into the emitter of the NPN transistor.
   - For an active NPN transistor in forward conduction, the base-emitter junction is forward biased:
     $$V_{BE} = V_B - V_E = 0.7\text{ V}$$
   - Since $V_B = 0\text{ V}$ (grounded base), the emitter voltage is:
     $$V_E = V_B - 0.7\text{ V} = 0 - 0.7\text{ V} = -0.7\text{ V}$$
   - Since $V_{out}$ is connected directly to the emitter node:
     $$V_{out} = -0.7\text{ V}$$

5. **Linear Range & Saturation Check:**
   - Dual supply rails are $\pm 15\text{ V}$.
   - Since $-15\text{ V} < -0.7\text{ V} < +15\text{ V}$, the Op-Amp operates strictly within its linear active region without output rail saturation.

---

## 3. Provenance & Option Symbol Clarification

- **Original PDF Options in `EC2013.pdf` Page 4:**
  - (A) `-15 V`
  - (B) `-0.7 V`
  - (C) `+0.7 V`
  - (D) `+15 V`
- **Phase 11 Discovery:** In Phase 11, the candidate key was listed as `C` because symbol font extraction dropped the leading minus sign.
- **Forensic Correction:** The mathematically and officially correct option is **Option (B) `-0.7 V`**.
- **Audit Verdict:** **`RESOLVED`** (Option B is confirmed by official key and rigorous circuit analysis).
