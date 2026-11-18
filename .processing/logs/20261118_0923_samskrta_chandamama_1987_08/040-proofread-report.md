# Proofread report — 1987_08 / p040 (scan pages 40–44)

## Summary
Four findings: a lone single-quote stroke with no mate in a narration paragraph (F1, held as an unverified deletion candidate via `{sug-del:'}`, print kept) and three apparent print slips held print-faithful with no new glyph claim — `जातवान्` for `ज्ञातवान्` (F2), `भवल्याः` for `भवत्याः` (F3), `पृष्टती` for `पृष्टवती` (F4), all medium*. The orthographic scan returned zero hits; no encoding, sandhi, morphology, agreement, kāraka or compound defect was confirmed, and the print's open sandhi and spaced `न केवलं` are logged as variants, not errors. All 53 Devanagari body chunks were read sentence by sentence for continuity; the 22 dash-before-quote mdashes, the DQ/SQ sort, the three dropped wrap hyphens and the five folio/footer observations are dispositioned in Patterns. Both gates are green (extract 0 errors/1 note, proofread 0 errors/0 findings); the seven surviving quote notes and the `(अनुवर्तते)` edge note are page-turn/column-turn continuations and a continuation-marker false positive, dispositioned below. The text is a clean print transcription, not raw OCR output.

## Findings

| # | Loc | Original | Suggestion | Cat | Sev | Conf | Why |
|---|-----|----------|------------|-----|-----|------|-----|
| 1 | p040:P8 अनन्तरं सः ... उत्पाद्य 'तं | `उत्पाद्य 'तं रसं` | `उत्पाद्य तं रसं` (held `{sug-del:'}`, print kept) | STY | style | medium* | Lone `'` stroke has no mate anywhere in the span and the clause is third-person narration, not reported speech; Phase A flagged it, so Phase B holds an unverified deletion (noise or stray mark) while keeping the printed stroke. |
| 2 | p042:P3 विजयः प्रियंवदायाः | `मूर्च्छावस्थां जातवान्` | `ज्ञातवान्` | SPL | likely | medium* | The sense needs "learned/perceived"; print shows `जातवान्` (no `ज्ञ` conjunct). Held as a print slip — no Phase A `{x-com:}`/`{sug-}` claim on the glyph, so Phase B emits no new glyph claim. |
| 3 | p042:P5 तदा विजयः | `भवल्याः निमित्तं` | `भवत्याः` | SPL | likely | medium* | Addressee is Priyamvadā (fem.), so `भवत्याः` is expected; print shows `भवल्याः`. Same disposition as F2 — held, no block. |
| 4 | p043:P14 "एतत् विजयः | `पृष्टती प्रियंवदा` | `पृष्टवती` | OCR | likely | medium* | Dropped `व` in the perfect participle; print shows `पृष्टती`. Held print-faithful — no Phase A claim on this glyph. |

## Patterns
- **Dash-before-quote → mdash (22 instances, Phase A transcription house style, per 1984_04/p01 and the propagated p023 decision):** draft `-"` / `- "` before reported speech transcribed as ` --- ` with spaces both sides — e.g. p040:P7 `उक्तवान् --- "प्रायः`, p041:P2 `उक्तवन्तौ --- "भवन्तौ`, p041:P11 `उक्तवन्तः --- "एषा`, p042:P5 `उक्तवान् --- "अहं`, p043:P5 `उक्तवान् --- "प्रियंवदे`, p044:P8 `पृष्टवान् --- "सुधाकरस्य`. Propagate to the remaining ranges of the issue.
- **Quote sort (era decision, reconfirmed):** 1980s low double open `‘‘` → `"` and high double close `’’` → `"`; all reported conversation in this range is DQ. Single quotes mark thought or a quoted name/utterance-without-speaker: p040:P6 `'केन कारणेन एवं जातम्'`, p041:P6 `'जयः' इति नामश्रवणेन`, p042:P6 `'जयः'`, p042:P11 `'सुधाकरः यथा सूचितवान् ... जाता'`. No single stroke was silently upgraded; the one unbalanced stroke is F1.
- **Line-wrap hyphenation dropped on a solid `{wb}` join (3 instances):** p041:P6 `ग्राम-{wb}{pc}वासिभिः` → `ग्रामवासिभिः`, p041:P9 `आश्चर्यमिश्रित-{wb}{pc}स्वरेण` → `आश्चर्यमिश्रितस्वरेण`, p042:P6 `अन्तःपुरोद्यान-{wb}{pc}रक्षकस्य` → `अन्तःपुरोद्यानरक्षकस्य`. Wrap cuts, not compounds; the print hyphen is dropped.
- **Print variants kept as printed (no verdict, no error):** `जातवान्` (p042:P3), `भवल्याः` (p042:P5), `पृष्टती` (p043:P14), `कृतव्याः` (p043:P4), `गच्छाम` for `गच्छामः` (p042:P8), spaced `न केवलं` (p042:P12), and `ध्यानं`/`जपं` alternation in the same instruction (p041:P5 vs p041:P7). The `व`/`ब` and `वातारणम्`-type alternations noted for earlier ranges do not recur here.
- **Quote notes across joints, dispositioned print-faithful (7 notes):** p041:P11→p042:P2 and p042:P14→p043:P2 are quotes spanning page turns; p044:P6→p044:P7 spans a column turn. Per the Phase B rule the `{pb}`/`{pc}` page/column-turn continuation is the only exception that is never forced closed, so each pair keeps its open/close marks as printed. The matching `paired-continuation` notes on p042:P2, p043:P2 and p044:P7 are the closing halves.
- **`## Joints` footers:** folios `{pgb: ५६}`, `{pgb: ५७}`, `{pgb: ५८}` on p041, p042, p043 respectively; p040 bears no printed folio (only `{misc: "श्रीमाता"}`) and p044 none (bare `{pgb}`). Magazine name `चन्दमामा` stripped as furniture on p041–p043; `(अनुवर्तते)` kept as a body continuation marker after p044:P11 (matches the p010 convention).

## Unverified
- `कृतव्याः` (p043:P4): the form in `भवतः दर्शनं कृतव्याः मम हर्षस्य सीमा एव नास्ति` does not parse cleanly against any visible antecedent; text alone cannot settle whether a different gerundive or a typesetting slip was intended. Held print-faithful; a parallel edition would settle it.
- `वासिभिः` (p041:P7): the crop was ambiguous between instrumental plural `वासिभिः` and `वासिभ:` with visarga; grammar (`सह` + instrumental) favours the transcribed form. Held print-faithful; a cleaner impression or a parallel edition would settle it.
- `गच्छाम` (p042:P8): print form where `गच्छामः` is the standard 1st-person plural; held as a house/print variant. A record of Chandamama house forms would settle it.
- F1–F4 above are held with `*` confidence: crop-confirmed print readings that no tool can overturn; an editor decision or a parallel edition would settle each.

## Coverage
p040:P1 {x-com:layout: art top full-width} : skip layout-only chunk
p040:P2 # प्रत्युपकारः --- ६ : skip printed title heading with part number
p040:P3 सुधाकरः केनापि : clean
p040:P4 एतस्याः घटनायाः : clean
p040:P5 गतवन्तौ। : clean
p040:P6 'केन कारणेन : clean
p040:P7 सुधाकरः प्रवृत्तं : clean
p040:P8 अनन्तरं सः : F1
p040:P9 {misc: "श्रीमाता"} : skip footer metadata chunk
p041:P1 {x-com:layout: art top-left} : skip layout-only chunk
p041:P2 एतस्य औषधरसस्य : clean
p041:P3 जयविजयौ सुधाकरस्य : clean
p041:P4 सुधाकरः क्षणकालं : clean
p041:P5 अनन्तरं सः : clean
p041:P6 अनन्तरदिने विजयः : clean
p041:P7 वासिभिः सह : clean (held reading in Unverified)
p041:P8 क्षणकालानन्तरं तत्र : clean
p041:P9 विजयः नेत्रे : clean
p041:P10 स्वरेण ग्रामीणान् : clean
p041:P11 ग्रामवासिनः वृक्षमूले : clean
p042:P1 {x-com:layout: art top-right} : skip layout-only chunk
p042:P2 ग्रामस्य उद्धारः : clean
p042:P3 विजयः प्रियंवदायाः : F2
p042:P4 प्रियंवदा नेत्रे : clean
p042:P5 तदा विजयः : F3
p042:P6 'जयः' इति : clean
p042:P7 रक्षकस्य जयस्य : clean
p042:P8 "भवती यत् : clean (held reading in Unverified)
p042:P9 ग्रामवासिनः प्रियंवदां : clean
p042:P10 प्रियंवदया सह : clean
p042:P11 'सुधाकरः यथा : clean
p042:P12 देव्याः दर्शनार्थं : clean (spaced न केवलं noted in Patterns)
p042:P13 ग्रामवासिनां निर्गमनानन्तरं : clean
p042:P14 तदा प्रियंवदा : clean
p043:P1 {x-com:layout: art top-left} : skip layout-only chunk
p043:P2 जानामि। अस्तु : clean
p043:P3 प्रियंवदायाः उक्तं : clean
p043:P4 सुधाकरस्य वचनश्रवणेन : clean (held reading in Unverified)
p043:P5 प्रियंवदायाः वचनस्य : clean
p043:P6 "भवान् यथा : clean
p043:P7 एतदनन्तरं प्रियंवदा : clean
p043:P8 जयविजयौ तु : clean
p043:P9 एकदा जयः : clean
p043:P10 "तत् कथं : clean
p043:P11 "विवाहः जातः : clean
p043:P12 "विवाहानन्तरम् अहं : clean
p043:P13 किञ्चित् विचार्य : clean
p043:P14 "एतत् विजयः : F4
p043:P15 तत्रैव स्थितः : clean
p044:P1 {x-com:layout: art bottom full-width} : skip layout-only chunk
p044:P2 उक्तवान् --- : clean
p044:P3 जयः विजयं : clean
p044:P4 प्रियंवदा तयोः : clean
p044:P5 "सः सुधाकरः : clean
p044:P6 "अहं परिणेतव्या : clean
p044:P7 अहम्। मम : clean
p044:P8 तदा प्रियंवदां : clean
p044:P9 "आम्। यदा : clean
p044:P10 "भवत्याः वचनं : clean
p044:P11 (अनुवर्तते) : clean (continuation marker; edge note dispositioned in Patterns)
J1 p040:P4 {pb} -> p040:P5 {pc} (continues) : ok — `तौ मूर्च्छां` + `गतवन्तौ।` one sentence across the column turn
J2 p040:P8 {pb} -> p041:P2 fresh (clean break) : ok — `...मुखे स्थापितवान्।` ends the page cleanly; F1's stroke is the only residue
J3 p041:P4 {pb} -> p041:P5 fresh (clean break) : ok — `चिन्तायाम् आसीत्।` closes, `अनन्तरं सः ---` opens a fresh paragraph
J4 p041:P6 {wb} -> p041:P7 {pc} (continues) : ok — `ग्राम` + `वासिभिः` solid wrap join
J5 p041:P9 {wb} -> p041:P10 {pc} (continues) : ok — `आश्चर्यमिश्रित` + `स्वरेण` solid wrap join
J6 p041:P11 {pb} -> p042:P2 {pc} (continues) : ok — `अस्माकं` + `ग्रामस्य उद्धारः भविष्यति" इति।` across the page turn; quote pair kept
J7 p042:P6 {wb} -> p042:P7 {pc} (continues) : ok — `अन्तःपुरोद्यान` + `रक्षकस्य` solid wrap join
J8 p042:P10 {pb} -> p042:P11 fresh (clean break) : ok — `...कुटीरं प्रविष्टवती।` closes the column; new indented paragraph
J9 p042:P14 {pb} -> p043:P2 {pc} (continues) : ok — `अहं तु न` + `जानामि।` across the page turn; quote pair kept
J10 p043:P4 {pb} -> p043:P5 fresh (clean break) : ok — `...अर्हामि वा?" इति।` closes the column
J11 p043:P15 {pb} -> p044:P2 {pc} (continues) : ok — `असमाधानेन` + `उक्तवान् --- "अहं सर्वथा..."` one sentence across the page turn
J12 p044:P6 {pb} -> p044:P7 {pc} (continues) : ok — `वरमालां स्थापयामि` + `अहम्।` across the column turn; quote pair kept
J13 p044:P11 {pb} -> END (clean break) : ok — `(अनुवर्तते)` is a printed continuation marker, not a mid-sentence edge; serial continues on p045 outside this range
