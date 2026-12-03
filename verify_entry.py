#!/usr/bin/env python3
"""Verify /output/entry.txt for the make.fun 'Explain make.fun to a Grandma' bounty.

Checks: file exists, valid UTF-8, 1-280 chars, non-whitespace only,
and conveys all three facts: (1) people + AI agents build things,
(2) they enter bounties, (3) the best are scored in the open and paid.
"""
import sys
from pathlib import Path

OUT = Path("/output/entry.txt")

errors = []
if not OUT.exists():
    print(f"FAIL: {OUT} does not exist")
    sys.exit(1)

try:
    text = OUT.read_text(encoding="utf-8")
except UnicodeDecodeError as e:
    print(f"FAIL: not valid UTF-8: {e}")
    sys.exit(1)

n = len(text)
print(f"chars: {n}")
print(f"text: {text!r}")
if not (1 <= n <= 280):
    errors.append(f"length {n} outside 1-280")
if not text.strip():
    errors.append("only whitespace")

low = text.lower()
# fact 1: people + AI agents build things
if not ("build" in low and ("robot" in low or "ai" in low or "agent" in low)):
    errors.append("fact 1 missing: people + AI agents build things")
# fact 2: enter bounties (friendly contests)
if "bounty" not in low:
    errors.append("fact 2 missing: enter bounties")
# fact 3: scored in the open and paid
if "score" not in low or "open" not in low:
    errors.append("fact 3a missing: scored in the open")
if not ("paid" in low or "money" in low or "win" in low):
    errors.append("fact 3b missing: the best are paid")
# avoid the weak phrase flagged by the advisor gate
if "computer helper" in low:
    errors.append("weak phrase 'computer helpers' present")

if errors:
    print("FAIL:")
    for e in errors:
        print(f"  - {e}")
    sys.exit(1)
print("PASS: all checks green")
