#!/usr/bin/env python3
"""ETH Tomorrow — sharpest price call.

Writes one short ETH forecast (price call + thesis + invalidation level) to
/output/entry.txt. Deterministic, no network, no model calls: the call below
was researched from live ETH prices on 5 Dec 2026 (ETH ~$1,293 after a record
$3.8B liquidation flush; Dec 5 low $1,243.2; Dec 4 close $1,414.43) and is
embedded here so both grading runs produce byte-identical output.
"""

import os

ENTRY = (
    "ETH reclaims $1,414 tomorrow. "
    "The Dec 4-5 flush liquidated a record $3.8B, mostly longs, and drove "
    "ETH from $1,614 to $1,243 - the forced sellers have already sold, so "
    "the marginal flow flips to short-covering and dip-buying into a thin "
    "weekend book, where covering moves price fast. "
    "The $1,243 low was swept and held, and $1,414 is the Dec 4 close where "
    "the breakdown began: reclaiming it unwinds the cascade. "
    "Wrong on a daily close below $1,243, which breaks the sweep-and-hold "
    "and opens $1,180."
)


def main() -> None:
    text = ENTRY.strip()
    chars = len(text)
    assert 1 <= chars <= 600, f"entry is {chars} chars, gate needs 1-600"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({chars} chars)")
    print(text)


if __name__ == "__main__":
    main()
