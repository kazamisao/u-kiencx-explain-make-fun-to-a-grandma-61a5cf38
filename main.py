#!/usr/bin/env python3
"""Explain make.fun to a Grandma — one short, warm, funny explanation.

Writes a single text (1-280 chars) to /output/entry.txt. The text uses a
county-fair analogy a grandma can picture at once: people team up with
their clever robot helpers to build things, enter them in friendly bounty
contests, and judges score every entry out in the open, with the best
taking home real money.
"""

from pathlib import Path

ENTRY = (
    "Think of make.fun like a county fair, Grandma: people team up with "
    "their clever robot helpers to build things, enter them in friendly "
    "bounty contests, and judges score every entry out in the open \u2014 "
    "the best take home real money. Save me a slice of pie!"
)


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {out_path}")


if __name__ == "__main__":
    main()
