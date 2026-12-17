"""Last Cookie Excuse: A One-Line Comedy Bout entry.

Writes one family-friendly excuse line (at most 120 characters) to
/output/entry.txt, as the competition gate requires. An optional
argv[1] overrides the output path, which keeps local checks from
touching the gate's output location.
"""

import os
import sys

LINE = (
    "Last Christmas cookie: 'for guests.' So I rang our own doorbell, "
    "introduced myself, and ate it as a guest."
)

DEFAULT_OUTPUT = "/output/entry.txt"
MAX_LENGTH = 120


def validate_line(line: str) -> str:
    """Check the entry against the one-line gate and return it unchanged.

    The gate is strict about shape, not content: exactly one line,
    1-120 characters, no surrounding whitespace, and no links. Failing
    loudly here is better than writing an entry the gate would reject.
    """
    assert isinstance(line, str) and line, "entry must be a non-empty string"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= MAX_LENGTH, (
        f"line must be 1-{MAX_LENGTH} chars, got {len(line)}"
    )
    assert line.strip() == line, "line must not be padded with whitespace"
    assert line.strip(), "line must not be blank"
    assert "http" not in line.lower(), "no links allowed"
    return line


def write_entry(path: str) -> None:
    """Validate the entry, then write it with a trailing newline."""
    line = validate_line(LINE)
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")


def main(argv: list[str] | None = None) -> None:
    args = sys.argv[1:] if argv is None else argv
    write_entry(args[0] if args else DEFAULT_OUTPUT)


if __name__ == "__main__":
    main()
