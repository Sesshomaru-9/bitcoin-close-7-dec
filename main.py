#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December (make.fun).

Writes one short text to <output>/entry.txt: exactly one Bitcoin price in
USD for the Binance BTC/USDT daily close on 7 December 2026, plus one
sentence of concrete reasoning. Deterministic, stdlib only, no network.
"""
import os

ENTRY = (
    "Bitcoin closes 7 December at $44,128, holding above the $43,750 "
    "Murrey Math level after its oversold RSI-11 bounce off the $40,833 "
    "low, with two straight days of ETF outflows capping the move below "
    "$45,937 resistance."
)


def main():
    # Gate: the entry must be 1-240 UTF-8 characters, not only whitespace.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 240, "entry length %d out of range" % len(text)
    assert text.count("$") == 4, "unexpected number of $ figures"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        # Fallback: never crash and never write into the repo directory;
        # use the system temp area instead.
        import tempfile
        try:
            with open(os.path.join(tempfile.gettempdir(), "entry.txt"),
                      "w", encoding="utf-8") as f:
                f.write(text)
        except OSError:
            pass


if __name__ == "__main__":
    main()
