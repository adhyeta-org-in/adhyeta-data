---
name: sanskrit-proofread
description: Proofread Devanagari Sanskrit text with a mechanical scan plus the kosha/bheda morphology oracle, and report errors with location, fix, category and confidence, without silently rewriting. Use for any Sanskrit prose or verse proofreading task. Chandamama house style (blocks, gates, quote eras) lives in chandamama-proofread, which calls this skill for its oracle and grammar passes.
---

# Sanskrit proofreading (bheda oracle)

Proofreads Sanskrit narrative prose and the occasional embedded verse. The deliverable is a **findings report**, not a rewritten text, unless the user explicitly asks for a corrected version.

## Principles

1. **Report, don't rewrite.** Sanskrit has real variation (ārṣa forms, optional sandhi, editorial conventions). Return each suspected error as a finding with a suggestion, a category and a confidence level. Never silently normalise the text.
2. **`VALID` is not `right`.** bheda returns every formally licensed analysis of a token: licensed means derivable from the stems file under the recorded rules. It does not mean attested, or the right reading in context. A VALID token can still be the wrong word; an UNKNOWN token can still be correct print (lexicon gap, engine gap). Judge, then report.
3. **Cheap passes first.** Mechanical and orthographic problems are the most frequent errors in scanned stories and the most certain. Grammar comes after.
4. **Stay in Devanagari.** Quote and suggest in Devanagari. SLP1 is a compute value: engine JSON is SLP1, prose and suggestions are Devanagari (or IAST where the user works in it). Never hand-type SLP1 transliteration; always produce it with `kosha translit`.
5. **Confidence over bluffing.** If the oracle and the references cannot settle a form, mark it `unverified` and say what would settle it.

## Master and draft stems

Stems are universal, not story-specific. The checked-in master lives at `morph/stems.tsv` (plus `morph/roots.tsv`, usually near-empty since verb roots ship built in); every validated row carries provenance in `etym` or `notes` (which text attested it). The format authority is the version-pinned author guide shipped in the binary — `bheda data guide stems` (or `roots`) prints the exact contract the installed engine enforces, including the paradigm table and `strI` values. Read it before authoring rows; this skill states policy, not format. bheda accepts repeatable `--stems`, so a run layers the master under a per-task draft:

`bheda build --stems morph/stems.tsv --stems /tmp/<task>.tsv -o /tmp/<task>.bfd`

If the master does not exist yet (pre-seed pilot), build from the draft alone: `bheda build --stems /tmp/<task>.tsv -o /tmp/<task>.bfd` — one `--stems` file satisfies the build.

New rows start in the draft. When the draft validates and the findings are adjudicated, promote its rows to master (dedupe on row identity: surface, components, samAsa, gender, paradigm, strI). Prioritise with `python3 tools/words_tsv.py <srcdir> <out>`: most frequent uncovered words first. Common nouns and adjectives belong in master; keep house rules for the never-ending tail (proper names, compounds) in the skill's promotion notes, not in per-task memory.

## Workflow

### Step 0: Intake

Establish: register (strict classical prose, quoted verse where metre may license ārṣa forms, or mixed), origin (OCR print, typed text, translation — translations carry calques, see `.agents/refs/sanskrit/prose-checks.md`), and whether the user wants a report only (default) or also a corrected text.

### Step 1: Mechanical scan

Run the shared scanner (stdlib only) on the story text, never on documentation or mixed English notes:

```
python3 .agents/tools/scan.py orth story.txt
```

It emits JSON findings for orphan/stacked vowel signs, full stops or Latin look-alikes standing for danda, other-script glyphs, Hindi-only letters, ZWJ/ZWNJ, replacement characters, and verse-like lines. Treat every hit as a hypothesis and confirm against context, then read `.agents/refs/sanskrit/ocr-and-orthography.md` for the pass the scanner cannot do (confusable letters, dropped halant or anusvāra). Scanner `severity` is triage priority, not the verdict; re-judge every finding under `.agents/refs/sanskrit/error-taxonomy.md`.

### Step 2: Oracle run

Prefer the wrapper — it owns tokenisation, transliteration, the build and the triage format:

`python3 .agents/tools/bheda_check.py <story> [--amd] [--draft /tmp/<task>.tsv] [--out triage.md]`

The manual procedure below is what the wrapper implements; follow it only when the wrapper cannot run.

1. Strip markup to plain text first (for Chandamama files, deblock with the linter's `deblock`; never feed `{...}` blocks to the engine).
2. `kosha translit --file story.txt` to SLP1. Never normalise an anusvāra before analysis; that destroys OCR evidence.
3. Tokenise on whitespace (spaces and punctuation are the caller's segmentation; each WORD token is analysed independently) into JSONL `{"kind":"WORD","text":"..."}` records. Strip punctuation but keep the avagraha (`'`): stripping `ko'pi` to `koipi` destroys a correct `kaH + api` split. Where a token's right-edge sandhi shape depends on the next word, set the `next` field to the first SLP1 sound of the following token. Leave `next` unset for print-faithful text: print keeps pausal shapes (`rAkzasaH` before any sound) where connected prose would sandhi them, so a set `next` demands a shape the print never has and turns correct words UNKNOWN. `next` is only for normalised text that applies external sandhi.
4. Build the BFD (master + draft, §Master) and run `bheda check --forms <task>.bfd --json`.
5. Read summary counts first: the VALID share measures lexicon coverage, not text correctness.

### Step 3: Stems loop

Every UNKNOWN is one of four things, in this order: (a) your typo in the draft (check Devanagari→SLP1 first — `lagu` for `laGu` parses as nothing and blames the engine); (b) a missing stem row — author it (`bheda data validate --stems` before every build; `strI` is mandatory, `+`-chain members must each resolve); (c) a missing built-in or engine rule — record it in the known-gaps list, never work around it with a fake row; (d) a genuine text defect. Rebuild and re-run after (b); the residual UNKNOWN list is the triage input, not the report.

### Step 4: Interpret each token

- A one-pada analysis is a whole word. Multiple padas mean a fused phrase or samāsa — read each pada's lemma, pos and feats.
- Never collapse to the first analysis: outputs are deterministic but unranked, and duplicates are removed while formally distinct readings are all kept (`eva` carries a verb reading beside the particle; that is by design, not a bug).
- A diagnostic or empty analysis means no parse exists; use it with the context to decide the category (OCR, orthography, morphology, sandhi).
- Known-gap classes (recheck against the bheda version in use; the list shrinks as the engine moves). Rulings from the bheda developer on the p025 report live in `.scratch/bheda_gap_p025/bheda-gap-report-p025.md` with the p052 addendum — do not re-derive them. Standing dispositions at engine v1: avyaya holes (`sma`, `cet`, `yugapat`, `uccEH`, `anantaraM`, `SanEH`), fused indefinites (`kaScana`, `kecana`), lyap of gam, `apa`+`Ikz` sandhi, `tas`-taddhita, partial `sarva` paradigm, and finite `muc` were all open at engine v1 format 7 — record, never work around with fake rows. Landed in the engine during the 1985_01 pilot (re-verify if the binary changed): avyaya rows (`sma`, `cet`, `yugapat`, `uccEH`, `anantaraM`, `SanEH`), fused indefinites (`kaScana`, `kecana`), lyap of gam (`Agatya`), `a`+`I`/`U` sandhi (`apekzate`), `sarva` gen.pl cells (needs the caller `sarva mfn / sarva` row too). Still pending: `tas`-taddhita (`vfkzataH`), `nUm` for muc (`muYcAmi`, `muYcatu`), Ṇic+ktavatu (`leKitavAn`). Caller-side: `sarva mfn / sarva` stem row, neuter-final `+` chains (add members + chain; gender/paradigm inherit from the last member). Non-bugs: `aIkzat` is correctly UNKNOWN (īkṣ is ātmanepada-only; the laṅ form is `aIkzata`, VALID); `muYcasva` parsing as a verb is a false friend from a different root (`muYc` 1 ātm), not evidence that `muc` 6 ubh works.

### Step 5: Grammar pass

Word-level, sandhi, morphology and syntax per `.agents/refs/sanskrit/prose-checks.md` (category codes and severity in `error-taxonomy.md`). Look hardest at proper nouns (they must spell consistently across the whole text) and at words that are valid but implausible in context — the signature of OCR substitution. An illicit ending in prose is likely a typo; in verse, check the metre before touching it.

### Step 6: Verse (only if present)

Verses are usually the lines ending in `॥`. Extract only the verse lines and run `python3 .agents/tools/scan.py meter verse.txt`, then follow `.agents/refs/sanskrit/verse.md`. Do not run the meter scanner on prose, and never claim a metre from the scanner alone.

### Step 7: Report

Compile findings per `.agents/refs/sanskrit/report-format.md`: a short summary (counts, the systematic problems, what could not be verified), findings sorted by position, patterns folded (one example per pattern), held items under `Unverified`. Cap the main list at about 40 findings for long texts. Append the oracle appendix: BFD sources and build hash, VALID/UNKNOWN counts, the draft rows added with provenance, and the residual UNKNOWN list with a disposition per item (text defect, lexicon promoted, engine gap with repro reference).

## Do not

- Do not rewrite the text; report findings. Corrections travel through the caller's own channel (verdict blocks, accepted-text edits).
- Do not normalise anusvāras, sandhi openness, or house spellings to make the oracle happy; log variants as variants.
- Do not write SLP1 labels into prose or suggestions.
- Do not work around an engine gap with a fake stem row; record it and move on.
- Do not convert the whole text to another script in the output.
- Do not use web references as primary evidence where the oracle speaks; use them (Heritage, Cologne dictionaries, DCS) only for what the oracle cannot settle, and mark the rest `unverified`.
