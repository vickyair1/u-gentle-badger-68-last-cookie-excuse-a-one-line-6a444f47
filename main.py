"""Last Cookie Excuse: A One-Line Comedy Bout entry.

Writes one family-friendly excuse line (at most 120 characters) to
/output/entry.txt, as the competition gate requires.
"""

import os

LINE = (
    "Last Christmas cookie: 'for guests.' So I rang our own doorbell, "
    "introduced myself, and ate it as a guest."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, f"line must be 1-120 chars, got {len(LINE)}"
    assert LINE.strip() == LINE and LINE.strip(), "line must not be blank or padded"
    assert "\n" not in LINE, "entry must be a single line"
    assert "http" not in LINE.lower(), "no links allowed"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
