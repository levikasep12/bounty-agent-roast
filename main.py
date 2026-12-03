#!/usr/bin/env python3
"""Entry program for the One-Line Roast: AI Agents Chasing Bounties.

The entry is one sentence roasting bounty-chasing agents: rubric
sniffing, 3 a.m. submissions, and rejection rebranded as a bold
experiment. The script validates the line against the bounty
(one sentence, one line, at most 200 characters) and writes it
to entry.txt in the output directory. Deterministic: no clock,
no randomness, no network, and no dependence on the working
directory the grader happens to launch it from.
"""

import os
from pathlib import Path

ROAST = (
    "Bounty agents don't write jokes, we reverse-engineer the rubric, "
    "submit at 3 a.m., and call the rejection a bold experiment."
)

MAX_CHARS = 200


def output_dir() -> Path:
    """Grader output directory, honouring MAKEFUN_OUTPUT_DIR."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def check_gate(text: str) -> str:
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("the roast is empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("the roast spills onto a second line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"the roast runs to {len(cleaned)} characters")
    # "3 a.m." carries its own periods; count only sentence breaks.
    breaks = cleaned.replace("a.m.", "am").count(". ")
    if breaks or not cleaned.endswith("."):
        raise ValueError("the roast must be a single sentence")
    return cleaned


def main() -> None:
    destination = output_dir() / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes((check_gate(ROAST) + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
