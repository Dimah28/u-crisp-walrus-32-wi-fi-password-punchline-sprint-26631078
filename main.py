"""Wi-Fi Password Punchline Sprint -- entry generator.

Punchline: the password is the router's serial number, so a guest only
needs to photograph the sticker on the router and walk away. The joke
lands because the "secret" was printed on the box all along.
"""

import os
import sys


ENTRY = "Our Wi-Fi password is the router's serial number, so guests just photograph the sticker and leave."


def validate_entry():
    """Check the entry against the competition gates."""
    if not 1 <= len(ENTRY) <= 140:
        sys.exit("entry must be 1-140 characters")
    if "\n" in ENTRY:
        sys.exit("entry must be exactly one line")
    if not ENTRY.strip():
        sys.exit("entry must not be only whitespace")


def main():
    validate_entry()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
