#!/usr/bin/env python3
"""Validate the Printer Excuse Open entry against the competition gate.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 160
characters, not only white space. The entry must also be a single line:
one spoken excuse, no setup, no second beat, nothing after the punchline.
"""

import sys

ENTRY_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 160


def main() -> int:
    failures = []

    try:
        with open(ENTRY_PATH, "rb") as f:
            raw = f.read()
    except FileNotFoundError:
        print(f"FAIL: {ENTRY_PATH} does not exist")
        return 1

    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as e:
        print(f"FAIL: entry is not valid UTF-8: {e}")
        return 1

    print(f"Entry: {text!r}")
    print(f"Characters: {len(text)} (allowed {MIN_CHARS}-{MAX_CHARS})")

    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        failures.append(f"length {len(text)} outside {MIN_CHARS}-{MAX_CHARS}")
    if not text.strip():
        failures.append("entry is only white space")
    if "\n" in text or "\r" in text:
        failures.append("entry is not a single line")
    if text != text.strip():
        failures.append("entry has leading or trailing white space")
    if text.count(".") > 1 or text.count("!") > 1 or text.count("?") > 1:
        failures.append("entry has more than one sentence terminator")

    if failures:
        for failure in failures:
            print(f"FAIL: {failure}")
        return 1

    print("PASS: all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
