#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — entry program.

Writes one line (16 words, 98 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt: the funniest Wi-Fi password joke.
Standard library only; no network access; deterministic.
"""

import os
import sys

# Chosen line. Drafts rejected:
# D1 "Our Wi-Fi password is 'incorrect' — so when guests get it
# wrong, the router helpfully confirms it." (a classic 'incorrect'
# password gag — familiar, likely a house anchor; the joke is a
# known punchline, not a fresh observation.)
# D2 "I set the Wi-Fi password to 'hunter2' — it shows as asterisks,
# so I tell guests the stars are part of it." (the hunter2/asterisks
# meme — well-known, not original.)
# D3 "The Wi-Fi password is taped under the router, which is why the
# only person who can't get online is me." (the punchline lands on
# 'me', not on the password; self-pity, weaker turn.)
# D4 "We never reset the router; we just rename the network 'WiFi-2'
# and pretend the old one moved out." (funny, but the turn is on the
# network name, not the password — criterion 1 wants the punchline
# to turn on the password/login itself; 'moved out' is a second
# joke competing with the first.)
# D5 "The Wi-Fi password is on a sticky note under the router, so the
# only hacker we fear is the cleaning lady." (the punchline leans on
# a person, not the password, and reads slightly dated.)
# D6 (chosen): one flat fact — the password IS the router's serial
# number — then the snap: guests do not type anything, they just
# photograph the sticker and leave. The security is theatre by
# design: the secret is printed on the box. Concrete behaviour,
# one mechanism, repeatable to a friend, nothing explained twice.
ENTRY = (
    "Our Wi-Fi password is the router's serial number, so guests "
    "just photograph the sticker and leave."
)


def validate_entry(text: str) -> None:
    """Fail loudly if the line breaks the bounty gate (one line,
    1-140 characters) instead of submitting a bad entry."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} characters, must be 1-140")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> int:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
