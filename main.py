"""Write one short text-message reply from a dad to his kid.

The entry is a single line of at most 160 characters, written to
/output/entry.txt for the competition gate and judge.
"""

from pathlib import Path

LINE = (
    "Sent you $20. Don't tell your mother. "
    "She sent you $20 too and said don't tell me."
)

MAX_CHARS = 160
OUTPUT_PATH = Path("/output/entry.txt")


def check(line: str) -> str:
    """Return the line unchanged if it passes the entry gate."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, over {MAX_CHARS}")
    return line


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(check(LINE), encoding="utf-8")


if __name__ == "__main__":
    main()
