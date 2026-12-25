#!/usr/bin/env python3
"""Entry: One Bowl, Five Minutes — Best High-Protein Snack.

Writes one recipe line (180 characters or fewer) to
/output/entry.txt. Everyday fridge ingredients, no cooking,
creamy-crunchy-spicy contrast, protein named up front in spirit.
Offline, deterministic, standard library only.
"""

import hashlib
import os
import sys

LINE = (
    "Spoon Greek yogurt into a bowl, top with a tuna pouch, diced "
    "cucumber, cherry tomatoes, chili crisp, lemon and crushed "
    "peanuts: creamy, crunchy, spicy, ~35g protein, zero cooking."
)
MAX_CHARS = 180


def check(line):
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert "\n" not in line and line == line.strip()
    assert "  " not in line
    for needle in ("Greek yogurt", "tuna", "35g protein", "zero cooking"):
        assert needle in line, needle


def main():
    check(LINE)
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    data = LINE.encode("utf-8")
    with open(out, "wb") as fh:
        fh.write(data)
    with open(out, "rb") as fh:
        assert fh.read() == data
    print(len(LINE), "chars", hashlib.sha256(data).hexdigest())
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
