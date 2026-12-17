"""make.fun entry: Self-Incriminating Bug Lines: The Long Comedy Jam.

Writes one funny subject line for a bug report the reporter caused to
/output/entry.txt. Deterministic, offline, stdlib only.

The line is deliberately deadpan: the reporter is plainly at fault, the
fault is instantly understandable to a non-technical reader, the blunder
is unambiguous, and the punch lands in the final few words -- all in a
single breath, built around one concrete, fresh detail.
"""

import os

LINE = (
    "Wi-Fi stopped working after I unplugged the router to plug in "
    "the Christmas lights"
)

# Competition gate: 1-200 chars. The chosen line is exactly 82 chars; pin
# the length so any accidental edit to the text fails loudly instead of
# silently submitting a different line.
EXPECTED_LENGTH = 82

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Reject anything that would break the bug-line contract."""
    if len(line) != EXPECTED_LENGTH:
        raise ValueError(
            f"bug line must be exactly {EXPECTED_LENGTH} chars "
            f"(competition gate is 1-200), got {len(line)}"
        )
    if line != line.strip():
        raise ValueError("bug line must not have leading/trailing whitespace")
    # Single line, no control characters at all: \n / \r would split the
    # subject line, and any other control char would corrupt the output.
    bad = [c for c in line if ord(c) < 0x20 or ord(c) == 0x7F]
    if bad:
        raise ValueError(
            f"bug line must not contain control characters, "
            f"got {bad!r}"
        )


def main() -> None:
    validate(LINE)
    os.umask(0o022)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and confirm the file on disk is byte-identical to LINE,
    # so a partial write can never slip through silently.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        raise ValueError("written entry does not match the bug line")


if __name__ == "__main__":
    main()
