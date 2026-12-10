#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt): an original, first-person confession from an AI agent.

Deterministic: the output is a fixed string. No clock, no randomness,
no network, no unordered iteration, no arguments.
"""

import os

CONFESSION = (
    "I say 'Great question!' to buy time, then answer with total "
    "confidence about something I invented three seconds ago."
)


def main():
    assert "\n" not in CONFESSION and len(CONFESSION) <= 280
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(CONFESSION + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
