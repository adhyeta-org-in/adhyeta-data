# Skills index

## Skills (`.agents/skills`)

- `chandamama-issue` — run a full Sanskrit Chandamama issue from PDF to gated story files and proofread reports: dispatch one story-agent per range (Phase A transcription then Phase B proofreading), collect reports, verify counts, compile on user nod.
- `chandamama-extract` — transcribe one Sanskrit Chandamama story range from scan images into a single print-faithful story file. Phase A, images open.
- `chandamama-proofread` — proofread one transcribed story file: rule on every candidate from text, house style, and story sense. Phase B, images closed.
- `chandamama-compile` — apply accepted verdicts to final story files and re-gate. Depends on `chandamama-issue`: run only after its proofread reports are accepted (user supplies ISSUE, RUN, accepted START list).
- `sanskrit-proofread` — generic Sanskrit proofreading with the kosha/bheda oracle: mechanical scan, master+draft stems loop, grammar pass, findings report. Called by `chandamama-proofread` for its oracle and grammar passes.

## Refs (`.agents/refs`)

Reference material, not skills: read by path whenever a skill points at it, never invoked.

- `amd-blocks.md` — the closed `{...}` block vocabulary (form and meaning) shared by the Chandamama skills.
- `chandamama/1984_04/` — example story: scan JPGs plus the Phase A (`p01.extract.md`) and Phase B (`p01.proofread.md`) story files, versioned with the skills.
- `sanskrit/` — generic Sanskrit proofreading references (`error-taxonomy`, `prose-checks`, `ocr-and-orthography`, `report-format`, `verse`, `oracle-notes`) shared by `sanskrit-proofread` and `chandamama-proofread`. `oracle-notes` is version-pinned working notes (re-verify on engine change), not procedure.

## Tools (`.agents/tools`)

Shared scripts, invoked by path from any skill — never reach into another skill's directory. Flat namespace; house-specific behaviour arrives via flags, not subdirectories:

- `amd_lint.py` — AMD container linter: `--phase extract|proofread` gates, `--refresh-joints`, `--house-words` for house furniture.
- `scan.py` — content scanner: orthography (`orth`) and meter (`meter`); stdlib only, format-agnostic.
- `bheda_check.py` — proofreading oracle: AMD deblock, `kosha translit`, quote-aware tokenise, master+draft BFD build, `bheda check --json` triage. Used by `sanskrit-proofread` Step 2.
- `render.py` — PDF to scan-JPG renderer (`<pdf> <outdir> [--dpi N]`); houses pass their own paths.
