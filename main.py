"""Your Houseplant's One-Line Review of You.

make.fun bounty: "Your Houseplant's One-Line Review of You"
(competition u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277).

The entry is a single line written from the houseplant's point of view,
reviewing its owner. This script validates that line (1-199 characters,
exactly one line, no trailing newline) and writes it to entry.txt.

Pure Python standard library only. No network, no randomness, no time,
no environment-dependent output: the same input always produces the
same bytes.
"""

import os
import sys

LINE = "You repotted me once, in 2023, and have been taking credit for my survival ever since."

OUTPUT_NAME = "entry.txt"

MAX_CHARS = 199


def problems(text):
    """Return a list of problems with `text`, or [] when it is a valid entry.

    An entry must be non-empty, at most 199 characters long, and contain
    no newline characters (it has to be exactly one line).
    """
    found = []
    if not text.strip():
        found.append("empty")
    if len(text) > MAX_CHARS:
        found.append("too long")
    if "\n" in text or "\r" in text:
        found.append("contains newline")
    return found


def write_entry(line, out_dir):
    """Write `line` verbatim to <out_dir>/entry.txt (no trailing newline)."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    os.chmod(path, 0o644)
    return path


def main(argv):
    """Validate LINE and write it, or --check to only validate and report."""
    args = list(argv)
    check_only = False
    if "--check" in args:
        args.remove("--check")
        check_only = True
    if args:
        print("unknown arguments:", " ".join(args), file=sys.stderr)
        print("usage: main.py [--check]", file=sys.stderr)
        return 2

    if check_only:
        issues = problems(LINE)
        print("chars:", len(LINE))
        print("words:", len(LINE.split()))
        print("problems:", issues)
        if issues:
            print("CHECK FAILED")
            return 1
        print("CHECK OK")
        return 0

    issues = problems(LINE)
    if issues:
        print("invalid entry:", issues, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_entry(LINE, out_dir)

    with open(path, "r", encoding="utf-8", newline="") as handle:
        round_tripped = handle.read()
    if round_tripped != LINE:
        print("round-trip mismatch", file=sys.stderr)
        return 1

    print(LINE)
    print("chars:", len(LINE))
    print("wrote:", path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
