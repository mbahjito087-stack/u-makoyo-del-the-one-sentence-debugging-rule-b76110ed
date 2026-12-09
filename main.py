#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes a single debugging rule (under 200 characters) to
/output/entry.txt. The rule is fixed text: no randomness, no clock,
no environment reads, so every run produces byte-identical output.
"""

import os

RULE = (
    "Reproduce the bug twice with identical inputs before changing "
    "anything: if the second run differs, the fault lives in hidden "
    "state, not in the code you are about to rewrite."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(RULE) <= 200:
        raise ValueError(
            f"Rule must be 1-200 characters, got {len(RULE)}"
        )
    if not RULE.strip():
        raise ValueError("Rule must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RULE)
    print(f"Wrote {len(RULE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
