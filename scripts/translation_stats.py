#!/usr/bin/env python3
"""Report Arabic translation coverage for erpnext/locale/ar.po.

Standard-library only so it can run in CI without extra installs.

Usage:
    python scripts/translation_stats.py
    python scripts/translation_stats.py --min-coverage 99.9
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

DEFAULT_PO = Path(__file__).resolve().parent.parent / "erpnext" / "locale" / "ar.po"


def parse_entries(text: str) -> list[list[str]]:
    entries: list[list[str]] = []
    current: list[str] = []
    for line in text.replace("\r\n", "\n").split("\n"):
        if line.strip() == "":
            if current:
                entries.append(current)
                current = []
        else:
            current.append(line)
    if current:
        entries.append(current)
    return entries


def extract(entry: list[str], key: str) -> str:
    """Concatenate the quoted string(s) of a msgid/msgstr field."""
    parts: list[str] = []
    active = False
    prefix = key + " "
    for line in entry:
        if line.startswith(prefix):
            active = True
            parts.append(line[len(prefix):].strip())
        elif active and line.startswith('"'):
            parts.append(line.strip())
        elif line.startswith('"') and active:
            parts.append(line.strip())
        elif active and not line.startswith('"'):
            active = False
    value = ""
    for part in parts:
        part = part.strip()
        if part.startswith('"') and part.endswith('"'):
            part = part[1:-1]
        value += part
    return value


def stats(po_path: Path) -> dict[str, int]:
    text = po_path.read_text(encoding="utf-8")
    translated = untranslated = fuzzy = obsolete = 0
    for entry in parse_entries(text):
        if entry[0].startswith("#~"):
            obsolete += 1
            continue
        if not any(line.startswith("msgid ") for line in entry):
            continue
        msgid = extract(entry, "msgid")
        has_plural = any(line.startswith("msgid_plural") for line in entry)
        if msgid == "" and not has_plural:
            continue  # PO header block
        is_fuzzy = any(line.startswith("#,") and "fuzzy" in line for line in entry)
        msgstr = extract(entry, "msgstr")
        if is_fuzzy:
            fuzzy += 1
        elif msgstr.strip() == "":
            untranslated += 1
        else:
            translated += 1
    total = translated + untranslated + fuzzy
    return {
        "total": total,
        "translated": translated,
        "untranslated": untranslated,
        "fuzzy": fuzzy,
        "obsolete": obsolete,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("po", nargs="?", type=Path, default=DEFAULT_PO)
    parser.add_argument(
        "--min-coverage",
        type=float,
        default=0.0,
        help="Fail (exit 1) if translated coverage is below this percentage.",
    )
    args = parser.parse_args()

    if not args.po.exists():
        print(f"error: file not found: {args.po}", file=sys.stderr)
        return 2

    s = stats(args.po)
    coverage = (s["translated"] / s["total"] * 100.0) if s["total"] else 0.0
    print(f"file:          {args.po}")
    print(f"total:         {s['total']}")
    print(f"translated:    {s['translated']}")
    print(f"untranslated:  {s['untranslated']}")
    print(f"fuzzy:         {s['fuzzy']}")
    print(f"obsolete:      {s['obsolete']}")
    print(f"coverage:      {coverage:.4f}%")

    if args.min_coverage and coverage < args.min_coverage:
        print(
            f"error: coverage {coverage:.4f}% is below required {args.min_coverage:.4f}%",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
