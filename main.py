#!/usr/bin/env python3
"""u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b -- make.fun entry.

The entry is exactly one error message for an everyday human problem:
autocorrect silently swapping a word in a message, with the damage done
before anyone notices. One sentence, a realistic deadpan error code, and
the punchline lands on the last words.

This program writes that sentence, byte for byte, to <output>/entry.txt,
so every run produces the exact same file: deterministic, no network,
no randomness, no clock. Python 3.13, standard library only.

Outside the grader's sandbox, MAKEFUN_OUTPUT_DIR stands in for
/output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

ENTRY = (
    "Error AUTOCORRECT_OVERRIDE: your phone changed 'meeting' to "
    "'meatloaf' and sent it to your boss."
)


def main() -> None:
    os.umask(0o022)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_dir.chmod(0o755)
    entry_file = out_dir / "entry.txt"
    entry_file.write_text(ENTRY, encoding="utf-8")
    entry_file.chmod(0o644)


if __name__ == "__main__":
    main()
