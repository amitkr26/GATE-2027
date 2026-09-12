# Phase 1 — Forensic Source Material Coverage Audit (2007–2026)

**Audit Date:** 2026-09-11  
**Source Directory:** `D:\Amit\amit\EC\EC\GATE_EC_2027_PREPARATION_SYSTEM\EC_SOURCE`  

---

## 1. Summary of Source Papers

| Year | Institute | Sessions | Primary Source PDF | Pages | Format / Payload | Expected Qs | Sliced / Ingested Qs | Status |
|:---:|:---|:---:|:---|:---:|:---|:---:|:---:|:---|
| **2007** | IIT Kanpur | 1 | `EC_SOURCE/EC2007.pdf` | 22 | SCANNED_BITMAP_ONLY | 85 | 85 | 100% Extracted as Question Cards |
| **2008** | IISc Bangalore | 1 | `EC_SOURCE/EC2008.pdf` | 24 | SCANNED_BITMAP_ONLY | 85 | 83 | 83/85 Cards (Q84, Q85 missing from template correlation) |
| **2009** | IIT Roorkee | 1 | `EC_SOURCE/EC2009.pdf` | 16 | SCANNED_BITMAP_ONLY | 85 | 42 | 42/85 Cards (Q43-Q85 stopped due to font change) |
| **2010** | IIT Guwahati | 1 | `EC_SOURCE/EC2010.pdf` | 24 | SCANNED_BITMAP_ONLY | 65 | 40 | 40/65 Cards (Q41-Q65 stopped due to compression blur) |
| **2011** | IIT Madras | 1 | `EC_SOURCE/EC2011.pdf` | 17 | SCANNED_BITMAP_ONLY | 65 | 59 | 59/65 Cards (Q60-Q65 GA section bypassed) |
| **2012** | IIT Delhi | 1 | `EC_SOURCE/EC2012.pdf` | 16 | DIGITAL_TEXT_WITH_DIAGRAMS | 65 | 65 | 65/65 Text Parsed; 12 Diagrams Extracted (9 missing visuals) |
| **2013** | IIT Bombay | 1 | `EC_SOURCE/EC2013.pdf` | 76 | DIGITAL_TEXT_WITH_DIAGRAMS | 65 | 65 | 65/65 Text Parsed; 22 Diagrams Extracted (9 missing visuals) |
| **2014** | IIT Kharagpur | 1 | `EC_SOURCE/EC2014.pdf` | 83 | DIGITAL_TEXT_WITH_DIAGRAMS | 65 | 65 | 65/65 Text Parsed; 20 Diagrams Extracted (8 missing visuals) |
| **2015** | IIT Kanpur | 3 | `EC_SOURCE/EC2015.pdf` | 77 | TCS_ION_ONLINE_EXAM_SHEET | 195 | 195 | 195/195 Cards + 81 Diagrams Extracted (100% complete) |
| **2016** | IISc Bangalore | 1 | `EC_SOURCE/EC2016.pdf` | 64 | DIGITAL_TEXT_WITH_DIAGRAMS | 65 | 65 | 65/65 Text Parsed; 21 Diagrams Extracted (1 missing visual) |
| **2017** | IIT Roorkee | 2 | `EC_SOURCE/EC2-2017.pdf (EC1-2017 stream corrupted)` | 32 | TCS_ION_TEMPLATE_SHELL | 130 | 130 | 130/130 Cards in 08_VISUAL_ASSETS (S1_Q001-Q065, S2_Q001-Q065) |
| **2018** | IIT Guwahati | 1 | `EC_SOURCE/18.pdf / EC2018.pdf` | 20 | DIGITAL_TEXT_WITH_DIAGRAMS | 65 | 65 | 65/65 Text Parsed; 22 Diagrams Extracted (7 missing visuals) |
| **2019** | IIT Madras | 1 | `EC_SOURCE/19.pdf / EC2019.pdf` | 31 | TCS_ION_RASTER_CARDS | 65 | 65 | 65/65 Cards + 27 Diagrams Extracted (100% complete) |
| **2020** | IIT Delhi | 1 | `EC_SOURCE/20.pdf / EC2020.pdf` | 76 | DIGITAL_TEXT_WITH_DIAGRAMS | 65 | 65 | 65/65 Text Parsed; 23 Diagrams Extracted (5 missing visuals) |
| **2021** | IIT Bombay | 1 | `EC_SOURCE/21.pdf / EC2021.pdf` | 85 | DIGITAL_TEXT_WITH_DIAGRAMS | 65 | 65 | 65/65 Text Parsed; 24 Diagrams Extracted (7 missing visuals) |
| **2022** | IIT Kharagpur | 1 | `EC_SOURCE/22.pdf / EC2022.pdf` | 97 | DIGITAL_TEXT_WITH_DIAGRAMS | 65 | 65 | 65/65 Text Parsed; 27 Diagrams Extracted (8 missing visuals) |
| **2023** | IIT Kanpur | 1 | `EC_SOURCE/23.pdf / EC2023.pdf` | 55 | DIGITAL_TEXT_WITH_DIAGRAMS | 65 | 65 | 65/65 Text Parsed; 27 Diagrams Extracted (4 missing visuals) |
| **2024** | IISc Bangalore | 1 | `EC_SOURCE/24.pdf / EC2024.pdf` | 20 | DIGITAL_TEXT_WITH_DIAGRAMS | 65 | 65 | 65/65 Text Parsed; 19 Diagrams Extracted (8 missing visuals) |
| **2025** | IIT Roorkee | 1 | `EC_SOURCE/25.pdf` | 23 | DIGITAL_TEXT_WITH_DIAGRAMS | 65 | 65 | 65/65 Text Parsed; 24 Diagrams Extracted (6 missing visuals) |
| **2026** | GATE 2026 Benchmark / Model | 1 | `EC_SOURCE/26.pdf` | 19 | DIGITAL_TEXT_WITH_DIAGRAMS | 65 | 65 | 65/65 Text Parsed; 16 Diagrams Extracted (8 missing visuals) |

---

## 2. Key Findings Across Historical Eras

### Era 1: Pre-Online Scanned Papers (2007–2011)
- **Format:** Pure scanned bitmap raster images without a digital text layer. Slicing required optical template matching against the 'Q' glyph.
- **Coverage:** 2007 is 100% sliced (85/85). In 2008, 83/85 were sliced (Q84-85 missing). In 2009, 42/85 were sliced. In 2010, 40/65 were sliced (due to 180 KB low-res compression). In 2011, 59/65 were sliced.

### Era 2: Multi-Session Online Exams (2015, 2017, 2019)
- **2015 (3 Sessions):** 195 questions (65 × 3). Fully preserved with session prefixes (`S1_`, `S2_`, `S3_`) for both cards and 81 standalone schematics.
- **2017 (2 Sessions):** 130 questions (65 × 2). Fully preserved as question cards with session prefixes (`S1_`, `S2_`). Note: `EC1-2017.pdf` has a corrupted PDF stream header, but verified slices were already ingested into `08_VISUAL_ASSETS/2017/`.
- **2019 (Single Session):** 65 questions. Fully preserved with 65 cards + 27 extracted schematics.

### Era 3: Born-Digital Single-Session Exams (2012–2014, 2016, 2018, 2020–2026)
- **Format:** Clean vector/digital text layers with embedded circuit diagrams and graphs.
- **Coverage:** 100% of question text and options parsed (65 Qs/year = 780 questions). Exactly 255 isolated diagrams are extracted on disk; 80 questions have textual diagram cues where standalone crops were not extracted.
