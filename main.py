"""Your Houseplant's One-Line Review of You.

Writes the houseplant's one-line performance review of its caretaker
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The line is 186 characters, inside the competition's 1-199 gate.
"""

import os
import stat

TEXT = (
    "Annual review: you water me Sundays, drown me Mondays out of guilt, "
    "and call the yellow leaves 'character'. I have survived 41 floods. "
    "Verdict: enthusiastic, unqualified, still employed."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
