# PRIORITY SCORE METHODOLOGY & MATHEMATICAL CRITIQUE

## 1. Audit of the Historical Heuristic Formula

The historical project heuristic formula was defined as:
$$\text{Priority Score} = (\text{Total Marks} \times 0.4) + (\text{Year Frequency} \times 0.3) + (\text{Recent 5-Yr Marks} \times 0.3)$$

### Flaws Identified During Audit:
1. **Incompatible Dimensional Units:** Adding Total Marks (scale: 0–120), Year Count (scale: 1–15), and Recent Marks (scale: 0–35) without normalization causes **Total Marks to dominate 75%+ of the composite variance**, suppressing topics that surged in recent syllabi.
2. **Multi-Session Distortion:** Years with 3 shifts (2015) contribute 3x marks per topic compared to single-session years, artificially inflating 2015 topics.

## 2. The Statistically Sound Normalized Model

We have introduced the 0–100 Normalized Preparation Index:
$$\text{Normalized Score} = 100 \times \left( 0.40 \cdot \frac{\text{Marks}}{\text{MaxMarks}} + 0.30 \cdot \frac{\text{Years}}{15} + 0.30 \cdot \frac{\text{RecentMarks}}{\text{MaxRecentMarks}} \right)$$

This scales every dimension onto $[0, 1]$, producing true defensible rankings for GATE 2027 preparation.
