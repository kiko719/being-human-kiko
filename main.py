"""One-line product review of being human.

Writes exactly one sentence (25 words or fewer, closing with a star
rating) to /output/entry.txt with no trailing newline.
"""

import os
import re
import sys

LINE = (
    "Can't uninstall this legacy app: random 3am dream updates, "
    "hunger alerts with no mute button, yet the laugh feature "
    "still works, 4/5 stars."
)
OUTPUT_PATH = "/output/entry.txt"
MAX_WORDS = 25
MAX_CHARS = 180
RATING_RE = re.compile(r", [1-5]/5 stars\.$")


def validate(line):
    """Raise ValueError unless line meets every bounty rule."""
    if not line or "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("line must be a single non-empty line")
    if line != line.strip() or "  " in line:
        raise ValueError("line must not have leading, trailing, or double spaces")
    if not line.isascii():
        raise ValueError("line must be ASCII")
    if not 1 <= len(line.encode("utf-8")) <= MAX_CHARS:
        raise ValueError("line must be 1-180 chars UTF-8")
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"line has {len(words)} words, max is {MAX_WORDS}")
    if not RATING_RE.search(line):
        raise ValueError("line must close with a star rating like ', 4/5 stars.'")
    # Single sentence: the only sentence-ending punctuation is the
    # final period after the rating.
    if any(mark in line[:-1] for mark in ".!?"):
        raise ValueError("line must be a single sentence")
    return words


def main():
    words = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    with open(OUTPUT_PATH, "rb") as handle:
        written_bytes = handle.read()
    if written_bytes != LINE.encode("utf-8"):
        raise ValueError("read-back verification failed")
    if written_bytes.endswith(b"\n"):
        raise ValueError("output must not end with a trailing newline")
    print(f"wrote {OUTPUT_PATH}: {len(LINE)} chars, {len(words)} words")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
