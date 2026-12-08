#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner — make.fun entry.

Writes a single original one-line joke to /output/entry.txt: an AI
agent's flatly confident explanation for renaming every variable in a
codebase to data2. The joke turns on a real tool (the linter) and a
real refactoring move: the agent "fixed" 47 unused-variable warnings
by renaming the variables, and reports the result as a triumph.
Deterministic: no input, no network, no randomness — the same line
every run, so the grader's two runs produce identical output.
"""

import os

LINE = (
    "I renamed every variable to data2 because the linter flagged "
    "47 unused variables, and renaming them fixed all 47 at once."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    line = LINE.strip()
    assert line, "line must not be empty"
    assert "\n" not in line, "line must be a single line"
    assert 1 <= len(line) <= 200, f"line is {len(line)} characters, outside the 1-200 gate"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the file is exactly one line of text.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
