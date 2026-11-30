#!/usr/bin/env python3
"""Proofreading oracle: Devanagari text -> kosha -> bheda check triage.

Usage:
  python3 .agents/tools/bheda_check.py TEXT [--draft stems.tsv]
      [--out report.md] [--json] [--amd]

TEXT is a Devanagari story file. With --amd, `{...}` AMD blocks are
stripped first with the AMD linter's deblock (never feed blocks
to the engine). Otherwise the file is read as plain text.

The master stems live at morph/stems.tsv (+ morph/roots.tsv) when
present; --draft layers a per-task file over the master (bheda takes
repeatable --stems). Drafts start life failing: run `bheda data
validate` before every build.

Tokenisation: split on whitespace, strip edge punctuation (including
ASCII quote marks from '...' speech), but keep the word-internal
avagraha: `ko'pi` must survive, `'nagaramArge` and `kuryAt'` must not.
The `next` field carries the first SLP1 sound of the following token so
right-edge sandhi shapes resolve. Never hand-type SLP1; kosha owns it.

Output is a triage report on stdout (or --out): VALID share plus the
residual UNKNOWN list. --json emits the raw per-token records instead.
UNKNOWN is triage input, not a verdict: own typo, missing stem row,
engine gap, or genuine defect, in that order.
"""
import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
MASTER_STEMS = REPO / "morph" / "stems.tsv"
MASTER_ROOTS = REPO / "morph" / "roots.tsv"

WORD_CH = re.compile(r"[A-Za-z']")


def tokenize(slp1_text):
    raw = slp1_text.split()
    toks = []
    for w in raw:
        w = w.strip("'\"`()[]{}.,;:!?—–-")
        w = w.strip("'")
        if not w or not WORD_CH.search(w):
            continue
        if not re.fullmatch(r"[A-Za-z']+", w):
            continue
        toks.append(w)
    return toks


def run(cmd, **kw):
    p = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if p.returncode != 0:
        sys.stderr.write(p.stderr or f"command failed: {cmd}\n")
        sys.exit(1)
    return p


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("text", help="Devanagari story file")
    ap.add_argument("--draft", default=None, help="per-task stems.tsv")
    ap.add_argument("--out", default=None, help="write report here")
    ap.add_argument("--json", action="store_true", help="raw records")
    ap.add_argument("--amd", action="store_true", help="strip {...} AMD blocks (deblock)")
    ap.add_argument("--skip-headings", action="store_true", help="drop # heading lines (titles leak into triage as one-per-file noise)")
    ap.add_argument("--bfd", default=None, help="reuse this BFD, skip build")
    args = ap.parse_args(argv)

    if args.amd:
        sys.path.insert(0, str(REPO / ".agents" / "tools"))
        from amd_lint import deblock, split_story_pages
        pages, _ = split_story_pages(args.text)
        plain = "\n".join(deblock(c["text"]) for _, chs in pages for c in chs)
    else:
        plain = Path(args.text).read_text(encoding="utf-8")

    tmp = Path("/tmp") / f"bheda_check_{os.getpid()}"
    tmp.mkdir(exist_ok=True)
    slp1_path = tmp / "text.slp1.txt"
    in_path = tmp / "text.deva.txt"
    in_path.write_text(plain, encoding="utf-8")
    slp1_path.write_text(
        run(["kosha", "translit", "--file", str(in_path)]).stdout,
        encoding="utf-8")

    slp1_text = slp1_path.read_text(encoding="utf-8")
    if args.skip_headings:
        slp1_text = "\n".join(l for l in slp1_text.splitlines() if not l.lstrip().startswith("#"))
    toks = tokenize(slp1_text)
    # No `next` field: print keeps pausal shapes (rAkzasaH before any
    # sound) where connected prose would sandhi them (rAkzaso y-). Sending
    # `next` demands the sandhi'd shape and turns correct print UNKNOWN.
    # Only set `next` for normalised text that applies external sandhi.
    recs = [{"kind": "WORD", "text": t} for t in toks]
    words_path = tmp / "words.jsonl"
    words_path.write_text(
        "\n".join(json.dumps(r) for r in recs) + "\n", encoding="utf-8")

    if args.bfd:
        bfd = args.bfd
        sources = [bfd]
    else:
        stems = []
        if MASTER_STEMS.exists():
            stems.append(str(MASTER_STEMS))
        if args.draft:
            stems.append(args.draft)
        if not stems:
            sys.stderr.write("no stems: morph/stems.tsv missing and no --draft\n")
            sys.exit(1)
        for s in stems:
            run(["bheda", "data", "validate", "--stems", s])
        bfd = str(tmp / "task.bfd")
        cmd = ["bheda", "build"]
        for s in stems:
            cmd += ["--stems", s]
        roots = str(MASTER_ROOTS)
        if MASTER_ROOTS.exists() and len(MASTER_ROOTS.read_text(
                encoding="utf-8").strip().splitlines()) > 1:
            cmd += ["--roots", roots]
        run(cmd + ["-o", bfd])
        sources = stems

    with open(str(words_path), encoding="utf-8") as f:
        out = run(["bheda", "check", "--forms", bfd, "--json"], stdin=f).stdout
    records = [json.loads(l) for l in out.splitlines() if l.strip()]

    if args.json:
        text = "\n".join(json.dumps(r, ensure_ascii=False) for r in records)
    else:
        n = len(records)
        unk = [r["text"] for r in records if r.get("status") != "VALID"]
        lines = [f"# bheda triage: {args.text}", "",
                 f"tokens: {n}, VALID: {n - len(unk)}, "
                 f"UNKNOWN: {len(unk)}",
                 f"sources: {', '.join(sources)}", "",
                 "## UNKNOWN (triage input, not verdicts)", ""]
        lines += [f"- {t}" for t in unk]
        text = "\n".join(lines) + "\n"
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
