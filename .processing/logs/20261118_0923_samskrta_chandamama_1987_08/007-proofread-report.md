# Proofread report — 1987_08 / p007 (scans 7–9, story पणः)

## Summary
Three findings: one SPL `error` at high confidence (print `दंदाति` → `ददाति`) and two `style` STY fixes at high confidence (a supplied close for a print-gapped nested SQ quote, and a print run-on split into two words). All three carried a Phase A `{x-com:}`/`{sug-ins:}` flag and land as blocks; zero candidates held. Systematic points: mdash-before-speech (` --- `), wrap-hyphen dropping, and this print's habit of leaving the first of several nested SQ pairs unclosed while keeping the later pairs intact. Every Devanagari body chunk was read sentence by sentence for continuity; no passage was left unchecked, no moves proposed. Orth scan on deblocked text: 0 hits; extract exit 0, proofread exit 0. `Loc` = story coordinates `pNN:Pm` (scan span + lint chunk) with the chunk's first two words as anchor; text is a manual print transcription, not OCR output.

## Findings

| # | Loc | Original | Suggestion | Cat | Sev | Conf | Why |
|---|-----|----------|------------|-----|-----|------|-----|
| 1 | p007:P8 `अतः सः` | `उद्योगं न दंदाति` | `उद्योगं न ददाति` | SPL | error | high | `दंदाति` is no Sanskrit word; a spurious print anusvāra. Same story has `किं ददाति?` (p008:P2, w24) with the correct form, and `उद्योगं न ददाति` is the required grammar. Phase A `{x-com:}` on the glyph permits the verdict. |
| 2 | p009:P9 `चिदानन्दः राजधानीं` | `करणीयः इति। तदा` | `करणीयः इति।{ins:'} तदा` (close quote supplied after `इति।`) | STY | style | high | The nested SQ opened before `राजास्थाने` never closed in print; `इति।` plus the reporting verb `उक्तवान् आसम्` pins the close, and the two following SQ pairs (`'दर्शनसमये…पिबामि'`, `'महाराजः…भवेत्'`) are self-contained. Inherited `{sug-ins:'}` promoted to plain text from the print-verified glyph; the mate is a supplied `{ins:'}`. |
| 3 | p009:P10 `राजा मन्दहासपूर्वकम्` | `महाबुद्धिमान्बुद्धिमत्तया` | `महाबुद्धिमान् बुद्धिमत्तया` | STY | style | high | Print run-on of two complete words: nominative `महाबुद्धिमान्` agrees with `श्यालः`, instrumental `बुद्धिमत्तया` gives the means. Phase A `{x-com:}` on the run-on permits the space-restoring `{del:}/{ins:}`. |

## Patterns
- **Dash-before-quote → mdash (12 instances):** draft `-"` / `- "` written ` --- ` with spaces on both sides — p007:P8 `उक्तवान् --- "भोः`, p008:P2 `पृष्टवान् --- "यदि`, p008:P8 `पृष्टवान् --- "महाराज!`, p008:P9 `पृष्टवान् --- "क्षीरं`, p008:P11 `उक्तवान् --- "विचित्रं`, p009:P2 `उक्तवान् --- "महाराज!`, p009:P5 `स्थापयन् --- "साधु`, p009:P6 `उक्तवान् --- "महाराज!`, p009:P9 `च --- "महाराज!`, `आसम् --- 'राजास्थाने`, `उक्तवान् --- 'दर्शनसमये`, p009:P10 `उक्तवान् --- "भवतः`. Matches the 1987_08 sibling reports; propagate.
- **Wrap-hyphenation dropped (2 instances):** `कोप-\nमिश्रितस्वरेण` → `कोपमिश्रितस्वरेण` (p008:P2) and `प्रश्नार्थक-\nदृष्ट्या` → `प्रश्नार्थकदृष्ट्या` (p009:P6). Both are line-wrap cuts, not glued compounds, so the print hyphen is dropped on the solid join; propagate.
- **Quote sort (era decision, 1980s):** reported speech = `"` (low double open, high double close folded to straight `"`), nested reported speech inside speech = `'`; no thought-singles occur in this range. Print's first nested SQ lacks its mate (F2) while the later two SQ pairs are balanced — supply the close, do not re-sort the pairs. Propagate.
- **Open sandhi and house forms kept (variants, no blocks):** `रत्नपुरराज्यं अशोकगुप्तः`, `सः चतुरोक्तिभिः`, `साहाय्यं करोति स्म अपि`, `मौनम् तत् अङ्गीकृतवान्`, `विचित्रं एतत्`, `कोऽपि`/`सः` avagrahas, `प्रीत्यां हस्तं स्थापयन्` (locative kept — anusvāra verified in print), `एतत् प्रश्नं श्रुतवन्तः` (elliptical but parseable with implied `जनाः`; no Phase A glyph flag, so no new claim). Print commas after `दक्षता,`, `साधु,` kept.
- **Print furniture stripped:** page 7's bottom centred quoted feature label below the red rules (read `विधिनी`) is magazine furniture, not story text or an author byline — stripped, not transcribed; the `१०८` marks in the page-7 art are illustrative.
- **Draft corrections verified against scan in Phase A:** `अत्मा` → `आत्मा` (p008:P2 first word), `आश्चरचकितः` → `आश्चर्यचकितः` (p008:P4), `प्रीत्या` → `प्रीत्यां` (p009:P5) — all confirmed at 3x/6x crops; do not trust the draft's spellings on these.

## Unverified
None held. The one inherited `{sug-ins:'}` was promoted to plain text (glyph verified in print at 7x in Phase A) and its mate supplied as F2; no `{sug-}` candidate remains in the file. The `श्रुतवन्तः` construction is kept as printed (Patterns) but is not held — it parses with an implied plural subject and a parallel edition is not needed to ship the text.

## Coverage
p007:P1 {x-com:layout: 2col, art top full-width} : skip layout-only chunk
p007:P2 # पणः : skip printed title heading
p007:P3 रत्नपुरराज्यं अशोकगुप्तः : clean
p007:P4 चिदानन्दस्य श्यालः : clean
p007:P5 अतः सः कदाचित् : clean
p007:P6 चिदानन्दः मोहनस्य : clean
p007:P7 व्यवहारकौशलस्य च : clean (paired continuation with J1)
p007:P8 अतः सः मोहनम् : F1
p007:P9 भवान् यान् गुणान् : clean
p007:P10 महाराजस्य दर्शनकारणे : clean
p007:P11 चिदानन्दस्य वचनेन : clean
p008:P1 {x-com:layout: 2col, art bottom full-width} : skip layout-only chunk
p008:P2 आत्माभिमानस्य घातः : clean (paired continuation with J2; wrap-hyphen `कोप-` dropped)
p008:P3 एवम् उक्त्वा एकं : clean
p008:P4 एतं पणं श्रुत्वा : clean
p008:P5 अनन्तरदिने मोहनेन : clean
p008:P6 तत्समये महाराजः : clean
p008:P7 च। : clean (continuation holds the `च।` mate of J3)
p008:P8 मोहनः महाराजं प्रणम्य : clean
p008:P9 एतत् प्रश्नं श्रुतवन्तः : clean (elliptical `श्रुतवन्तः` kept, Patterns)
p008:P10 क्षाम्यतु महाराज! : clean
p008:P11 एतत् तु अपूर्वं : clean
p009:P1 {x-com:layout: 2col, art bottom full-width} : skip layout-only chunk
p009:P2 मोहनः विनयेन उक्तवान् : clean
p009:P3 राजा एतत् अङ्गीकृतवान् : clean
p009:P4 मोहनः समग्रं क्षीरं : clean
p009:P5 एतत् दृष्ट्वा अशोकगुप्तः : clean (wrap-hyphen `प्रश्नार्थक-` dropped in P6; `प्रीत्यां` print-faithful)
p009:P6 आश्चर्यचकितः अशोकगुप्तः : clean
p009:P7 वदतु, का वार्ता : clean
p009:P8 राजा पृष्टवान्। : clean (continuation holds the `विस्मितः` mate of J5)
p009:P9 चिदानन्दः राजधानीं : F2
p009:P10 राजा मन्दहासपूर्वकम् : F3
p009:P11 तद्दिने एव मोहनं : clean (story end)
J1 p007:P6 {pb} -> p007:P7 {pc} (continues) : ok — `मोहनस्य बुद्धिमत्तायाः` + `व्यवहारकौशलस्य च विषये…` one genitive chain across the column turn
J2 p007:P11 {pb} -> p008:P2 {pc} (continues) : ok — `चिदानन्दस्य वचनेन मोहनस्य` + `आत्माभिमानस्य घातः जातः।` one sentence across the page turn
J3 p008:P6 {pb} -> p008:P7 {pc} (continues) : ok — `मोहनस्य परिचयं कारितवान्` + `च।` spaced continuation of the same clause
J4 p008:P11 {pb} -> p009:P2 fresh (clean break) : ok — speech closes on `निश्चेतव्यम्?" इति।`, new indented paragraph `मोहनः विनयेन…`
J5 p009:P7 {pb} -> p009:P8 {pc} (continues) : ok — `इति विस्मितः` + `राजा पृष्टवान्।` adjective-to-noun agreement across the column turn
J6 p009:P11 {pb} -> END (clean break) : ok — story end after `नियोजितवान् महाराजः।`
