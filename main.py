#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Grilled Cheese Sandwich.

Writes a single line (200 characters or fewer) to /output/entry.txt
for the make.fun judge: bread, cheese blend, fat on the crust, low
and slow timing, and the one trick worth remembering — here, a brief
freeze so the crust crisps before the cheese can escape.
"""

import os

LINE = (
    "Thick shokupan, 40g low-moisture mozzarella + 30g aged cheddar "
    "edge-to-edge; freeze 10 minutes, salted butter outside, griddle "
    "low at 150°C for 3½ minutes a side—shattering crust, no cheese escape."
)

# Every element the judge brief asks for, checked before writing.
REQUIRED = ("shokupan", "mozzarella", "cheddar", "butter", "150°C",
            "minutes a side", "freeze")


def check(line):
    assert 1 <= len(line) <= 200, f"{len(line)} characters, over the 200 cap"
    assert "\n" not in line, "the recipe must be one line"
    for term in REQUIRED:
        assert term in line, f"missing {term!r}"
    line.encode("utf-8")  # the gate reads UTF-8 text


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(f"wrote {len(LINE)} characters ({len(LINE.split())} words) to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
