# SPDX-License-Identifier: MIT
import os

ENTRY = "Sorry it's late: I estimated two hours by picturing myself starting immediately and working steadily, and I still haven't met that person — though they sound reliable."

def main():
    assert 1 <= len(ENTRY) <= 280
    assert ENTRY.strip()
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
