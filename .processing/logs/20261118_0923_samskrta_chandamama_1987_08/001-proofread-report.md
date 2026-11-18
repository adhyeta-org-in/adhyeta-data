# Proofread report — 1987_08 / p001 (शालः)

## Summary

Two findings on one scan page: 1 `error` (verified deletion applied as a block) and 1 `likely` (held, no block). The one systematic problem is a stray nasal/visarga sign attached to the negation `न` in this print, in two places: `नं` (p001:P9, Phase A flagged and now fixed to `न`) and `नः` (p001:P4, unflagged in Phase A and therefore held). No passage was left unchecked — the single page has seven body chunks, all read sentence by sentence for continuity. The text is not OCR output in the sense of character-substitution damage; it is a print-faithful transcription verified against the scan (the coordinator's keystroke draft readings `बने`, `मृगयाकायं`, `दर्पण` and the single-quoted `मुनिवर` were already corrected from print in Phase A). The orthographic scanner returned zero findings.

## Findings

| # | Loc | Original | Suggestion | Cat | Sev | Conf | Why |
|---|-----|----------|------------|-----|-----|------|-----|
| 1 | p001:P9 (एतौ सुन्दरौ) | `अहं नं` | `अहं न` | OCR | error | high | Stray anusvara on the negation न; `अहं न प्रत्यर्पयामि` ("I will not return") is the only reading fitting the prince's refusal and the following rhetorical question; Phase A carried an `{x-com:}` on this glyph, so routed to the verified block `{del:ं}`. |
| 2 | p001:P4 (सुशोभना-परीक्षितयोः पुत्रः) | `नः इच्छति` | `न इच्छति` | OCR | likely | medium* | Parallel stray visarga on the negation न; grammar and sense require `न` ("does not wish to return"). Phase A filed no flag on this glyph and print quirks stand as seen, so held for the user — no block issued. |

## Patterns

- Stray sign on the negation `न`: 2 occurrences — p001:P9 `नं` (Phase A flagged, fixed to `न`), p001:P4 `नः` (unflagged, held). Coordinator note: if later pages of 1987_08 show the same print habit, have Phase A attach an `{x-com:}` to each occurrence so Phase B can rule consistently instead of holding.
- Reported speech in this issue uses open/close double quotes `"` throughout; all five quoted spans are balanced within their own paragraphs, so no quote sort or supply verdict was needed.

## Unverified

- F2 — `नः इच्छति` → `न इच्छति` (p001:P4). Grammar and story sense uniquely favour the bare negation, but the glyph was not flagged in Phase A and images are closed in Phase B; a Phase A crop flag on this glyph, or a user decision to keep the print mark as a quirk, would settle it. Held as a candidate, not applied.

## Coverage

P1 {x-com:layout: 1col, art bottom full-width} : skip layout declaration
P2 {category: पुराणगाधावली-} : skip metadata
P3 शालः : skip title
P4 सुशोभना-परीक्षितयोः पुत्रः : F2
P5 शालः आश्रमं : clean
P6 अस्तु तावत् : clean
P7 निश्चयेन प्रत्यर्पयिष्यामि : clean
P8 मुनेः वासुदेवस्य : clean
P9 एतौ सुन्दरौ : F1
P10 अनन्तरक्षणे तौ : clean

## Joints

J1 p001:P10 {pb} -> END (clean break) : ok — final chunk closes with `गतवन्तौ च।` (terminal danda); clean page-end break, no continuation expected.
