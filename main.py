"""Santa's backup reindeer, named in one line.

Writes the entry line to /output/entry.txt (UTF-8, one line, <=160 chars)
and prints it to stdout.
"""

import os

# The name is the joke: one reply-all click, and she is on the roster forever.
NAME = "Reply All"
LINE = (
    f"{NAME}, Santa's backup reindeer: one accidental click in 2009 "
    "and she's been harnessed to every foggy Christmas since."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, gate is 1-160"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
