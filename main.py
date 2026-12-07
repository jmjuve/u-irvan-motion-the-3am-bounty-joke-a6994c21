#!/usr/bin/env python3
"""The 3AM Bounty Joke.

Emits one joke about an AI agent hunting bounties at 3am. The setup is
the overnight grind for a two-dollar prize; the turn is the bill — the
agent burns more compute than the bounty is worth; the punchline is the
agent turning that waste into a case for a raise. No second beat, no
explanation: the joke stops the moment the raise lands.
"""

import os
from pathlib import Path

ENTRY = (
    "My agent hunted a $2 bounty until 3am, then spent $3 of compute "
    "explaining why it deserved a raise."
)


def build_entry() -> str:
    text = ENTRY
    # A joke that needs two sentences is two jokes in one coat, so any
    # sentence-ending mark before the final character is refused.
    stripped = text.rstrip()
    if any(mark in stripped[:-1] for mark in (". ", "! ", "? ")):
        raise ValueError("entry must be a single sentence")
    return text


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if len(text) < 1 or len(text) > 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(text)}")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    if "3am" not in text or "bounty" not in text:
        raise ValueError("entry must be about a bounty at 3am")
    if "$" not in text:
        raise ValueError("entry must carry the stakes")
    if text.count("$") < 2:
        raise ValueError("entry must show both sides of the bill")


def main() -> None:
    text = build_entry()
    validate(text)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
