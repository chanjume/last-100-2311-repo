#!/usr/bin/env python3
"""What You'd Do With Your Last $100: one line saying exactly what the
entrant would spend their last $100 on and why — pay the landlord, then
sell him the chair back at a profit. Stdlib only, no network.
Entry is 179 chars, one line.
"""
import os

ENTRY = (
    "I'd give my last $100 to my landlord, Mr. Chen, then immediately "
    "sell him my 'vintage' office chair for $120 \u2014 rent paid, profit "
    "made, and he's still sitting on my lumbar support."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1-280"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
