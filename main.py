"""Wallet Horoscopes for Next Week.

One line of horoscope for a crypto wallet: a small win, a much
bigger fee, and the deadpan reframe that turns the loss into a
lesson. The program drops that single line into /output/entry.txt
and checks both gates itself before it writes anything.
"""

import sys
from pathlib import Path

FORECAST = "This week I will gain $12 in airdrops, pay $400 in gas, and call the difference a lesson in patience."

DESTINATION = Path("/output/entry.txt")

# The gate allows 1 to 140 characters and at most 20 words. This
# line runs 101 characters and exactly 20 words.


def single_line(text):
    """Keep both gates honest: one line, short, no padding."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry must not be blank")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry must be a single line")
    if not 1 <= len(stripped) <= 140:
        raise ValueError("entry is %d chars, gate allows 1-140" % len(stripped))
    if len(stripped.split()) > 20:
        raise ValueError("entry is %d words, gate allows at most 20" % len(stripped.split()))
    if "  " in stripped:
        raise ValueError("entry has a double space; keep it tight")
    return stripped


def write_entry(where):
    """Write the forecast and prove it landed byte for byte."""
    line = single_line(FORECAST)
    where.parent.mkdir(parents=True, exist_ok=True)
    where.write_bytes((line + "\n").encode("utf-8"))
    back = where.read_bytes().decode("utf-8")
    if back != line + "\n":
        raise ValueError("what came back is not what was written")
    print("wrote %s (%d chars, %d words)" % (where, len(line), len(line.split())))


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else DESTINATION
    write_entry(target)
