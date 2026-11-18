# Proofread report — 1987_08 / p045

## Summary
Four findings: one applied punctuation verdict (`{del:"}` on a spurious early DQ close in the judge's verdict, p046:P7) and three held print-form/context candidates with no block (a stray-nasal 1st-dual variant `गच्छेवं` vs `गच्छाव`, an apparent speaker-name slip `पीताम्बरः` for `जयपालः` at p047:P11, and the anusvāra-bearing locative `बुन्देलखण्डनगरें`). No encoding, sandhi, morphology, agreement, kāraka or compound defects; the orthographic scan returned zero hits and the proofread gate is clean with zero errors and zero notes after the one block. All 37 Devanagari body chunks were read sentence by sentence for continuity; every quote span is now balanced and sorted as 1980s DQ reported speech / SQ thought, the four edge-spanning quote pairs are justified by `{pb}`/`{pc}`, and all six joints are continuous or clean as asserted against the Phase A layouts. The text reads as a clean print transcription (draft discrepancies were resolved against the scans in Phase A), not raw OCR output.

## Findings

| # | Loc | Original | Suggestion | Cat | Sev | Conf | Why |
|---|-----|----------|------------|-----|-----|------|-----|
| 1 | p046:P7 अनन्तरं तौ ... `अधीनम्" इति` | `अधीनम्" इति तु सत्यम् एव। यदि... रक्षतु" इति।` | delete the first (early) closing `"` after `अधीनम्`, i.e. `अधीनम्{del:"} इति तु सत्यम् एव।` | STY | style | high | Print carried one opening DQ and two closing DQ marks in the verdict paragraph; the reporting verb `श्रावितवान् च ---` and the final `इति` pin one spanning verdict speech, and the internal `इति तु सत्यम् एव` reads naturally inside it (`...अधीनम् इति तु सत्यम् एव। यदि इच्छति...`). Smallest-change rule favours deleting the stray close over inventing a missing opener; `{del:"}` applied. |
| 2 | p046:P6 पीताम्बरः यावत् ... `गच्छेवं` | `गच्छेवं` | `गच्छाव` (cf. p047:P11) or `गच्छेव` | STY | variant | medium* | The same 1st-dual "let us go" formula appears as `गच्छेवं` here and `गच्छाव` on p047:P11; the anusvāra looks like the stray-nasal quirk noted for this print. No Phase A `{x-com:}`/`{sug-}` on the glyph, so held print-faithful with no block. A parallel edition or a house-form record would settle it. |
| 3 | p047:P11 आवां न्यायाधीशस्य ... `पीताम्बरः` | `उक्तवान् पीताम्बरः` | `उक्तवान् जयपालः` | CNS | likely | medium* | Context: Jayapala is the party who insists on going to the judge (he proposes exactly this on p046:P6 after losing the bet, and is the wronged party here), so `पीताम्बरः` looks like a print name-slip. Held print-faithful — Phase B invents no new glyph claim without a Phase A flag. A parallel edition would settle it. |
| 4 | p045:P3 बुन्देलखण्डनगरें ... | `नगरें` | `नगरे` | STY | variant | medium* | Locative carrying an anusvāra (`नगरें`) in the print; held as a print-form variant with no Phase A flag and no block. A clearer impression or a house-form record would settle whether the dot is a genuine anusvāra or print noise. |

## Patterns
- **Dash-before-quote → mdash (9 instances, established house style):** draft `-"` / `- "` before reported speech transcribed ` --- ` with spaces on both sides — p045:P6 `उक्तवान् --- "भोः`, p046:P5 `उक्तवान् --- "तथा`, p046:P6 `उक्तवान् --- "निर्णयार्थम्`, p046:P7 `श्रावितवान् च --- "जयपालस्य`, p046:P8 `उक्तवान् --- "एतत्क्षणतः`, p046:P15 `उक्तवान् --- "वयं`, p047:P7 `उक्तवान् --- "एषः`, p047:P8 `उक्तवान् --- "पीताम्बर!`, p047:P13 `उक्तवान् --- "श्रीमन्!`. Propagate as before.
- **Quote sort (era decision, 1980s):** reported speech = `"` (low double open / high double close folded to straight `"`), 17 DQ pairs; thought/interior monologue = `'`, one SQ pair at p046:P13 (`'पीताम्बरस्य उपरि ... कथम्' इति`), correctly kept single. **New ruling worth propagating:** when a print speech span carries an early closing DQ immediately before an internal `इति` plus a later final close+`इति`, and the reporting verb pins one spanning utterance, delete the early close (`{del:"}`) rather than invent a missing opener — applied at p046:P7.
- **Edge-spanning quote pairs (4, notes-only, no block):** p045:P12 `भवान्` → p046:P2 `...अभवत्"`; p046:P15 `क्रीणीमः।` → p047:P2 `...वा?"` (this one also carries the linter's `pc-after-complete` note: the danda after `क्रीणीमः।` is a sentence boundary inside an open speech, so the `{pc}` continuation is genuine); p047:P9 `एतत् तु` → p047:P10 `शिरः मम...करोमि"`. All four verified both sides from text; the `{pc}` continuation holds the mate.
- **Line-wrap hyphenation dropped (1 instance):** `दैनन्दिन-\nजीवनयापनार्थं` → `दैनन्दिनजीवनयापनार्थं` (p045:P3); a wrap cut, not a compound hyphen.
- **Print-form verb variants held (no block):** `कर्तिष्यामि` (p045:P10) beside `कर्तयतु` (p046:P7, p047:P13) and `कर्तनीयम्` (p045:P10, p046:P5); `गच्छेवं` (p046:P6) beside `गच्छाव`/`आचराव` (p047:P11). Both formations are individually valid or plausible print forms; kept as printed.
- **Draft discrepancies resolved against the scans in Phase A (not findings):** draft `बिन्देल...`/`जानपवकथा` → print `बुन्देलखण्ड...`/`जानपदकथा`; draft `प्राचीनराजवं शीयः`/`स्ववं शविषये` → print `प्राचीनराजवंशीयः`/`स्ववंशविषये` (justified letter spacing, not word breaks); title overlay read `शिरसः योगक्षेमम्` (cart partly covers the first glyph; confirmed by 3x crop, OCR hint and story sense).

## Unverified
- `गच्छेवं` (p046:P6): held print-faithful; a parallel edition or a record of Chandamama 1st-dual house forms would settle `गच्छाव`/`गच्छेव` vs the printed form.
- `पीताम्बरः` as the speaker at p047:P11: held print-faithful; a parallel edition would settle whether `जयपालः` was intended.
- `बुन्देलखण्डनगरें` (p045:P3): held print-faithful; a clearer impression or house-form record would settle whether the anusvāra is genuine.

## Coverage
p045:P1 {x-com:layout: 2col, art top full-width} : skip layout-only chunk
p045:P2 # शिरसः योगक्षेमम् : skip printed title heading
p045:P3 बुन्देलखण्डनगरें प्राचीनराजवंशीयः : F4 (line-wrap hyphen dropped on दैनन्दिन-जीवनयापनार्थं; print's justified letter spacing read through as वंशीयः/वंशविषये, not word breaks)
p045:P4 एकदा जयपालः : clean
p045:P5 तं शकटं : clean
p045:P6 तदा पीताम्बरः : clean
p045:P7 इति। : clean
p045:P8 भ्रमः मम : clean
p045:P9 श्रीमन् सः : clean
p045:P10 यदि सः : clean
p045:P11 अल्पे एव : clean
p045:P12 जयपालवर्य इदानीं : clean (open DQ held across {pb})
p045:P13 {category: "बुन्देलखण्डस्य जानपदकथा"} : skip footer metadata chunk
p046:P1 {x-com:layout: 2col, art top-right} : skip layout-only chunk
p046:P2 पराजितः अभवत् : clean (closes DQ opened at p045:P12)
p046:P3 आं पीताम्बर : clean
p046:P4 त्यजतु भोः : clean
p046:P5 जयपालः हठस्वरेण : clean
p046:P6 पीताम्बरः यावत् : F2
p046:P7 अनन्तरं तौ : F1
p046:P8 एतं निर्णयं : clean
p046:P9 सरलः पीताम्बरः : clean
p046:P10 दायित्वम् अङ्गीकृतवान्। : clean
p046:P11 किन्तु एतत् : clean
p046:P12 कानिचन दिनानि : clean
p046:P13 पीताम्बरस्य उपरि : clean (SQ thought pair, correctly single)
p046:P14 अन्ते तेषां : clean
p046:P15 उपायानुसारं अनन्तरदिने : clean (open DQ held across {pb}{pgb: ६१}; magazine running foot stripped, folio kept)
p047:P1 {x-com:layout: 2col, art bottom full-width} : skip layout-only chunk
p047:P2 कोऽपि विक्रेतुम् : clean (closes DQ opened at p046:P15)
p047:P3 पीताम्बरः तं पुरुषम् आहूय : clean
p047:P4 श्रीमन् अहं : clean
p047:P5 केन मूल्येन : clean
p047:P6 यदि उत्तमवंशीयस्य : clean
p047:P7 पीताम्बरः तं पुरुषं जयपालस्य : clean
p047:P8 एतत् वचनं : clean
p047:P9 अनुचितम् इति : clean (open DQ held across column turn)
p047:P10 शिरः मम। : clean (closes DQ opened at p047:P9)
p047:P11 आवां न्यायाधीशस्य : F3
p047:P12 अनन्तरं जयपालः : clean
p047:P13 न्यायाधीशः जयपालम् : clean
p047:P14 न्यायाधीशस्य वचनं : clean (story ends after `कुत्रापि गतवान् च।`)
J1 p045:P6 {pb} -> p045:P7 {pc} (continues) : ok — `वृषभशकटः"` + `इति।` closes Pītāmbara's speech across the column turn
J2 p045:P12 {pb} -> p046:P2 {pc} (continues) : ok — `भवान्` + `पराजितः अभवत्" इति` one sentence across the page turn
J3 p046:P9 {pb} -> p046:P10 {pc} (continues) : ok — `रक्षणस्य च` + `दायित्वम् अङ्गीकृतवान्।` across the column turn
J4 p046:P15 {pb} -> p047:P2 {pc} (continues) : ok — `क्रीणीमः। कोऽपि विक्रेतुम् इच्छति वा?"` one open speech across the page turn
J5 p047:P9 {pb} -> p047:P10 {pc} (continues) : ok — `एतत् तु` + `शिरः मम। अहं यथा इच्छामि तथा करोमि"` across the column turn
J6 p047:P14 {pb} -> END (clean break) : ok — story ends on the last page of the issue after `कुत्रापि गतवान् च।`
