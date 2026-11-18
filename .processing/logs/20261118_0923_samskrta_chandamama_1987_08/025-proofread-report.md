# Proofread report — स्मरणिका (issue 1987_08, scan pages 25–27, story p025.md)

## Summary

0 findings: no `error`, `likely`, `variant` or `style` corrections. The story is a print-faithful transcription; no `{del:}`/`{ins:}` verdicts and no `{sug-del:}`/`{sug-ins:}` candidates were issued, so 0 held candidates. No systematic transcription problem was found — the supplied keystroke draft was word-by-word verified against the scans in Phase A, and the orthographic scan on deblocked text returned zero hits. Recurring print quirks (a spelling split `वातारणम्`/`वातावरणप्रभावतः` and a `व`/`ब` initial split in the `बहु-` forms) are retained as seen and recorded under Patterns; no Phase A glyph flag exists on file, so Phase B invents no glyph claims. All 31 chunks and all 6 joints were read from text for continuity; images were not reopened in this phase.

## Findings

None. No error, likely, variant or style finding survived the word-level, sandhi, morphology, syntax, quote and flow passes.

| # | Loc | Original | Suggestion | Cat | Sev | Conf | Why |
|---|-----|----------|------------|-----|-----|------|------|
|   |     |          |            |     |     |      | (no findings) |

## Patterns

- P1 — `वातारणम्` vs `वातावरणप्रभावतः` (2 occurrences): p025:P3 `वातारणम्`, p025:P9 `वातावरणप्रभावतः`. Same concept spelled two ways in the print; kept as printed, no `CNS` block (print quirk, not a transcription inconsistency).
- P2 — `व`/`ब` initial in the `बहु-` forms (3 occurrences): p026:P5 `वहूनां`, p026:P5 `वहवः`, p027:P6 `बहवः`. Print alternates the initial in this lexeme; both readings are print-faithful, kept as printed.
- P3 — `घाटकथाम्` (2 occurrences): p026:P2 `घाटकथाम् उपलभ्यमानः`, p026:P3 `प्रकोष्ठः घाटकथाम्`. Repeated unusual print form; kept as printed.

## Unverified

The following low-confidence lexical/punctuation forms were retained exactly as the print shows them. None is a held compiler candidate (no `{sug-…}` block was emitted — Phase B invents no new glyph claims without a Phase A flag); each would be settled by checking a printed edition or dictionary, which is outside this closed-image phase.

- p026:P3 `जटिति` — print form; a dictionary/edition check would decide whether to read `झटिति`; kept as printed.
- p026:P5 `चिन्तानगुणं` — lexical sense unsettled; an edition check would settle it; kept as printed.
- p026:P5 `वर्दति` (in `कोऽपि मां किमपि कार्यं न वर्दति`) — expected sense "gives" (`ददाति`); an edition check would settle it; kept as printed.
- p026:P6 `दातम्` (in `दातम् अनिच्छन्`) — expected infinitive `दातुम्`; an edition check would settle it; kept as printed.
- p027:P4 `त्रिचत्तराणां` — numeral form unsettled; an edition check would settle it; kept as printed.
- p027:P4 `अर्हेतु` — expected optative `अर्हेत्`; an edition check would settle it; kept as printed.
- p027:P8 `क्लेशः। यथा` — the mark after `क्लेशः` renders dot-like in the scan; transcribed with the house danda `।`; no block (no Phase A glyph flag on file).

## Coverage

p025:P1 (layout) : skip layout-only chunk
p025:P2 `# स्मरणिका` : skip title chunk
p025:P3 सूर्यपुरग्रामः पर्वतस्य : clean
p025:P4 एतस्मिन् ग्रामे : clean
p025:P5 यदा ते : clean
p025:P6 ते धनिकाः : clean
p025:P7 एकदा एतं : clean
p025:P8 प्रतिफलरूपेण केशवचक्रवर्ती : clean
p025:P9 केषाञ्चित् दिनानाम् : clean
p025:P10 नटवरः पूर्वतनाभ्यासानुसारम् : clean
p025:P11 (author) : skip metadata-only chunk
p026:P1 (layout) : skip layout-only chunk
p026:P2 तदा कश्चन : clean
p026:P3 नटवरः जटिति : clean
p026:P4 "भवान् इदानीं : clean
p026:P5 एतत् श्रुत्वा : clean
p026:P6 "पूर्वम् अत्र : clean
p026:P7 तत् श्रुत्वा : clean
p026:P8 एतेन नटवरः : clean
p026:P9 एकदा नटवरः : clean
p026:P10 किन्तु अत्रान्तरे : clean
p026:P11 एतदनन्तरं कतिचन : clean
p027:P1 (layout) : skip layout-only chunk
p027:P2 नटवरः पूर्वतनं : clean
p027:P3 "सः तथा : clean
p027:P4 "तदेव अहम् : clean
p027:P5 धनिकः प्रीत्या : clean
p027:P6 स्कन्धे हस्तं : clean
p027:P7 नटवरः आश्चर्यचकितः : clean
p027:P8 तदा केशवचक्रवर्ती : clean
p027:P9 नटवरः आश्चर्यम् : clean
J1 p025:P6 {pb} -> p025:P7 fresh : ok
J2 p025:P10 {pb} -> p026:P2 fresh : ok
J3 p026:P6 {pb} -> p026:P7 fresh : ok
J4 p026:P11 {pb} -> p027:P2 fresh : ok
J5 p027:P5 {pb} -> p027:P6 {pc} : ok
J6 p027:P9 {pb} -> END : ok
