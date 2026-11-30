#!/usr/bin/env python3
"""Coverage join: word-frequency list -> kosha -> bheda check triage.

Usage:
  python3 .agents/tools/words_coverage.py <words.tsv> [--bfd PATH] [--out report.tsv]

<words.tsv> is `word <TAB> total <TAB> docs` per line, as produced by
`tools/words_tsv.py` (MD sources) or `adhyeta publish` gen/words.tsv
(SXML sources; run publish on a subset root and read the kept build
dir's gen/words.tsv — the link gate may fail on a partial root, the
word list is still emitted).

Each distinct word goes through bheda check once (no per-file
re-parsing): output is `word <TAB> total <TAB> docs <TAB> status
[<TAB> lemma[/pos]]`, UNKNOWN-first ordered. Sort残留 by total for the
master-seed priority list; group UNKNOWN lemmas-less rows for the
engine filing. Reads the master BFD by default (morph/stems.tsv at
the repo root); pass --bfd to reuse a prebuilt one.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
MASTER_STEMS = REPO / "morph" / "stems.tsv"


def run(cmd, **kw):
    p = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if p.returncode != 0:
        sys.stderr.write((p.stderr or f"command failed: {cmd}") + "\n")
        sys.exit(1)
    return p


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("words", help="words.tsv: word<TAB>total<TAB>docs")
    ap.add_argument("--bfd", default=None, help="reuse this BFD")
    ap.add_argument("--out", default=None, help="write report here")
    ap.add_argument("--chunk", type=int, default=1000, help="words per bheda check call (bheda accumulates batch results in memory; keep this small)")
    args = ap.parse_args(argv)

    rows = []
    for ln in Path(args.words).read_text(encoding="utf-8").splitlines():
        parts = ln.rstrip("\n").split("\t")
        if len(parts) < 3 or not parts[0].strip():
            continue
        try:
            rows.append((parts[0], int(parts[1]), int(parts[2])))
        except ValueError:
            continue

    tmp = Path("/tmp") / "words_coverage"
    tmp.mkdir(exist_ok=True)
    deva_path = tmp / "words.deva.txt"
    deva_path.write_text("\n".join(w for w, _, _ in rows) + "\n",
                         encoding="utf-8")
    slp1 = run(["kosha", "translit", "--file", str(deva_path)]).stdout
    slp1_words = [l.strip() for l in slp1.splitlines()]
    if len(slp1_words) != len(rows):
        sys.stderr.write("kosha line count changed (%d words in, %d lines out); aborting (line-based tool, blank-line drift?)\n" % (len(rows), len(slp1_words)))
        sys.exit(1)

    words_path = tmp / "words.jsonl"
    words_path.write_text("\n".join(json.dumps({"kind": "WORD", "text": w}) for w in slp1_words) + "\n", encoding="utf-8")

    if args.bfd:
        bfd = args.bfd
    else:
        if not MASTER_STEMS.exists():
            sys.stderr.write("no master stems and no --bfd\n")
            sys.exit(1)
        run(["bheda", "data", "validate", "--stems", str(MASTER_STEMS)])
        bfd = str(tmp / "words.bfd")
        run(["bheda", "build", "--stems", str(MASTER_STEMS), "-o", bfd])

    status = {}
    all_recs = [json.loads(l) for l in words_path.read_text(encoding="utf-8").splitlines() if l.strip()]
    for i in range(0, len(all_recs), args.chunk):
        chunk = all_recs[i:i + args.chunk]
        p = subprocess.run(["bheda", "check", "--forms", bfd, "--json"], input="\n".join(json.dumps(r) for r in chunk) + "\n", capture_output=True, text=True)
        if p.returncode != 0:
            sys.stderr.write((p.stderr or "bheda check failed on chunk %d" % i) + "\n")
            sys.exit(1)
        for ln in p.stdout.splitlines():
            if not ln.strip():
                continue
            r = json.loads(ln)
            ans = r.get("analyses", [])
            extra = ""
            if ans:
                a = ans[0][0]
                extra = (a.get("lemma") or "?") + "/" + (a.get("pos") or "?")
            status[r.get("text")] = (r.get("status", "?"), extra)

    lines = []
    for (w, total, docs), s in zip(rows, slp1_words):
        st, extra = status.get(s, ("ERROR", ""))
        lines.append((st != "VALID", -total, w, total, docs, st, extra))
    lines.sort(key=lambda r: (r[0], r[1]))
    text = "\n".join("\t".join(str(c) for c in (w, t, d, st, extra)) for _, _, w, t, d, st, extra in lines) + "\n"
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
