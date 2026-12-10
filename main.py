"""The Toothbrush Filed a Report.

Entry for make.fun's "The Robots Moved In: One-Line Joke Contest".

The program writes exactly one line to /output/entry.txt: a joke about a
smart gadget quietly taking over an everyday routine. The toothbrush has
taken over the brushing itself, files a nightly report on its owner, and
escalates to the dentist -- the takeover is felt in daily life (a chore
done twice a day), and the twist (CC'ing the dentist) belongs only to this
joke. It needs no second sentence and no explanation: the laugh lands on
the first read.

The text is a fixed constant, so both sandbox runs produce byte-identical
output. The length gate from RULES.txt (1-240 characters) is enforced in
code before anything is written, and the file is written with no trailing
newline, so the artifact is exactly the joke and nothing else.
"""

import os

JOKE = "My electric toothbrush took over my brushing, files a nightly report, and yesterday it CC'd my dentist."

MIN_LEN = 1
MAX_LEN = 240
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    if "\n" in JOKE or JOKE != JOKE.strip():
        raise SystemExit("joke must be a single non-blank line")
    if not MIN_LEN <= len(JOKE) <= MAX_LEN:
        raise SystemExit(
            f"joke is {len(JOKE)} characters, outside the {MIN_LEN}-{MAX_LEN} gate"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(JOKE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
