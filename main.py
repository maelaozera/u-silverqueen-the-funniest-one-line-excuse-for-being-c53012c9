"""Entry for The Funniest One-Line Excuse for Being Late.

Writes a single short excuse line to /output/entry.txt, as the
competition harness expects. The line aims for a specific, warm,
believable voice: the kind of message a real person would actually
send while running behind.
"""

import os

# The one line this entry submits. It stays well under the
# competition's 140-character cap.
LINE = (
    "Sorry — my toddler hid one of my shoes in the fridge, "
    "and I only found it because she asked for cheese. Five minutes away."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path=OUTPUT_PATH, line=LINE):
    """Write the excuse as a single line to the output path."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


def main():
    """Run the entry: emit the one-line excuse.

    The harness reads /output/entry.txt after this program exits,
    so writing that file is the whole job here.
    """
    write_entry()


if __name__ == "__main__":
    main()
