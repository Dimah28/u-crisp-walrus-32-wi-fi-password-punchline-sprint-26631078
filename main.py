"""Wi-Fi Password Punchline Sprint: one-line joke generator.

The gag: the network password is printed on the router itself, so a
visitor never needs to ask -- they just snap the sticker and stroll
off. The secret was never secret; it shipped on the box.
"""

import sys
from os import environ, makedirs, path


ENTRY = "Our Wi-Fi password is the router's serial number, so guests just photograph the sticker and leave."


def check_entry():
    """Refuse anything outside the competition gates."""
    size = len(ENTRY)
    if size < 1 or size > 140:
        sys.exit("entry length must be 1-140 characters")
    if ENTRY.count("\n") > 0:
        sys.exit("entry must be exactly one line")
    if ENTRY.strip() == "":
        sys.exit("entry must not be only whitespace")


def main():
    """Validate the single line, then drop it into output/entry.txt."""
    check_entry()
    folder = environ.get("MAKEFUN_OUTPUT_DIR", "output")
    makedirs(folder, exist_ok=True)
    target = path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
