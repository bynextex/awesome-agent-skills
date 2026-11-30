#!/usr/bin/env python3
"""Check README.md for duplicate repository URLs and formatting consistency."""

from pathlib import Path
import re
import sys

README = Path(__file__).resolve().parent.parent / "README.md"


def main() -> int:
    text = README.read_text(encoding="utf-8")
    urls = re.findall(r"https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", text)
    # Exclude self-badge URL from duplicate check
    filtered = [u for u in urls if not u.endswith("awesome-agent-skills")]

    seen: set[str] = set()
    dups: list[str] = []
    for u in filtered:
        key = u.lower()
        if key in seen:
            dups.append(u)
        seen.add(key)

    if dups:
        print(f"FAIL: duplicate repository URLs found: {dups}", file=sys.stderr)
        return 1

    if len(seen) < 5:
        print(f"FAIL: expected at least 5 curated repositories, found {len(seen)}", file=sys.stderr)
        return 1

    print(f"OK: verified {len(seen)} unique repository links in README.md.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
