#!/usr/bin/env python3
"""The Funniest Excuse for Missing a Meeting.

The joke in three beats, all self-incriminating. Beat one: instead
of joining the meeting late like a functioning adult, the employee
spent the meeting itself rehearsing the apology for forty-five
minutes -- the cowardice is the confession. Beat two: the rehearsal
worked, and the apology was delivered flawlessly, but to Priyanka, a
named coworker, so it reads as a real blurted admission rather
than a crafted gag. Beat three, the punchline held to the final
words: Priyanka was not even invited, so the flawless performance
had no audience that mattered, and the boss is now hearing the
apology second-hand, worse. Deadpan throughout, sayable out loud
in one breath, no preamble beyond a natural "Sorry,".

Gate: /output/entry.txt, UTF-8, 1-150 characters, at most 20 words,
exactly one sentence. The grader mounts /bot read-only, so this
script only ever writes to /output/entry.txt (or to argv[1] when
given, for local testing) -- never beside itself.
"""

import os
import sys

ENTRY = (
    "Sorry, I spent the meeting rehearsing this apology for "
    "forty-five minutes, delivered it flawlessly to Priyanka, who "
    "wasn't even invited."
)


def main() -> None:
    assert ENTRY.strip(), "entry must be non-blank"
    assert 1 <= len(ENTRY) <= 150, f"entry length {len(ENTRY)} outside 1-150"
    assert len(ENTRY.split()) <= 20, (
        f"entry has {len(ENTRY.split())} words, over the 20-word limit"
    )
    # Exactly one sentence: a single '.' and it is the final character.
    # No internal periods (no abbreviations) anywhere in the line.
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), (
        "entry must be exactly one sentence ending in a single period"
    )

    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
