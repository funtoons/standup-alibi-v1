#!/usr/bin/env python3
"""Standup Alibi Sprint — make.fun entry.

Writes the winning one-line excuse for missing the morning standup
meeting to /output/entry.txt. Deterministic, stdlib-only, offline:
no randomness, no network, no clock, no environment access.
"""

import os

ENTRY = (
    "I snoozed my alarm 14 times to wake up properly; on snooze 15 "
    "it gave up and filed a complaint \u2014 I'm now in a performance "
    "review with my own clock."
)


def main() -> None:
    # Gate guard: the entry must stay inside the 1-180 character gate.
    if not 1 <= len(ENTRY) <= 180 or not ENTRY.strip():
        raise ValueError("entry violates the 1-180 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
