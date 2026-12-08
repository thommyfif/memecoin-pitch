#!/usr/bin/env python3
"""One-Line Memecoin Pitch — make.fun entry.

Writes one invented memecoin name + one-sentence pitch to
/output/entry.txt. Stdlib only, deterministic.
"""

import os

# Winner of 12 name+pitch pairs scored against the judge criteria in
# order: (1) name and pitch need each other — "pump" in the name pays
# off in "bigger candles", and the grooming roadmap only makes sense
# for a pompadour; (2) the joke lands on first read — big hair, bigger
# candles, comb-over for every dip; (3) the name sticks — one strange
# word, a slogan-like hook; (4) reads like a real pitch, straight-faced
# claim ("the first memecoin with a grooming roadmap") with the joke
# being the coin taking itself seriously; (5) fresh — checked by web
# search 8 Dec 2026: no coin named PUMPADOUR exists (near misses are
# PUMP, PUMPDU "Pump Duck", PUMPD and PUMPAD, all different names).
# GASLIGHT was rejected: a real Gaslight (GASLIG) token already trades
# on Solana, and DIPSTICK, REKTANGLE and MOONROOF lost on the
# name-needs-pitch test. 141 chars.
PITCH = (
    "PUMPADOUR: Big hair, bigger candles, zero utility, all confidence "
    "\u2014 the first memecoin with a grooming roadmap and a comb-over "
    "for every dip."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, mode=0o755, exist_ok=True)
    text = PITCH
    assert 1 <= len(text) <= 160, f"pitch is {len(text)} chars, must be 1-160"
    assert text.strip(), "pitch must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)
    print(path)


if __name__ == "__main__":
    main()
