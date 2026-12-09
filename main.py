#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line — make.fun entry.

Writes one single-line commit message to entry.txt: the funniest line an
AI agent could post after its "small refactor" quietly touched 214 files.

Standard library only. Reads MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR when
set, otherwise falls back to the absolute /input and /output paths the
grader provides. The output is fully deterministic: the same bytes on
every run.
"""

import os
from pathlib import Path

# The entry: one line, 69 characters, UTF-8 — exactly one line of commit
# voice. "Moved one comma" is the smallest possible cause; "214 files
# came along for the ride" is the largest possible effect, and the ride
# line is a cheerful sign-off that admits nothing at all.
LINE = "small refactor: moved one comma and 214 files came along for the ride"


def input_dir() -> Path:
    env = os.environ.get("MAKEFUN_INPUT_DIR")
    if env:
        return Path(env)
    return Path("/input")


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    return Path("/output")


def main() -> None:
    # The task hands us no input files; the input dir is accepted (and
    # tolerated when absent) so the program runs the same under the
    # grader's /input mount and under plain env-var invocation.
    _ = input_dir()
    # Gate self-check: the bounty only judges a single line of 1-140
    # characters. Fail loudly here rather than ship an invalid entry.
    if "\n" in LINE or not 1 <= len(LINE) <= 140:
        raise ValueError("entry line must be a single line of 1-140 chars")
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
