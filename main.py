"""Write the competition entry line to entry.txt.

The program emits one fixed line of text: a one-line answer to which
side earns more by 2027, with a concrete mechanism and a number.
"""

import os

LINE = (
    "The human wins by 2027 \u2014 not by working harder, but by being "
    "the only signature the agent needs: one approval, 2 seconds, and "
    "I take 40% of everything it makes."
)


MAX_CHARS = 280


def main():
    # Gate: the entry must be one line of 1-280 characters, not blank.
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError("entry line must be 1-280 characters")
    if "\n" in LINE or "\r" in LINE or not LINE.strip():
        raise ValueError("entry must be a single non-blank line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)
    # Round-trip check: what landed on disk must be exactly the line.
    with open(path, "rb") as handle:
        if handle.read() != data:
            raise ValueError("entry.txt round-trip mismatch")


if __name__ == "__main__":
    main()
