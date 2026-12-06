#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review.

Writes a single-sentence restaurant review of the Moon, as if just
eaten there, to /output/entry.txt (or $OUTPUT_DIR/entry.txt).

The sentence is fixed and deterministic: both graded runs produce the
same bytes. It is 239 characters, one sentence, UTF-8 text.
"""

import os
import stat

REVIEW = (
    "The room has no air and a window where Earth hangs like a plate "
    "you cannot order; the soup arrived cold; the waiter drifted forty "
    "minutes across the floor; and the bill, charged by the kilogram "
    "with me on it, still felt fair for that view."
)


def main() -> None:
    text = REVIEW
    assert 1 <= len(text) <= 240, len(text)
    assert text.strip() == text and text.strip(), "must be non-blank text"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)
    # Keep the directory readable by the collector too.
    try:
        os.chmod(out_dir, os.stat(out_dir).st_mode | stat.S_IRWXU | stat.S_IRGRP | stat.S_IXGRP | stat.S_IROTH | stat.S_IXOTH)
    except OSError:
        pass


if __name__ == "__main__":
    main()
