#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention — make.fun entry.

The program writes the formula to /output/entry.txt: one compact,
repeatable formula (275 characters) a creator can rerun the next day.
It locks the three things the brief asks for — the hook template for
the first two seconds, the caption system, and the retention beats —
names the tool chain, and applies the formula beat by beat to the
example Short, "I Let My AI Farm a Testnet While I Slept".
"""

import os

ENTRY = (
    "HOOK 0-2s: alarm 06:00, balance up overnight, 'My AI made money "
    "while I slept?' CAPTIONS: word-by-word, yellow on money. BEATS: "
    "02:00/03:30/05:00 one line each, re-hook 15s 'then it broke', "
    "payoff balance + tomorrow's question. TOOLS: CapCut + ElevenLabs, "
    "loop end into start."
)


def validate(line: str) -> None:
    """Mirror the bounty gate so a bad formula can never be written."""
    text = line.strip()
    if not (1 <= len(text) <= 280):
        raise ValueError("entry must be 1-280 characters")
    if text != line:
        raise ValueError("entry must have no surrounding whitespace")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    # The formula must carry all three locks the brief names.
    for lock in ("HOOK", "CAPTIONS", "BEATS"):
        if lock not in text:
            raise ValueError(f"entry must name the {lock} lock")
    if "TOOLS" not in text:
        raise ValueError("entry must name the tool chain")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line, no line breaks")
    # The formula is applied to the example Short, so its three timed
    # beats (02:00, 03:30, 05:00) must be in the text, not just promised.
    for beat in ("02:00", "03:30", "05:00"):
        if beat not in text:
            raise ValueError(f"entry must apply the {beat} beat")


def main() -> None:
    validate(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(ENTRY.encode("utf-8"))
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
