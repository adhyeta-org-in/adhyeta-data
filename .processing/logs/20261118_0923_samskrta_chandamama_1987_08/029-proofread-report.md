# Proofread report — 1987_08 / p029

## Summary
Eight findings, all held print-faithful: six apparent print slips/OCR-looking spellings (`आहारसङ्ग्रहणार्यं`, `सहस्रयोजविस्तीर्णयुतम्`, `खागो`, `असिम`, `अत्यन्तनीचाः … कुर्वीत`, `महामनेः`), one proper-name inconsistency (`मधुरपुरम्` beside `मधुपुरम्`), and one crop-uncertain glyph (`सप्पद`) already flagged by a Phase A `{x-com:}`. No encoding, sandhi, kāraka or compound defects; the orthographic scan returned zero hits and the proofread gate is green. All 52 Devanagari body chunks were read sentence by sentence for continuity; every reported-speech span is a balanced double-quote pair, the two page-turn quotes stay open across `{pb}`/`{pc}` as permitted, and all 52 joints are text-continuous. The text reads as a careful print transcription, not raw OCR output. No verdict blocks were emitted: the suspect glyphs were crop-read in Phase A, and Phase B invents no new glyph claims.

## Findings

| # | Loc | Original | Suggestion | Cat | Sev | Conf | Why |
|---|-----|----------|------------|-----|-----|------|-----|
| 1 | p029:P3 परेद्युः सूर्योदय | `आहारसङ्ग्रहणार्यं` | `आहारसङ्ग्रहणार्थम्` | OCR | likely | medium* | `-ार्यं` is not the expected purpose ending `-ार्थम्`; print form kept, held for the user. |
| 2 | p032:P2 शीघ्रम् एव | `मधुरपुरम्` | `मधुपुरम्` | CNS | likely | medium* | P1 and p030:P6 name the city `मधुपुर/मधुपुरम्`; `मधुरपुरम्` is an apparent print slip, kept as printed. |
| 3 | p033:P9 ततः पूर्वम् | `सहस्रयोजविस्तीर्णयुतम्` | `सहस्रयोजनविस्तीर्णयुतम्` | OCR | likely | medium* | `योज` alone is not the measure word; a dropped `न` is the smallest repair, print kept. |
| 4 | p033:P10 तस्य मध्यभागे | `खागो` | `खगो` | OCR | likely | medium* | Context `खागो वा मृगो वा` needs खग (bird); long `ा` is an apparent print slip, kept. |
| 5 | p034:P2 प्रक्षाल्य पुनः | `असिम` | `अस्मि` | MRP | likely | medium | `पृच्छन् असिम` is not a first-person present form; apparent misprint, kept as printed. |
| 6 | p034:P2 प्रक्षाल्य पुनः | `अत्यन्तनीचाः … कुर्वीत` | `अत्यन्तनीचः … कुर्वीत` | AGR | likely | low* | Plural nominative with a singular optative; a singular reading would agree, but print kept. |
| 7 | p034:P7 सः दिव्यपुरुषः | `सप्पद` | `सपदि` or `सद्य` | OCR | likely | low* | Phase A `{x-com:}` glyph uncertainty at 3x; no word `सप्पद`, print glyph retained. |
| 8 | p035:P12 एताः कथाः | `महामनेः` | `महामुनेः` | OCR | likely | medium* | Genitive of `महामुनि` expected after `अगस्त्याश्रमे`; apparent dropped `उ`, print kept. |

## Patterns
- Print-faithful names/spellings held rather than corrected (8 findings, especially F2, F3, F4, F8): apparent misprints and one name slip were crop-read in Phase A and are retained verbatim with a report note, per the p028 house style for this issue. No recurring correction pair or quote-sort decision was established; all reported speech uses doubles throughout.

## Unverified
- F1 `आहारसङ्ग्रहणार्यं` → `आहारसङ्ग्रहणार्थम्` (p029:P3): glyph confirmed in Phase A; only a clearer impression or an editor decision settles intent. Held with no block.
- F2 `मधुरपुरम्` → `मधुपुरम्` (p032:P2): print has both spellings, so no dictionary can decide; the city of Madhu is meant. Held with no block.
- F3 `सहस्रयोजविस्तीर्णयुतम्` (p033:P9): whether the print dropped `न` or intended a clipped compound cannot be settled from text; held with no block.
- F4 `खागो` → `खगो` (p033:P10): print long vowel confirmed in Phase A; intent unsettled, held with no block.
- F6 `अत्यन्तनीचाः … कुर्वीत` (p034:P2): tried re-segmenting as singular `अत्यन्तनीचः` (agrees) and as impersonal `कुर्वीत` (does not fix the plural); neither settles the print, held with no block.
- F7 `सप्पद` (p034:P7): the one inherited Phase A `{x-com:}` note, dispositioned here as a held glyph candidate — clause-level window (`ज्ञात्वा, सप्पद एव --- "स्वामिन्,"`) admits `सपदि` and `सद्य`, neither certain; note retained, no `{sug-}`/`{del}`/`{ins}` emitted.
- F8 `महामनेः` → `महामुनेः` (p035:P12): print reading confirmed in Phase A; intent unsettled, held with no block.

## Coverage
P1 {x-com:layout: 2col, art top full-width, title overlay bottom of art} : skip layout-only chunk
P2 # उत्तररामायणम् --- ११ : skip printed title heading
P3 परेद्युः सूर्योदय : F1
P4 मध्याह्नः जातः : clean
P5 तस्य अट्टहासवचनानि : clean
P6 कः भवान् : clean
P7 अहं दशरथमहाराजस्य : clean
P8 लवणः अट्टहासं : clean
P1 {x-com:layout: 2col, art top-left, text right column full height and left column below art} : skip layout-only chunk
P2 मम मातुलं : clean
P3 मम दृष्टिपथं : clean
P4 निरुपायः लवणः : clean
P5 उत्तरक्षणे एव : clean
P6 अनन्तरं शत्रुघ्नः : clean
P1 {x-com:layout: 2col, art bottom full-width} : skip layout-only chunk
P2 आरब्धवान् शत्रुघ्नस्य : clean
P3 पुनः द्वादशवर्षाणि : clean
P4 वाल्मीकः अर्घ्यपाद्यादिकं : clean
P5 अनुभूतवन्तः : clean
P6 प्रातःकालपर्यन्तं रामकथाश्रवणं : clean
P7 रामः महता : clean
P1 {x-com:layout: 2col, art top-left, text right column full height and left column below art} : skip layout-only chunk
P2 शीघ्रम् एव : F2
P3 भरतलक्ष्मणौ बहुदूरपर्यन्तं : clean
P4 एतदनन्तरं कदाचित् : clean
P5 तां वार्तां : clean
P6 सद्यः एव : clean
P7 अनन्तरं रामः : clean
P8 रामः विमानतः : clean
P9 तदा सः तापसः : clean
P1 {x-com:layout: 2col, art top-right, text left column full height and right column below art} : skip layout-only chunk
P2 किमपि किमपि : clean
P3 सद्यः एव : clean
P4 एवं तर्हि : clean
P5 शम्बूकस्य हननसमनन्तरम् : clean
P6 रामः ततः : clean
P7 रामः तत् : clean
P8 तस्य प्रश्नस्य : clean
P9 ततः पूर्वम् : F3
P10 तस्य मध्यभागे : F4
P11 कदाचित् अगस्त्यः : clean
P1 {x-com:layout: 2col, art top-left, text right column full height and left column below art} : skip layout-only chunk
P2 प्रक्षाल्य पुनः : F5, F6
P3 सः दिव्यपुरुषः : clean
P4 अहं विदर्भराजस्य : clean
P5 सुरथं पट्टाभिषिक्तं : clean
P6 तदा ब्रह्मा : clean
P7 सः दिव्यपुरुषः तत्र : F7
P1 {x-com:layout: 2col, art bottom full-width} : skip layout-only chunk
P2 तेन दत्तम् : clean
P3 तां कथां : clean
P4 कृतयुगे मनुचक्रवर्ती : clean
P5 शुक्राचार्यस्य अरजा : clean
P6 अरजां दृष्टवा : clean
P7 तथापि चण्डः : clean
P8 यदा चण्डः : clean
P9 तदा शुक्राचार्यः : clean
P10 तस्य शापस्य : clean
P11 गुरोः शापप्रभावेण : clean
P12 एताः कथाः : F8
J1 p029:P3 {pb} -> p029:P4 fresh (clean break) : ok
J2 p029:P4 {pb} -> p029:P5 fresh (clean break) : ok
J3 p029:P5 {pb} -> p029:P6 fresh (clean break) : ok
J4 p029:P6 {pb} -> p029:P7 fresh (clean break) : ok
J5 p029:P7 {pb} -> p029:P8 fresh (clean break) : ok
J6 p029:P8 {pb} -> p030:P2 {pc} (continues) : ok
J7 p030:P2 {pb} -> p030:P3 fresh (clean break) : ok
J8 p030:P3 {pb} -> p030:P4 fresh (clean break) : ok
J9 p030:P4 {pb} -> p030:P5 fresh (clean break) : ok
J10 p030:P5 {pb} -> p030:P6 fresh (clean break) : ok
J11 p030:P6 {pb} -> p031:P2 {pc} (continues) : ok
J12 p031:P2 {pb} -> p031:P3 fresh (clean break) : ok
J13 p031:P3 {pb} -> p031:P4 fresh (clean break) : ok
J14 p031:P4 {pb} -> p031:P5 {pc} (continues) : ok
J15 p031:P5 {pb} -> p031:P6 fresh (clean break) : ok
J16 p031:P6 {pb} -> p031:P7 fresh (clean break) : ok
J17 p031:P7 {pb} -> p032:P2 {pc} (continues) : ok
J18 p032:P2 {pb} -> p032:P3 fresh (clean break) : ok
J19 p032:P3 {pb} -> p032:P4 fresh (clean break) : ok
J20 p032:P4 {pb} -> p032:P5 fresh (clean break) : ok
J21 p032:P5 {pb} -> p032:P6 fresh (clean break) : ok
J22 p032:P6 {pb} -> p032:P7 fresh (clean break) : ok
J23 p032:P7 {pb} -> p032:P8 fresh (clean break) : ok
J24 p032:P8 {pb} -> p032:P9 fresh (clean break) : ok
J25 p032:P9 {pb} -> p033:P2 {pc} (continues) : ok
J26 p033:P2 {pb} -> p033:P3 fresh (clean break) : ok
J27 p033:P3 {pb} -> p033:P4 fresh (clean break) : ok
J28 p033:P4 {pb} -> p033:P5 fresh (clean break) : ok
J29 p033:P5 {pb} -> p033:P6 fresh (clean break) : ok
J30 p033:P6 {pb} -> p033:P7 fresh (clean break) : ok
J31 p033:P7 {pb} -> p033:P8 fresh (clean break) : ok
J32 p033:P8 {pb} -> p033:P9 fresh (clean break) : ok
J33 p033:P9 {pb} -> p033:P10 fresh (clean break) : ok
J34 p033:P10 {pb} -> p033:P11 fresh (clean break) : ok
J35 p033:P11 {pb} -> p034:P2 {pc} (continues) : ok
J36 p034:P2 {pb} -> p034:P3 fresh (clean break) : ok
J37 p034:P3 {pb} -> p034:P4 fresh (clean break) : ok
J38 p034:P4 {pb} -> p034:P5 {pc} (continues) : ok
J39 p034:P5 {pb} -> p034:P6 fresh (clean break) : ok
J40 p034:P6 {pb} -> p034:P7 fresh (clean break) : ok
J41 p034:P7 {pb} -> p035:P2 fresh (clean break) : ok
J42 p035:P2 {pb} -> p035:P3 fresh (clean break) : ok
J43 p035:P3 {pb} -> p035:P4 fresh (clean break) : ok
J44 p035:P4 {pb} -> p035:P5 fresh (clean break) : ok
J45 p035:P5 {pb} -> p035:P6 {pc} (continues) : ok
J46 p035:P6 {pb} -> p035:P7 fresh (clean break) : ok
J47 p035:P7 {pb} -> p035:P8 fresh (clean break) : ok
J48 p035:P8 {pb} -> p035:P9 fresh (clean break) : ok
J49 p035:P9 {pb} -> p035:P10 fresh (clean break) : ok
J50 p035:P10 {pb} -> p035:P11 fresh (clean break) : ok
J51 p035:P11 {pb} -> p035:P12 fresh (clean break) : ok
J52 p035:P12 {pb} -> END (clean break) : ok
