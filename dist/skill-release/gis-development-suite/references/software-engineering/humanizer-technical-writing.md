# Bounded Technical Writing & Anti-Slop Editorial Gate (`ENG-21..ENG-24`)

> Adapted cleanly from `blader/humanizer` (`a32f2440`, MIT) for bilingual English & Arabic developer documentation, acceptance summaries, READMEs, and UX microcopy.

## 1. Hard Safety Guardrails (Never Violate During Polish)

1. **Preserve Technical Truth:** Never alter, soften, or round exact file paths, command outputs, exit codes, version numbers, SHA digests, CRS codes (`EPSG:4326`), license terms (`GPL-3.0-or-later`), error codes, or `NOT_RUN` / `BLOCKED` compliance caveats while polishing prose.
2. **Preserve Domain Terminology:** Keep exact software identifiers (`MapLibre GL JS`, `CesiumJS`, `Impeccable`, `Paymob`, `PostGIS`, `DoneProof`) crisp rather than substituting vague synonyms.

## 2. Editorial Clarity Checklist

- Replace bloated AI filler (`"delve into"`, `"revolutionary landscape"`, `"seamlessly orchestrates holistic synergy"`) with active, specific verbs and concrete evidence.
- Keep paragraphs short, lead with the takeaway, use crisp lists/tables for parameters, and remove redundant triplet adjectives.
- **Arabic Editorial Parity (`ar`):** Prefer clear, natural Arabic technical prose (MSA / clear Egyptian developer UX where requested), keep LTR command/identifier spans isolated cleanly via `<bdi dir="ltr">` in HTML, avoid literal word-for-word machine translation idioms, and retain exact English technical identifiers inside backticks.
