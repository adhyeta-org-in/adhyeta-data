# Oracle notes (version-pinned working notes, not procedure)

Verified against bheda engine v1 / format 7, master stems @137 rows,
2026-11-28. Re-verify every claim here when the binary changes; the
skill treats this file as triage input, not truth. Full repros live in
the pilot reports (`.scratch/bheda_experiments/`, ignored by version
control).

## Triage order (worked pattern)

Every UNKNOWN is one of four things, in this order: (a) your own typo
in the draft — check Devanagari→SLP1 first (a घ/ga confusion parses as
nothing and blames the engine); (b) a missing stem row; (c) a missing
built-in or engine rule; (d) a genuine text defect.

## Landed gaps (no action)

Avyaya rows, fused indefinites, gam-lyap plus lyap generality, `a`+`I`/`U`
sandhi, `sarva` gen.pl, `tas`-taddhita, muc `nUm`, passive, asmad gen.pl,
neuter `anyat`, finite `jAnAmi`.

## Pending gaps (record, never work around with fake rows)

- Ṇic+ktavatu (`leKitavAn` UNKNOWN).
- `pati`/`pitf` paradigms: `patyuH`, `patnyAH`, `pituH`, `pitarO` fail
  under every candidate paradigm the validator names.

## Caller-side patterns (encode as stems, not engine issues)

- `sarva mfn / sarva` stem row (other cases parse from it).
- Neuter-final `+` chains: add members + chain; gender/paradigm inherit
  from the last member.
- mahat-class rows (`mahat mfn / at / NIp` covers `mahAn`/`mahatI`;
  bfhant-class follows the same shape).

## False friends (do not cite as evidence the engine works)

- `aIkzat` is correctly UNKNOWN: īkṣ is ātmanepada-only; the laṅ form
  is `aIkzata`.
- `muYcasva` parsing as a verb comes from a different root (`muYc`
  1 ātm), so it is not evidence that `muc` works.

## Row-shape lessons (verified)

- Ambiguous-paradigm errors are instructions: `one_of` names the
  candidates; `rAjan` wants `anj` (full class incl. ñ-forms and chain
  membership), not `an` (drops both). I-final feminines split by shape:
  `rAtri`/`BUmi`-type short stems take `i`, `rAjYI`/`patnI`-type
  (conjunct + long I) take `I` — the validator decides, not the author.
- Chain members resolve within one `--stems` file (or to built-ins),
  never across files: a draft chain with master-side members fails
  `unresolved_member`. Repeat member rows in the draft, or keep chains
  in master.
