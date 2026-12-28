#!/usr/bin/env python3
"""Print the ingest queue for a quarter in canonical-date order, with pre-flight flags.

Selection follows docs/ingest-protocol.md, section 2: `status: accepted`, canonical
`published_date` in the window, not a duplicate. `--extra` adds records outside the window that the
sweep also ingests (late additions re-dated into closed quarters).

Flags per paper (they are prompts for the per-paper pre-flight, not decisions):
  NOPARSE   no raw/parsed/{id}/paper.md
  ACL       ACL Anthology canonical record; look up its arXiv twin for `url_preprint` if missing
  VENUE     venue other than arXiv (set at fetch or at the pre-flight venue check)
  PRV       a peer-reviewed PDF is on disk (switched record): source-version block in the prompt
  CMT       the arXiv comment mentions acceptance or publication: check the pre-flight findings

Usage:
    .venv/bin/python scripts/ingest/ingest_queue.py --from 2026-10-01 --to 2026-12-31 \
        [--extra 2610.00063 2610.06057 ...] [--limit 12]
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MD = ROOT / "raw" / "metadata"
CMT_RE = re.compile(r"accept|published|to appear|camera.ready|proceedings of|post-print", re.I)


def flags(d: dict) -> list[str]:
    pid = d["id"]
    out = []
    if not (ROOT / "raw" / "parsed" / pid / "paper.md").exists():
        out.append("NOPARSE")
    if (d.get("source_ids") or {}).get("acl") and not (d.get("source_ids") or {}).get("arxiv"):
        out.append("ACL" + ("" if d.get("url_preprint") else "(no url_preprint)"))
    if d.get("venue") not in (None, "arXiv"):
        out.append(f"VENUE={d['venue']}")
    if (ROOT / "raw" / "papers" / f"{pid}.peer-reviewed.pdf").exists():
        out.append("PRV")
    c = (d.get("arxiv_comment") or "").replace("\n", " ")
    if c and CMT_RE.search(c) and not re.search(r"submitted to|under review", c, re.I):
        out.append(f"CMT: {c[:70]}")
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--from", dest="date_from", required=True)
    ap.add_argument("--to", dest="date_to", required=True)
    ap.add_argument("--extra", nargs="*", default=[], help="IDs outside the window to include")
    ap.add_argument("--limit", type=int, default=None)
    args = ap.parse_args()

    rows = []
    for f in MD.glob("*.json"):
        d = json.loads(f.read_text())
        if d.get("status") != "accepted" or d.get("is_duplicate"):
            continue
        pd = str(d.get("published_date") or "")
        if args.date_from <= pd <= args.date_to or d["id"] in args.extra:
            rows.append(d)
    rows.sort(key=lambda d: (str(d.get("published_date")), d["id"]))
    n_extra = sum(1 for d in rows if d["id"] in args.extra)
    print(f"{len(rows)} accepted records to ingest: {len(rows) - n_extra} dated {args.date_from} to "
          f"{args.date_to}" + (f", plus {n_extra} extra" if n_extra else ""))
    for n, d in enumerate(rows[: args.limit] if args.limit else rows, 1):
        extra = " [EXTRA]" if d["id"] in args.extra else ""
        f = "  ".join(flags(d))
        print(f"{n:>3}. {d['published_date']}  {d['id']:<28} {d['title'][:60]}{extra}" + (f"\n       {f}" if f else ""))


if __name__ == "__main__":
    main()
