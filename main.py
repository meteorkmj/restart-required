"""make.fun entry: Restart Required to Update: The Honest One-Line Popup.

The bounty asks for the "restart required to install updates" popup
rewritten as one honest line. The honesty here is about timing: the
update could have asked any time, but it waited for the one moment the
unsaved presentation was finally perfect -- and then blamed the user's
relationship with the word "later".

Writes the line (154 of at most 199 UTF-8 characters) to
/output/entry.txt, or to $MAKEFUN_OUTPUT_DIR/entry.txt when that
environment variable is set, and echoes it with its length so a local
run shows the gate check at a glance.
"""

import os

# The entry itself, exactly as it lands in entry.txt: no trailing
# newline, no padding, so the count below is the real count.
ENTRY = (
    "Restart required to install updates: we waited until your "
    "unsaved presentation was perfect, because 'later' was starting "
    "to look like a personality trait."
)

LIMIT = 199
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    """Write ENTRY to entry.txt and report its length against the cap."""
    if len(ENTRY) > LIMIT:
        raise ValueError(f"entry is {len(ENTRY)} chars, limit is {LIMIT}")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)}/{LIMIT} chars, written to {path})")


if __name__ == "__main__":
    main()
