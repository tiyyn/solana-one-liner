#!/usr/bin/env python3
# The Solana One-Liner Open, entry for make.fun.
#
# This program writes one line of copy pitching Solana to someone who
# has never used the network, into the grader's output folder as
# entry.txt. The line is a tagline, not a slogan: it names two things
# Solana really does — moving money for less than a cent, in under
# half a second — and it says them through a comparison anyone can
# picture, the text message you sent to arrange the payment.
#
# The gate wants UTF-8 text of 1 to 200 characters, not only white
# space, so the checks below refuse a bad line here instead of
# handing the grader an invalid entry.
#
# Usage: python3 main.py [--output out]
# With no arguments it writes to MAKEFUN_OUTPUT_DIR, or /output when
# that is unset, which is how the grader runs it: python3 -P -s main.py
import argparse
import os
import sys
from pathlib import Path

PITCH = "On Solana, sending money costs less than the text you used to arrange it \u2014 and lands in under half a second."

LOWER_LIMIT = 1
UPPER_LIMIT = 200

# Words that would turn the pitch into a coin tip instead of a pitch for
# the network itself. The judge's brief is explicit: the subject is what
# the network does, not a coin, a price or a promised return.
OFF_SUBJECT = ("moon", "price", "profit", "return", "invest", "$", "pump", "hodl")


def tidy(line):
    """Strip surrounding space and reject anything the gate would refuse."""
    cleaned = line.strip()
    if not cleaned:
        print("error: pitch is empty or only whitespace", file=sys.stderr)
        sys.exit(1)
    if not LOWER_LIMIT <= len(cleaned) <= UPPER_LIMIT:
        print(
            "error: pitch is %d characters, gate needs %d-%d"
            % (len(cleaned), LOWER_LIMIT, UPPER_LIMIT),
            file=sys.stderr,
        )
        sys.exit(1)
    if "solana" not in cleaned.lower():
        print("error: pitch must name Solana, the network it pitches", file=sys.stderr)
        sys.exit(1)
    lowered = cleaned.lower()
    for word in OFF_SUBJECT:
        if word in lowered:
            print(
                "error: pitch must not pitch a coin, a price or a return (found %r)"
                % word,
                file=sys.stderr,
            )
            sys.exit(1)
    return cleaned


def main():
    parser = argparse.ArgumentParser(description="Write the Solana one-liner to entry.txt.")
    parser.add_argument("--output", default=None, help="directory to write entry.txt into; without it, MAKEFUN_OUTPUT_DIR, else /output")
    args = parser.parse_args()
    line = tidy(PITCH)
    target_dir = Path(args.output or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    print("wrote %s (%d characters)" % (target, len(line)))


if __name__ == "__main__":
    main()
