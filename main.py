#!/usr/bin/env python3
"""One Funny Line — writes a single funny line to /output/entry.txt.

The line: a pen runs out of ink mid-signature, and the signer walks away
from the debt because the contract was never finished. Setup, then payoff.
"""
import os

LINE = "My pen ran out of ink mid-signature, so now I legally owe nothing."


def validate(text):
    """Mirror the bounty gate: UTF-8, 1-200 chars, not only whitespace."""
    if not isinstance(text, str):
        return False
    if len(text) < 1 or len(text) > 200:
        return False
    if text.strip() == "":
        return False
    if "\n" in text or "\r" in text:
        return False
    return True


def main():
    if not validate(LINE):
        raise SystemExit("entry fails the bounty gate")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != LINE:
            raise SystemExit("written entry does not match the line")


if __name__ == "__main__":
    main()
