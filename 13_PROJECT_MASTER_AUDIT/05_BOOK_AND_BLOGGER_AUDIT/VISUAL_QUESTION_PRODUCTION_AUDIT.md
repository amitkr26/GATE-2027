# VISUAL & DIAGRAM QUESTION PRODUCTION AUDIT

## 1. Scope of Visual Dependencies

A total of **354 / 1,170 questions (30.3%)** have visual dependencies.

### Classification Breakdown:
- **V4_CIRCUIT_SCHEMATIC:** 261 questions (73.7% of visual Qs)
- **V2_TABLE:** 39 questions (11.0% of visual Qs)
- **V5_BLOCK_DIAGRAM:** 36 questions (10.2% of visual Qs)
- **V3_WAVEFORM_PLOT:** 18 questions (5.1% of visual Qs)

## 2. Production Extraction Strategy

1. **Vector Extraction (2018–2026):** PyMuPDF vector drawing clip extracts lossless vector diagrams.
2. **Raster Extraction (2012–2017):** High-DPI bounding box crop from source PDFs.
3. **Table Questions (V2):** Converted directly into native DOCX/HTML tables without image requirements.
