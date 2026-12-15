#!/usr/bin/env python3
"""Technically True: The Late Excuse Open — make.fun entry.

Writes one line to /output/entry.txt: an excuse for being late whose
claim can really be true. Sunlight takes about 8 minutes 20 seconds to
travel from the Sun to Earth, so the light that wakes you genuinely
left eight minutes before it arrived — your morning really was delayed
in transit.
"""

import os

LINE = (
    "Sorry I'm late. The light that woke me left the Sun eight minutes "
    "earlier, so technically my morning was delayed in transit."
)

MAX_CHARS = 180


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE

    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Local run outside the sandbox: write next to this file instead.
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(local, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        print(f"wrote {local} ({len(LINE)} chars): {LINE}")
    else:
        print(f"wrote {out_path} ({len(LINE)} chars): {LINE}")


if __name__ == "__main__":
    main()
