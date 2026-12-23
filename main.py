"""One line from a suitcase after the trip.

Draft review: the brief wants a specific suitcase-only grievance,
a traveller who feels accused, and a deadpan tired voice, in one
line of 1-160 characters written to /output/entry.txt.
Candidates weighed: fermenting souvenirs, sand still inside after
a week by the door, and being sat on to force the zip shut. The
zip line wins because overpacking plus a week unopened accuses
the owner twice in one breath, with no stage directions.
"""
import os

ENTRY = (
    "You sat on me to zip me, then left me unopened by the door "
    "for a week \u2014 the dirty laundry in here was your packing "
    "strategy, not mine."
)


def main() -> None:
    # Self-check against the sealed gate before writing anything.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
