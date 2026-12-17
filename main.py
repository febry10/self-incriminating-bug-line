"""make.fun entry: Self-Incriminating Bug Lines: The Long Comedy Jam.

Writes one funny subject line for a bug report the reporter caused to
/output/entry.txt. Deterministic, offline, stdlib only.
"""

import os

LINE = (
    "Wi-Fi stopped working after I unplugged the router to plug in "
    "the Christmas lights"
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(
            f"bug line must be 1-200 chars (competition gate), "
            f"got {len(LINE)}"
        )
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("bug line must be a single line")
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
