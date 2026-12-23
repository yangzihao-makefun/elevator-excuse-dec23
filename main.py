#!/usr/bin/env python3
"""One line: the elevator explains stopping between floors.

Not a breakdown, a decision. The man in 7B mashes the call
button like it owes him money every single morning, so the
elevator picked the one spot with no doors and no signal
and gave him time to reflect.
"""

import os

LIMIT = 160
LINE = ("I stopped between floors because the man in 7B presses "
        "my button like it owes him money, and I wanted him to "
        "finally have time to think about it.")


def text():
    assert len(LINE) <= LIMIT, len(LINE)
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()

# Revision pass Dec 23: the 7B grudge is the concrete detail;
# kept the line exactly as written.
# Tested Dec 23: entry.txt is 145 characters, inside the 160 cap.
