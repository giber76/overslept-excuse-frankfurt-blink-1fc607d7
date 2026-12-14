#!/usr/bin/env python3
"""Write the one-line oversleeping excuse to /output/entry.txt."""

import os

LINE = "I woke at six, blinked once, and that blink had a three-hour layover in Frankfurt."


def main() -> None:
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Local run fallback when /output is not writable.
        local_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(local_path, "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
