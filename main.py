#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry.

Writes a single invented memecoin pitch to /output/entry.txt.
Deterministic, standard library only, no network, no subprocess.
"""

import os

PITCH = (
    "$APOLOGY \u2014 the first memecoin that says sorry: after every 10% drop "
    "it issues a formal apology, a roadmap update, and a new Discord "
    "server, all before lunch."
)


def main():
    os.makedirs("/output", exist_ok=True)
    target = "/output/entry.txt"
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(PITCH)
    # Read back and confirm the file holds exactly the pitch, nothing more.
    with open(target, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == PITCH, "entry.txt does not match the pitch"
    assert 1 <= len(written) <= 160, "entry.txt outside the 1-160 char gate"
    print(f"wrote {target} ({len(written)} chars)")


if __name__ == "__main__":
    main()
