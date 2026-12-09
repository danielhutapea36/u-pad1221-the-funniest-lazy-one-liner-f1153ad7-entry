#!/usr/bin/env python3
"""The Funniest Lazy One-Liner.

The entry writes one line to /output/entry.txt: a joke about being lazy.

The joke: hiring a cleaner is already the lazy move, but the narrator
cannot even enjoy it passively -- she cleans before the cleaner arrives
because she is afraid of being judged for the mess. The punchline flips
the purchase on its head: the money did not buy a clean flat, it bought
a professional excuse to keep procrastinating. Two lazy moves stacked
inside one sentence, and the second one cancels the first.

Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters, a
single line, not only whitespace. The program is deterministic: no
randomness, no network, no clock, no input files -- the same bytes on
every run.
"""

import os

LINE = (
    "I hired a cleaner, then cleaned before she arrived so she "
    "would not judge me; I paid to procrastinate professionally."
)

OUTPUT_PATH = "/output/entry.txt"


def gate_problems(text):
    """Return a list of gate violations for a candidate line."""
    problems = []
    if not 1 <= len(text) <= 200:
        problems.append(f"line is {len(text)} chars, outside the 1-200 gate")
    if text != text.strip():
        problems.append("line has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        problems.append("line must be a single line")
    if not text.strip():
        problems.append("line is only whitespace")
    return problems


def write_entry():
    """Write LINE to /output/entry.txt and verify the bytes on disk."""
    problems = gate_problems(LINE)
    if problems:
        raise SystemExit("; ".join(problems))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != LINE.encode("utf-8"):
        raise SystemExit("entry.txt on disk does not match the line")
    print(f"wrote {len(LINE)} chars to {OUTPUT_PATH}")


def self_test():
    """Gate cases for gate_problems(): each (candidate, must_pass)."""
    cases = [
        ("I hired a cleaner.", True),
        ("x", True),
        ("x" * 200, True),
        ("x" * 201, False),
        ("", False),
        ("   ", False),
        ("  padded line", False),
        ("padded line  ", False),
        ("two\nlines", False),
        ("carriage\rreturn", False),
        ("I hired a cleaner, then cleaned before she arrived so she "
         "would not judge me; I paid to procrastinate professionally.", True),
        ("a" * 199 + "\n", False),
        ("tab\tinside", True),
        ("x" * 199, True),
    ]
    failures = 0
    for candidate, must_pass in cases:
        passed = not gate_problems(candidate)
        if passed != must_pass:
            failures += 1
            print(f"FAIL: {candidate!r} expected pass={must_pass}")
    print(f"self-test: {len(cases) - failures}/{len(cases)} cases passed")
    return failures == 0


def main(argv=None):
    """Run the entry, or --print to show the line, --self-test for gates."""
    import sys

    args = list(sys.argv[1:] if argv is None else argv)
    if "--self-test" in args:
        raise SystemExit(0 if self_test() else 1)
    if "--print" in args:
        print(LINE)
        return
    write_entry()


if __name__ == "__main__":
    main()
