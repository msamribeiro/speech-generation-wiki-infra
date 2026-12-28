#!/usr/bin/env python3
"""Report every decimal number on a paper page that does not appear in the source PDF text.

Part of the per-paper QC (docs/ingest-protocol.md, section 6). Anything printed is a derived
difference, a rounding, a plot reading, or a number quoted from another corpus page: check each by
hand. Paper IDs and DOIs are skipped.

The peer-reviewed PDF (`raw/papers/{id}.peer-reviewed.pdf`) and the preprint (`raw/papers/{id}.pdf`)
are both searched when present.

Usage:
    .venv/bin/python scripts/ingest/numchk.py ID [--wiki-dir DIR]
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

import pypdfium2 as pdfium

ROOT = Path(__file__).resolve().parents[2]


def wiki_dir_default() -> Path:
    out = subprocess.run([sys.executable, str(ROOT / "scripts" / "resolve_wiki_dir.py")],
                         capture_output=True, text=True, check=True).stdout.strip()
    return Path(out)


def pdf_text(pid: str) -> str:
    text = ""
    for name in (f"{pid}.peer-reviewed.pdf", f"{pid}.pdf"):
        p = ROOT / "raw" / "papers" / name
        if p.exists():
            doc = pdfium.PdfDocument(str(p))
            text += "\n".join(doc[i].get_textpage().get_text_range() for i in range(len(doc)))
    return re.sub(r"\s+", " ", text).replace("−", "-").replace(",", "")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("id")
    ap.add_argument("--wiki-dir", type=Path, default=None)
    args = ap.parse_args()
    wiki = args.wiki_dir or wiki_dir_default()
    pid = args.id

    page = (wiki / "papers" / f"{pid}.md").read_text()
    front, _, body = page.partition("\n---\n") if page.startswith("---") else ("", "", page)
    norm = pdf_text(pid)
    if not norm:
        print(f"no PDF text for {pid} under raw/papers/")
        return 2

    ids = set(re.findall(r"\[\[([^|\]]+)", page)) | set(re.findall(r'"(\d{4}\.\d{4,5})"', front))
    nums = set(re.findall(r"(?<![\w.])\d+\.\d+(?![\w])", front + "\n" + body))
    missing = []
    for n in sorted(nums, key=float):
        if n == pid or n in ids or re.search(rf"10\.\d+/[^\s)]*{re.escape(n)}", page) \
                or re.search(rf"(?<![\w.]){re.escape(n)}/", page):  # a DOI prefix such as 10.1007/
            continue
        variants = {n, n.lstrip("0") if n.startswith("0.") else n}
        if not any(v in norm for v in variants):
            missing.append(n)
    print(f"{len(nums)} distinct decimals, {len(missing)} not found in PDF text:")
    for n in missing:
        for m in list(re.finditer(re.escape(n), page))[:2]:
            c = m.start()
            print(f"  {n}: ...{page[max(0, c - 70):c + 30].replace(chr(10), ' ')}...")
    return 0


if __name__ == "__main__":
    sys.exit(main())
