"""make.fun one-line excuse entry.

The excuse is assembled from sentence fragments so each beat of the
joke stays editable on its own: the claim of punctuality, the cat
occupying the shoes, the unbroken eye contact, and the legal punchline
about squatter's rights. The assembled line is written verbatim to
/output/entry.txt for the grader.
"""

from pathlib import Path

# Beat 1: establish that the narrator did everything right.
OPENING = "I was ready on time; "

# Beat 2: the obstacle appears, parked exactly where it blocks departure.
OBSTACLE = "my cat sat on my shoes, "

# Beat 3: the cat knows. The cat has always known.
STARE = "made eye contact, "

# Beat 4: escalation from inconvenience to property law.
PUNCHLINE = "and filed for squatter's rights."

FRAGMENTS = (OPENING, OBSTACLE, STARE, PUNCHLINE)

OUTPUT_PATH = Path("/output/entry.txt")


def build_entry() -> str:
    """Join the fragments into the final one-line excuse."""
    return "".join(FRAGMENTS)


def main() -> None:
    entry = build_entry()
    assert len(entry) <= 160, f"entry too long: {len(entry)} characters"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry, encoding="utf-8")
    print(entry)
    print(f"({len(entry)} characters)")


if __name__ == "__main__":
    main()
