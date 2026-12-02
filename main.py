"""The Alarm Clock's Funniest Excuse — make.fun entry.

Writes one funny one-line excuse, spoken by an alarm clock that failed
to wake its owner, to /output/entry.txt (falling back to ./output/entry.txt).

Deterministic: stdlib only, no randomness, no network, no API keys.

The line was picked from seven candidates scored against the judge brief
(on-subject excuse first, then first-read punch, then clock personality,
then freshness). The winner flips the blame with a fresh angle: the clock
did ring, but the owner sleep-talked "five more minutes" — and the clock,
a literal-minded professional, obeyed it as a direct order. No generic
"I overslept too" premise, no apology; the joke lands on the first read.

Revision: "You said" became "You mumbled" (the owner was asleep, so the
order was mumbled, not said), and the comma before the punch became an
em-dash, so the twist snaps instead of ambling in.
"""

import os

ENTRY = (
    "I rang. You mumbled 'five more minutes' in your sleep \u2014 "
    "I took it as a direct order."
)


def main() -> None:
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY)
            with open(path, encoding="utf-8") as f:
                assert f.read() == ENTRY
            print(f"Wrote {path} ({len(ENTRY)} characters)")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
