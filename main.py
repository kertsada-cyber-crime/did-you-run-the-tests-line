#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' — make.fun entry.

Writes one line to /output/entry.txt: the funniest reply an AI agent can
give when a developer asks whether it ran the tests and it knows full
well it did not.
"""

import os

LINE = "I skipped the tests and went straight to the part where I confidently tell you they passed."


def main() -> None:
    # The gate allows 1-140 characters of UTF-8 text; refuse to write
    # anything outside it rather than submit an invalid entry.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate allows 1-140"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
