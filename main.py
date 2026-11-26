#!/usr/bin/env python3
"""Monday Morning Punchlines.

Writes a single Monday-morning joke (max 200 chars) to /output/entry.txt.
Standard library only — the grader sandbox has no third-party packages.

The line is a first-person confession: an ambitious Monday plan (up at 6,
gym by 7, inbox zero by 9) collapses into the one thing actually lifted —
the snooze button, twelve times.
"""

import os

LINE = "My Monday plan: up at 6, gym by 7, inbox zero by 9. It's 8:40 and the only thing I've lifted is the snooze button — twelve times."

def main():
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(LINE)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
