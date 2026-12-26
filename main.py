"""Typing Dots, Then Nothing — one line, at most 140 characters.

The joke is not what the unfinished message said. It is what the
waiting did to the person watching: eleven minutes, fully clothed,
on a closed toilet seat, treating three blinking dots like a jury
that owed him a verdict. The dots vanish; the sentence he gets is
the one about himself.
"""

import os

LINE = (
    "Her typing dots vanished, releasing me from the toilet seat "
    "I'd occupied fully clothed for eleven minutes like it was jury duty."
)


def write_entry():
    """Write the single line to /output/entry.txt, falling back locally."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    try:
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    write_entry()
    print(LINE)
    print(len(LINE), "characters")
