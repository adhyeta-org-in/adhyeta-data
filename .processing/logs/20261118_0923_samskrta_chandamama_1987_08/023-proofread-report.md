# Proofread report — 1987_08 / p023

## Summary
Two findings: an apparent print misprint `वक्वव्यम्` for `वक्तव्यम्` (SPL, likely, medium*) and a print-form variant `यदिने` (STY, variant, medium*) — both kept print-faithful with no verdict block, because Phase A left no `{x-com:}`/`{sug-}` claim on either glyph and Phase B invents no new glyph claims. No encoding, sandhi, morphology, agreement, kāraka or compound defects; the orthographic scan returned zero hits and both linter gates are clean with zero notes. All Devanagari body chunks were read sentence by sentence for continuity; every quote span is balanced and sorted as 1980s DQ reported speech, and all four joints are continuous or clean as asserted. The two Phase A print-artifact observations are dispositioned in Patterns; the text reads as a clean print transcription, not raw OCR output.

## Findings

| # | Loc | Original | Suggestion | Cat | Sev | Conf | Why |
|---|-----|----------|------------|-----|-----|------|-----|
| 1 | p024:P7 इति न पुनः वक्वव्यम् | `वक्वव्यम्` | `वक्तव्यम्` | SPL | likely | medium* | Print shows `वक्वव्यम्`; the gerundive of वद् is `वक्तव्यम्`. Kept as printed — no Phase A `{x-com:}`/`{sug-}` on this glyph, so Phase B emits no new glyph claim. |
| 2 | p023:P3 यदिने सः | `यदिने` | ? | STY | variant | medium* | Unusual relative form matched by `तद्दिनतः` later in the same sentence; read as a print/house form and kept. A parallel edition would settle whether a full `यस्मिन् दिने` was intended. |

## Patterns
- **Dash-before-quote → mdash (6 instances, Phase A transcription house style, follow 1984_04/p01):** draft `-"` / `- "` normalized to ` --- ` with spaces on both sides — p023:P6 `पृष्टवान् --- "भवन्तम्`, p023:P12 `आहूय --- "अहम्`, p024:P4 `उक्तवान् च --- "यदा`, p024:P6 `मङ्गलसेनः --- "प्रभो!`, p024:P7 `निवेदयन् --- "यस्य`, p024:P9 `उक्तवान् --- "अल्पस्थाने`. Propagate this correction pair to other ranges of the issue.
- **Quote sort (era decision):** 1980s low double open `‘‘` → `"` and high double close `’’` → `"`; all reported speech in this story uses DQ, no SQ. The draft's single `'` after `महाप्रभो!` (p023:P10) was re-verified at 6x in Phase A as a genuine two-stroke close and transcribed `"` — do not propagate the draft's single mark.
- **Line-wrap hyphenation dropped (2 instances):** `प्रति-\nप्रेषितवान्` → `प्रतिप्रेषितवान्` (p024:P3) and `शासन-\nकाले` → `शासनकाले` (p024:P10); both are wrap cuts, not compounds, so the print hyphen is dropped on the solid join.
- **Print artifacts, dispositioned (no verdict):** detached dot after `तिष्ठन्` (p023:P10) omitted as print noise with an in-file `{x-com:}`; red ink overprint on `इति` (p024:P4) — the word is legible, transcribed as `इति`, no block. Neither needs a `{del:}`/`{ins:}`.

## Unverified
- `वक्वव्यम्` → `वक्तव्यम्` (p024:P7): crop-confirmed in Phase A, so no dictionary or tool can overturn a print reading; a clearer impression or an editor decision would settle it. Held for the user with no block emitted.
- `यदिने` (p023:P3): print form; a parallel edition or a record of Chandamama house forms would settle whether `यस्मिन् दिने` was intended. Held for the user with no block emitted.

## Coverage
p023:P1 {x-com:layout: 2col, art top full-width} : skip layout-only chunk
p023:P2 # स्वजनपक्षपातः : skip printed title heading
p023:P3 काञ्चनदेशं कुमारवर्मा : F2
p023:P4 एकदा कुमारवर्मा : clean
p023:P5 तस्य कार्यकरणरीतिं : clean
p023:P6 कुमारवर्मा तस्य : clean
p023:P7 "प्रभो! सः : clean
p023:P8 अत्र नियुक्तः : clean
p023:P9 "अत्र आगमनतः : clean
p023:P10 "उद्यानपालकस्य गृहे : clean (x-com print-noise dot dispositioned in Patterns)
p023:P11 कुमारवर्मा पुनः : clean
p023:P12 अनन्तरदिने कुमारवर्मा : clean
p023:P13 अनन्तरं ते : clean
p023:P14 {misc: अनाभिग्रह्य} : skip footer metadata chunk
p024:P1 {x-com:layout: 2col, art bottom full-width} : skip layout-only chunk
p024:P2 महाराजम् एकान्ते : clean
p024:P3 कुमारवर्मा तान् : clean
p024:P4 अनन्तरदिने कुमारवर्मा : clean (red ink overprint on इति dispositioned in Patterns)
p024:P5 कुमारवर्मणः वचनं : clean
p024:P6 तदा मन्त्री : clean
p024:P7 कुमारवर्मा मन्दहासं : F1
p024:P8 उद्यानपालकः लज्जया : clean
p024:P9 कुमारवर्मा क्षणकालानन्तरं : clean
p024:P10 अनन्तरकाले सर्वे : clean
J1 p023:P7 {pb} -> p023:P8 {pc} (continues) : ok — `अहम्` + `अत्र` spaced continuation of the same speech across the column turn
J2 p023:P13 {pb} -> p024:P2 {pc} (continues) : ok — `...सप्ताहाभ्यन्तरे एव` + `महाराजम् एकान्ते दृष्ट्वा...` one sentence across the page turn
J3 p024:P6 {pb} -> p024:P7 fresh (clean break) : ok — column turn after `इति उक्तवान्।`, new indented paragraph
J4 p024:P10 {pb} -> END (clean break) : ok — story end after `लुप्तः अभवत्।`
