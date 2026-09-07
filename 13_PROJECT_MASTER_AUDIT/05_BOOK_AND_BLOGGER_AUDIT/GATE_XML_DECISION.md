# GATE.XML THEME ARCHITECTURAL DECISION

## Formal Verdict: **OPTION B — REFACTOR_EXISTING_THEME**

### Rationale:
1. The existing `gate.xml` has an exceptional, mature editorial design system, complete responsive CSS grid/flexbox layouts, authentic GATE EC syllabus navigation, and robust Blogger widget hierarchy.
2. It does **NOT** require a ground-up rewrite (which would discard hundreds of lines of curated CSS and information architecture).
3. It requires **Targeted XML Refactoring**:
   - Escape all ampersands in URLs (`&` -> `&amp;`).
   - Enclose inline scripts in `//<![CDATA[ ... //]]>`.
   - Validate clean upload readiness against Blogger schema.
