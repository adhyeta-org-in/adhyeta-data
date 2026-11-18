# Proofread report — ganges-story (p002), scan pages 2–6

## Summary

Five findings: one held omission (severity `likely`, confidence `low*` / unverified) and four print-variant notes (`variant`, `high`). No verdict blocks were emitted — the story file is byte-identical to the Phase A extract; the single held item travels to the user as an unverified candidate only. The systematic pattern is print fidelity: repeated `पाशर्व` for `पार्श्व` plus one-off dropped/methesised signs are house print quirks, kept as seen and recorded below, not corrected. The orth scanner reported zero hits and both the extract and proofread gates pass clean. No passage was left unchecked in Phase B; images stayed closed as required, and all glyph questions had been settled in Phase A. The text is a print-faithful transcription verified against the scans, not raw OCR output, although the supplied draft was OCR-like keystrokes.

## Findings

| # | Loc | Original | Suggestion | Cat | Sev | Conf | Why |
|---|-----|----------|------------|-----|-----|------|-----|
| 1 | p003:P13 `पितः, भवतः` → p004:P2 `न। अपसरतु` | `द्रष्टुं न` + `न।` | ? | OCR | likely | low* | Joint J20 joins to `द्रष्टुं न न।`: the doubled `न` leaves the infinitive `द्रष्टुं` without a governing verb; a verb such as `शक्नोमि` / `सोढुं शक्नोमि` was probably dropped in the print. Clause-level resegmentation (`द्रष्टुं न` as a fresh quote vs. `न। अपसरतु` as a fresh sentence) leaves the same orphan; no reading is certain from text alone, so the omission is held for the user and no block is emitted. |
| 2 | p005:P10 `गङ्गाजलपानेन पूर्णचन्द्रस्य` | `रोगापमनं` | `रोगापगमनम्` (not applied) | OCR | variant | high | Print drops `ग` before `म`; the same story prints `रोगापगमनं` at p005:P11. Kept as a print quirk — Phase B invents no new glyph claims without a Phase A flag. |
| 3 | p005:P11 `रामनाथः दयानिधेः` | `लप्ता` | `लुप्ता` (not applied) | OCR | variant | high | Print form of the participle of `लुप्` with short `अ`; kept as printed, no block. |
| 4 | p005:P11 `रामनाथः दयानिधेः` | `जात स्यात्` | `जातम् स्यात्` (not applied) | OCR | variant | high | Print drops the final anusvāra on `जातम्` before `स्यात्`; kept as printed, no block. |
| 5 | p005:P12 `दयानिधिः गाम्भीर्येण` | `लण्ठकः` | `लुण्ठकः` (not applied) | CNS | variant | high | Print metathesis; the same story prints `लुण्ठकस्य` (p005:P3) and `लुण्ठकपुत्रस्य` (p005:P9). Kept as printed, no block. |

## Patterns

- **`पाशर्व` for `पार्श्व` — 3 occurrences** (p002:P4 `कदाचित् पूर्णचन्द्रः`, p004:P12 `एतस्मिन्? पवित्रं`, p006:P2 `ज्ञात्वा पश्चात्तापम्`). A consonant-metathesis house spelling of the disease name, consistent across the whole story; recorded as a print variant, never flagged and never blocked. The coordinator should propagate this as an issue-level house spelling if later stories show the same pair.

## Unverified

- **F1 — held omission at the p003→p004 seam (p003:P13 `पितः, भवतः` / p004:P2 `न। अपसरतु`, Joint J20).** The joined text reads `... द्रष्टुं न न। अपसरतु इतः" इति उक्त्वा रामनाथः अग्रे प्रस्थितः।` Trial hypotheses: (a) the first `न` is the tail of a dropped verb (`न शक्नोमि`, `न सोढुं शक्नोमि`), (b) the second `न` is a duplicated print stroke, (c) `द्रष्टुं न` closes a full sentence and `अपसरतु इतः` opens a fresh one — but (c) still leaves the infinitive orphaned. No hypothesis is settled by text alone; what would settle it is a human re-read of the two scan edges, which Phase B is forbidden to perform. Held for the user with no block in the story file.
- The four print-variant rows F2–F5 are *not* held candidates: each was glyph-verified in Phase A and kept deliberately under print fidelity. A human may elect editorial normalization, but no tool or dictionary check is pending for them.

## Coverage

Chunk anchors are the first two words of each Devanagari body chunk, keyed as `pNN:Pm`. `skip` lines cover layout, title and metadata chunks.

p002:P1 (layout) : skip x-com layout chunk
p002:P2 `# गङ्गाजलम्` : skip title
p002:P3 `धर्मपुरे पूर्णचन्द्रः` : clean
p002:P4 `कदाचित् पूर्णचन्द्रः` : clean (P1 house spelling pattern)
p002:P5 `किन्तु, रामनाथः` : clean
p002:P6 `तेषु एव` : clean
p002:P7 `सिद्धपुरुषः च` : clean
p002:P8 `रामनाथः अपि` : clean
p002:P9 `दयानिधिः क्षणकालं` : clean
p002:P10 `रामनाथः दीनतापूर्णस्वरेण` : clean
p002:P11 (author) : skip metadata
p003:P1 (layout) : skip x-com layout chunk
p003:P2 `शक्नोमि अहम्।` : clean
p003:P3 `सः काशीं` : clean
p003:P4 `रामनाथः अरण्यमार्गेण` : clean
p003:P5 `तदा लम्बकर्णा` : clean
p003:P6 `रामनाथः उत्तरितवान्` : clean
p003:P7 `लम्बकर्णा रामनाथं` : clean
p003:P8 `"एतत् जलम्` : clean
p003:P9 `कर्तुं सर्वथा` : clean
p003:P10 `तदा दयानिधिः` : clean
p003:P11 `एतदनुसारं रामनाथः` : clean
p003:P12 `पुत्रस्य यात्रार्थं` : clean
p003:P13 `"पितः, भवतः` : F1
p004:P1 (layout) : skip x-com layout chunk
p004:P2 `न। अपसरतु` : F1
p004:P3 `लम्बकर्णा रामनाथम्` : clean
p004:P4 `अनन्तरक्षणे एव` : clean
p004:P5 `एतया घटनया` : clean
p004:P6 `सः रामनाथं` : clean
p004:P7 `"मम साहाय्यम्?` : clean
p004:P8 `"श्रीमन्! मम` : clean
p004:P9 `न्यूनीकृतुं यावच्छक्यं` : clean
p004:P10 `"इदानीं भवतः` : clean
p004:P11 `रुधिरोष्णः रामनाथस्य` : clean
p004:P12 `"एतस्मिन्? पवित्रं` : clean (P1 house spelling pattern)
p005:P1 (layout) : skip x-com layout chunk
p005:P2 `"गङ्गाजलम्! तर्हि` : clean
p005:P3 `तदा क्रुद्धः` : clean
p005:P4 `एवं गमनेन` : clean
p005:P5 `एतत् दृष्ट्वा` : clean
p005:P6 `लिप्तवान्।` : clean
p005:P7 `अनन्तरक्षणे एव` : clean
p005:P8 `रुधिरोष्णः रामनाथं` : clean
p005:P9 `रामनाथः गृहं` : clean
p005:P10 `गङ्गाजलपानेन पूर्णचन्द्रस्य` : F2
p005:P11 `रामनाथः दयानिधेः` : F3, F4 (P1 house spelling pattern)
p005:P12 `दयानिधिः गाम्भीर्येण` : F5
p006:P1 (layout) : skip x-com layout chunk
p006:P2 `ज्ञात्वा पश्चात्तापम्` : clean (P1 house spelling pattern)
p006:P3 `"महानुभाव! कुसीदव्यवहारः` : clean
p006:P4 `तदा दयानिधिः` : clean
p006:P5 `इदानीं रामनाथे` : clean
p006:P6 `अनन्तरं सः` : clean
p006:P7 `दयानिधेः उपदेशं` : clean
p006:P8 `पश्चात्तापेन दग्धः` : clean
p006:P9 `पूर्णचन्द्रः रामनाथः` : clean

J1 p002:P3 {pb} -> p002:P4 fresh : ok
J2 p002:P4 {pb} -> p002:P5 fresh : ok
J3 p002:P5 {pb} -> p002:P6 fresh : ok
J4 p002:P6 {pb} -> p002:P7 {pc} : ok
J5 p002:P7 {pb} -> p002:P8 fresh : ok
J6 p002:P8 {pb} -> p002:P9 fresh : ok
J7 p002:P9 {pb} -> p002:P10 fresh : ok
J8 p002:P10 {pb} -> p003:P2 {pc} : ok
J9 p003:P2 {pb} -> p003:P3 fresh : ok
J10 p003:P3 {pb} -> p003:P4 fresh : ok
J11 p003:P4 {pb} -> p003:P5 fresh : ok
J12 p003:P5 {pb} -> p003:P6 fresh : ok
J13 p003:P6 {pb} -> p003:P7 fresh : ok
J14 p003:P7 {pb} -> p003:P8 fresh : ok
J15 p003:P8 {pb} -> p003:P9 {pc} : ok
J16 p003:P9 {pb} -> p003:P10 fresh : ok
J17 p003:P10 {pb} -> p003:P11 fresh : ok
J18 p003:P11 {pb} -> p003:P12 fresh : ok
J19 p003:P12 {pb} -> p003:P13 fresh : ok
J20 p003:P13 {pb} -> p004:P2 {pc} : F1
J21 p004:P2 {pb} -> p004:P3 fresh : ok
J22 p004:P3 {pb} -> p004:P4 fresh : ok
J23 p004:P4 {pb} -> p004:P5 fresh : ok
J24 p004:P5 {pb} -> p004:P6 fresh : ok
J25 p004:P6 {pb} -> p004:P7 fresh : ok
J26 p004:P7 {pb} -> p004:P8 fresh : ok
J27 p004:P8 {pb} -> p004:P9 {pc} : ok
J28 p004:P9 {pb} -> p004:P10 fresh : ok
J29 p004:P10 {pb} -> p004:P11 fresh : ok
J30 p004:P11 {pb} -> p004:P12 fresh : ok
J31 p004:P12 {pb} -> p005:P2 fresh : ok
J32 p005:P2 {pb} -> p005:P3 fresh : ok
J33 p005:P3 {pb} -> p005:P4 fresh : ok
J34 p005:P4 {pb} -> p005:P5 fresh : ok
J35 p005:P5 {pb} -> p005:P6 {pc} : ok
J36 p005:P6 {pb} -> p005:P7 fresh : ok
J37 p005:P7 {pb} -> p005:P8 fresh : ok
J38 p005:P8 {pb} -> p005:P9 fresh : ok
J39 p005:P9 {pb} -> p005:P10 fresh : ok
J40 p005:P10 {pb} -> p005:P11 fresh : ok
J41 p005:P11 {pb} -> p005:P12 fresh : ok
J42 p005:P12 {pb} -> p006:P2 {pc} : ok
J43 p006:P2 {pb} -> p006:P3 fresh : ok
J44 p006:P3 {pb} -> p006:P4 fresh : ok
J45 p006:P4 {pb} -> p006:P5 fresh : ok
J46 p006:P5 {pb} -> p006:P6 fresh : ok
J47 p006:P6 {pb} -> p006:P7 fresh : ok
J48 p006:P7 {pb} -> p006:P8 fresh : ok
J49 p006:P8 {pb} -> p006:P9 fresh : ok
J50 p006:P9 {pb} -> END : ok
