"""Santa's Late Delivery Excuse — make.fun program/v1 entry.

Writes Santa's one-line excuse for a late Christmas delivery to
/output/entry.txt. The gate accepts UTF-8 text of 1 to 140 characters,
so the line is validated before it is written.
"""

from pathlib import Path

ENTRY_TEXT = (
    "Sorry I'm late: 47 minutes on a bike at No. 12, one screw left over. "
    "Kid calls me Dad now — I do the school run. You're 'the other one.'"
)
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry() -> None:
    if not 1 <= len(ENTRY_TEXT) <= 140:
        raise ValueError("entry text must be 1 to 140 characters")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
