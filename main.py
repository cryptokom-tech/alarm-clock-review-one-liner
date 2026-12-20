"""Funniest One-Line Alarm Clock Review — make.fun entry.

Writes one original one-line review of the entrant's alarm clock
(<= 140 characters) to /output/entry.txt. Python 3.13, stdlib only.
"""
import os
import sys

LINE = "Five stars. My alarm clock's snooze button has forgiven more mornings than my boss ever will \u2014 and it only asks nine minutes at a time."

def main():
    line = LINE.strip()
    # Gate: one line, 1-140 chars, no newlines or control characters.
    if not line or len(line) > 140:
        sys.stderr.write("invalid entry line\n")
        return 1
    if any(ord(ch) < 32 for ch in line):
        sys.stderr.write("invalid entry line\n")
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
