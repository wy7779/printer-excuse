#!/usr/bin/env python3
"""The Printer Excuse Open — entry program.

Writes one excuse line for a printer that fails at the worst possible
moment to /output/entry.txt. The line is a single spoken line: no setup,
no second beat, nothing after the punchline.

Deterministic: the same line, byte for byte, on every run.
"""

import os

ENTRY = "The printer somehow knows my deadline is in ten minutes, because it just started a firmware update."

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Self-check: what landed on disk must be the entry, byte for byte.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit(f"self-check failed: {OUTPUT_PATH} does not match the entry")
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
