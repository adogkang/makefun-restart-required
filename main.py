"""Entry for the make.fun bounty in repo makefun-restart-required:
"Restart Required to Update: The Honest One-Line Popup".
Writes the one-line entry to /output/entry.txt.
"""

import os

LINE = (
    "Restarting in 15 seconds to fix a Bluetooth icon; we saw that "
    "unsaved 47-page Q4 deck and the 4:59 PM deadline, and we chose violence."
)


def main() -> None:
    # Bounty gate: one line, 1-199 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
