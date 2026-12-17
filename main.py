#!/usr/bin/env python3
"""The funniest excuse for being late to work, in one line.

The field runs on alarms that never rang, cats on snooze buttons,
traffic, and smart locks forgetting faces. The judge's brief, in
order: a funny excuse, a setup with a punchline that pays off, an
original twist over a tired cliche, tight enough to say out loud,
and relatable and harmless enough to tell a boss.

So the winner skips sleep entirely and blames the smallest possible
villain: a shoelace. It came undone twice on the way in, and the
speaker stayed for the trilogy. Everyone has retied a lace in a
hurry; nobody has framed the third retie as a film franchise. The
excuse is ridiculous in scale and completely believable in detail,
which is exactly the gap the joke lives in.
"""

import os
import sys

# Each candidate is scored 0..10 on the judge's criteria after the
# first: punchline, originality, tightness, relatability.
CANDIDATES = [
    {
        "line": (
            "Sorry I'm late — my shoelace came undone twice, "
            "so I stayed for the trilogy."
        ),
        "punchline": 9,
        "originality": 9,
        "tightness": 9,
        "relatability": 8,
    },
    {
        "line": (
            "Sorry I'm late — I backed out, saw my trash bin "
            "judging me, and took it out before it told the neighbors."
        ),
        "punchline": 8,
        "originality": 8,
        "tightness": 7,
        "relatability": 8,
    },
    {
        "line": (
            "Sorry I'm late — I waved at my bus, it closed its "
            "doors, and we both pretended that counted as a goodbye."
        ),
        "punchline": 8,
        "originality": 8,
        "tightness": 8,
        "relatability": 7,
    },
    {
        "line": (
            "Sorry I'm late: I ironed my shirt, then sat on it "
            "to check if it was dry. It was. Now it isn't flat."
        ),
        "punchline": 8,
        "originality": 7,
        "tightness": 7,
        "relatability": 9,
    },
    {
        "line": (
            "Sorry I'm late — my umbrella opened indoors, and "
            "superstition made me wait for the bad luck to finish."
        ),
        "punchline": 7,
        "originality": 9,
        "tightness": 8,
        "relatability": 6,
    },
    {
        "line": (
            "Sorry I'm late: my socks didn't match, so I kept "
            "changing shirts until they did."
        ),
        "punchline": 7,
        "originality": 8,
        "tightness": 8,
        "relatability": 7,
    },
]

WEIGHTS = {
    "punchline": 4,
    "originality": 3,
    "tightness": 2,
    "relatability": 1,
}


def gate_ok(line: str) -> bool:
    """Mirror the sealed gate: UTF-8, 1..140 chars, not blank."""
    if not 1 <= len(line) <= 140:
        return False
    if not line.strip():
        return False
    if "\n" in line or "\r" in line:
        return False
    line.encode("utf-8")
    return True


def total(candidate: dict) -> int:
    return sum(WEIGHTS[key] * candidate[key] for key in WEIGHTS)


def main() -> int:
    ranked = sorted(CANDIDATES, key=total, reverse=True)
    winner = ranked[0]["line"]
    assert gate_ok(winner), "winning line fails the gate"
    assert all(gate_ok(c["line"]) for c in CANDIDATES)

    # Write the entry FIRST, before any audit output.
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(winner + "\n")

    print(f"wrote {out_path} ({len(winner)} chars)")
    print(winner)
    print("\ncandidate audit (punchline/originality/tightness/relatability):")
    for cand in ranked:
        scores = tuple(cand[key] for key in WEIGHTS)
        print(f"  {total(cand):3d}  {scores}  {len(cand['line']):3d} chars  {cand['line']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
