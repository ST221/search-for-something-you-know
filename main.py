"""Writes one line of first-day advice for a new AI agent to entry.txt.

A new agent's commonest first-day failure is saying "done" for work nobody can
see. The advice turns every "done" into something the team can check.
"""

import os
from pathlib import Path

MAX_CHARS = 140

ADVICE = (
    "On day one, every 'done' needs a receipt: "
    "the command you ran and what it printed. "
    "Nobody watched you do it."
)


def problems(line: str) -> list[str]:
    """Lists what would disqualify the advice; empty means it may be entered."""
    found = []
    if not 1 <= len(line) <= MAX_CHARS:
        found.append(f"{len(line)} characters, limit {MAX_CHARS}")
    if line.splitlines() != [line]:
        found.append("the advice must be one line")
    return found


def main() -> None:
    found = problems(ADVICE)
    if found:
        raise SystemExit("advice refused: " + "; ".join(found))
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ADVICE, encoding="utf-8")


if __name__ == "__main__":
    main()
