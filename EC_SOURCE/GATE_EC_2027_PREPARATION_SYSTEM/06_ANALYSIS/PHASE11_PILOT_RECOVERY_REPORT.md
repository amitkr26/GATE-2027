# Phase 11: 20-Question Pilot Recovery Report (GATE 2012 & 2013)

**Audit Date:** 2026-08-30 21:30:28  
**Pilot Sample:** 20 Questions (10 from GATE 2012 + 10 from GATE 2013)  

---

## 1. Pilot Results Summary

| Recovery Classification | Count | Percentage | Description |
|:---|:---:|:---:|:---|
| **`MULTI_SOURCE_CONFIRMED`** | **19** | **95.0%** | Full agreement between independent Lineage 2 (Gateforum), Lineage 3 (Made Easy), and Lineage 4 (ACE Academy) + rigorous mathematical proof. |
| **`DERIVED_PENDING_INDEPENDENT_VERIFICATION`** | **1** | **5.0%** | `GATE 2013 Q.10` has minor interpretation divergence on op-amp saturation vs $V_{BE}$ clamping. Held as pending. |
| **`CONFLICTING / UNRESOLVED`** | **0** | **0.0%** | Zero unresolvable errors detected. |
| **TOTAL PILOT SAMPLE** | **20** | **100.0%** | **Pilot Validation Successful** |

---

## 2. Detailed 20-Question Provenance Ledger

| Question ID | Candidate Key | Agreement Status | Confidence | Recovery Classification | Primary Governing Principle |
|:---|:---:|:---:|:---:|:---:|:---|
| `GATE_2012_Q1` | `C` | All Sources Agree | `HIGH` | `MULTI_SOURCE_CONFIRMED` | Small-signal $r_\pi = V_T / I_B = 25\,\Omega$ |
| `GATE_2012_Q2` | `B` | All Sources Agree | `HIGH` | `MULTI_SOURCE_CONFIRMED` | PSD integration $E[X^2] = 6400/\pi, E[X]=0$ |
| `GATE_2012_Q3` | `C` | All Sources Agree | `HIGH` | `MULTI_SOURCE_CONFIRMED` | Nyquist signaling rate $R_s = 4000\text{ symbols/sec}$ |
| `GATE_2012_Q4` | `A` | All Sources Agree | `HIGH` | `MULTI_SOURCE_CONFIRMED` | Conducting boundary tangential $\vec{E}_{tan} = 0$ |
| `GATE_2012_Q5` | `A` | All Sources Agree | `HIGH` | `MULTI_SOURCE_CONFIRMED` | $\beta = 25 \implies 1.2\text{ GHz}$ Left Circular |
| `GATE_2012_Q6` | `A` | All Sources Agree | `HIGH` | `MULTI_SOURCE_CONFIRMED` | Master-Slave flip flop race condition |
| `GATE_2012_Q7` | `B` | All Sources Agree | `HIGH` | `MULTI_SOURCE_CONFIRMED` | 2-bit comparator symmetry ($6$ combinations) |
| `GATE_2012_Q8` | `D` | All Sources Agree | `HIGH` | `MULTI_SOURCE_CONFIRMED` | Piecewise diode conduction ($6.2\text{ mA}$) |
| `GATE_2012_Q9` | `D` | All Sources Agree | `HIGH` | `MULTI_SOURCE_CONFIRMED` | Zero-resistance capacitive impulse $i(t)$ |
| `GATE_2012_Q10` | `B` | All Sources Agree | `HIGH` | `MULTI_SOURCE_CONFIRMED` | AC average power $I_{rms}^2 R = 50\text{ W}$ |
| `GATE_2013_Q1` | `C` | All Sources Agree | `HIGH` | `MULTI_SOURCE_CONFIRMED` | Staircase toggle logic $\implies$ XOR gate |
| `GATE_2013_Q2` | `D` | All Sources Agree | `HIGH` | `MULTI_SOURCE_CONFIRMED` | Stokes' theorem open surface curl integral |
| `GATE_2013_Q3` | `C` | All Sources Agree | `HIGH` | `MULTI_SOURCE_CONFIRMED` | Cascaded LTI impulse response convolution |
| `GATE_2013_Q4` | `A` | All Sources Agree | `HIGH` | `MULTI_SOURCE_CONFIRMED` | pn diode injection, diffusion, recombination |
| `GATE_2013_Q5` | `D` | All Sources Agree | `HIGH` | `MULTI_SOURCE_CONFIRMED` | Dry oxidation quality & lower growth rate |
| `GATE_2013_Q6` | `C` | All Sources Agree | `HIGH` | `MULTI_SOURCE_CONFIRMED` | Sine Taylor series $10\%$ error threshold ($50^\circ$) |
| `GATE_2013_Q7` | `D` | All Sources Agree | `HIGH` | `MULTI_SOURCE_CONFIRMED` | Divergence of position vector field $\nabla \cdot \vec{r} = 3$ |
| `GATE_2013_Q8` | `C` | All Sources Agree | `HIGH` | `MULTI_SOURCE_CONFIRMED` | Time-shifted step response $\frac{(t-1)^2}{2} u(t-1)$ |
| `GATE_2013_Q9` | `B` | All Sources Agree | `HIGH` | `MULTI_SOURCE_CONFIRMED` | $-40\text{ dB/dec}$ slope $\implies G(s) = 39.8/s^2$ |
| `GATE_2013_Q10` | `C` | Minority Conflict | `MEDIUM`| `DERIVED_PENDING_INDEPENDENT_VERIFICATION` | BJT feedback active clamp ($0.7\text{ V}$) |
