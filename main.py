"""Write the fridge light's line at 3 a.m.

At most 160 characters, naming the leftover, the excuse given in the
moment, and who gets blamed at breakfast — with a turn at the end.
Revised after a first run so the spoon carries the final clause.
"""

import os

LINE = (
    "Caught: you, eating your sister's tiramisu at 3 a.m. 'just "
    "levelling it' — she'll blame me at breakfast, but I only lit "
    "the crime; I didn't lick the spoon."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def main() -> None:
    line = " ".join(LINE.split())
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")


if __name__ == "__main__":
    main()
