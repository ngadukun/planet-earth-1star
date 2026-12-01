"""One-star review of Planet Earth.

Writes the single review line to stdout and to entry.txt inside
MAKEFUN_OUTPUT_DIR (falling back to an "output" folder next to this file).
"""

import os

LINE = (
    "\u2605\u2606\u2606\u2606\u2606 Advertised 70% water, but 97% of it is salty "
    "and undrinkable, and the rest falls on my head uninvited. "
    "Would not orbit again."
)


def main():
    assert "\n" not in LINE, "review must be a single line"
    assert len(LINE) <= 150, "review must fit in 150 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE + "\n", "written entry must match the line exactly"
    print(LINE)


if __name__ == "__main__":
    main()
