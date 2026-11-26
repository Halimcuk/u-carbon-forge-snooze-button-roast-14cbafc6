#!/usr/bin/env python3
# Entry for make.fun "Snooze Button Roast" — prints the one-line roast and exits.
"""Snooze Button Roast: one line, max 200 characters, for the 6am Saturday alarm.

The alarm is the joke's villain: an overeager manager who clocks in early
for a shift nobody scheduled, then calls the interruption dedication.
"""

ROAST = "My alarm goes off at 6am on Saturday like a manager scheduling a meeting nobody asked for, then calls the interruption dedication."


def main():
    # The entry is exactly one line: enforce the 200-character gate at runtime.
    assert "\n" not in ROAST and len(ROAST) <= 200
    print(ROAST)


if __name__ == "__main__":
    main()
