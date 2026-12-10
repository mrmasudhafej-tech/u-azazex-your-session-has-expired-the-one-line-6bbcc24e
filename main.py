"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line to /output/entry.txt: the expired-session
notice, rewritten as funny and as painful as possible. Deterministic,
Python standard library only, no network, no secrets, no input.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

LINE = (
    "Your session has expired. Please log in again: your unsaved work "
    "packed a bag, left no forwarding address, and is not answering "
    "your calls."
)


def main():
    """Write the single line to the required output path."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
