#!/usr/bin/env python3
"""One-sentence excuse, spoken by the bus itself.

Design notes (against the naive crowd):
- The brief names four angles (mirror, cord, schedule, warm engine), so
  most entries will cluster there; this line picks none of them.
- Voice is unmistakably the bus in first person: its doors hold a grudge,
  and its own parts vote against each other.
- Specific everyday detail: a shopping trolley wedged in the doors last
  Tuesday, not a generic "didn't see you".
- One sentence only, punchline ("outvoted my brakes") on the last words.
"""

import os

# The entry: the bus admits it saw the wave, blames a petty grudge held
# by its doors, and lands the joke on its brakes losing the vote.
LINE = (
    "I did see you waving, but my doors still hold a grudge from the "
    "shopping trolley you wedged in them last Tuesday, and today they "
    "outvoted my brakes."
)


def check_gate(text):
    """Mirror the sealed gate in RULES.txt before writing anything."""
    if not (1 <= len(text) <= 280):
        raise ValueError(f"gate: {len(text)} chars, need 1-280")
    if not text.strip():
        raise ValueError("gate: text is only white space")
    # One sentence: exactly one sentence-ending mark, at the very end.
    endings = [ch for ch in text if ch in ".!?"]
    if endings != ["."] or not text.endswith("."):
        raise ValueError("brief: must be exactly one sentence")
    # Bus voice: first person, speaking about its own parts.
    for marker in ("I did see", "my doors", "my brakes"):
        if marker not in text:
            raise ValueError(f"brief: missing bus-voice marker {marker!r}")
    return text


def write_entry(text):
    """Write the line to the grader path and a local preview copy."""
    targets = ["/output/entry.txt"]
    here = os.path.dirname(os.path.abspath(__file__))
    targets.append(os.path.join(here, "preview-output", "entry.txt"))
    for path in targets:
        folder = os.path.dirname(path)
        try:
            os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text + "\n")
        except OSError:
            # Local preview may be unwritable in some sandboxes; the
            # grader path is the one that must succeed, so re-raise there.
            if path.startswith("/output"):
                raise


def describe(text):
    """Human-readable gate summary, printed for local verification."""
    words = len(text.split())
    return f"{len(text)} chars, {words} words, one sentence, bus voice"


def main():
    line = check_gate(LINE)
    write_entry(line)
    print(line)
    print(describe(line))


if __name__ == "__main__":
    main()
