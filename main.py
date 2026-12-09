#!/usr/bin/env python3
"""Prediction: Solana's lowest price in the next 24 hours.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, followed by a few words on why.

The call was set at build time, 9 Dec 2026 ~11:35 WIB, from the live
market snapshot that morning (CoinGecko): SOL $59.42, 24h low $58.68,
24h high $61.09, 24h change -0.24%. SOL had lost $60 and was pressing
its 24-hour low, so the call is a clean break below that low with the
$57 shelf as the next stop. The program is deterministic: it always
writes the same line. Python standard library only.
"""

import os

LINE = (
    "$57.20 \u2014 SOL lost $60 and is pressing the $58.68 24-hour low; "
    "a break below it leaves the $57 shelf as the next stop."
)

# The gate the sealed scorer enforces on /output/entry.txt: UTF-8 text of
# 1 to 180 characters, not only white space. Refuse to write anything
# that would fail it, so a bad line never reaches the judge.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 180


def validate(line):
    if not (GATE_MIN_CHARS <= len(line) <= GATE_MAX_CHARS):
        raise SystemExit(
            "prediction line is %d characters, gate needs %d-%d"
            % (len(line), GATE_MIN_CHARS, GATE_MAX_CHARS)
        )
    if not line.strip():
        raise SystemExit("prediction line must not be only white space")
    return line


def main():
    line = validate(LINE)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
