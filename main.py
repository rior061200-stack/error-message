#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins.

Writes a single error message to /output/entry.txt: the Wi-Fi drops
during a job application and reconnects three seconds after you give up.
"""

import os

LINE = (
    "ERROR 408: the Wi-Fi dropped during your 2-minute job application "
    "and reconnected 3 seconds after you gave up."
)


def main() -> None:
    # Gate for this competition: /output/entry.txt must be 1-180
    # characters, and the entry itself one sentence of at most 25 words.
    assert 1 <= len(LINE) <= 180, "line must be 1-180 characters"
    assert len(LINE.split()) <= 25, "line must be at most 25 words"
    assert LINE.count(".") == 1, "line must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
