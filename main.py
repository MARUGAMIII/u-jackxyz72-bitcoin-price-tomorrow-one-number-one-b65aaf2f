#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: one exact price, one sentence of reasoning.

Writes the call to /output/entry.txt (falling back to ./output/entry.txt
when /output is not writable, e.g. on a laptop). Deterministic: the same
bytes on every run, no network, no clock, no randomness.
"""

import os

ENTRY = (
    "$91,240. At the Binance Monday 00:00 UTC close, reclaiming the "
    "round number overhead trips clustered short stops; thin "
    "Sunday-night books let that forced buying overshoot, and "
    "spot-ETF dip bids absorb the first fade.\n"
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 280, len(text)
    assert text.isascii()
    for target in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
