# SPDX-License-Identifier: MIT
"""Write the honest one-line excuse for missing a deadline (<=280 chars)."""
import os

# Why this line, after v1 ranked #778 of 3,886 at 167 chars:
# the field rewards short, concrete confessions. An estimate is the
# most boss-acceptable failure there is -- everyone has made one --
# so the excuse starts there and turns on arithmetic: the estimate
# was not wrong about the work, it was wrong about the deciding.
# "which two" is the whole confession in two words: four days were
# not spent working or resting, just choosing when to be the person
# who works. Nothing after that can top it, so the line stops.
# Revision: naming Monday and Friday turns the arithmetic into a
# recognisable working week the boss also lived through, and the
# estimate now has a date on it -- candour beats a bare number.
LINE = (
    "Sorry it's late: Monday I estimated two days, then spent "
    "till Friday deciding which two."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280 and LINE.strip()
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {out}: {len(LINE)} chars")


if __name__ == "__main__":
    main()
