"""Two Drops Left: The Passive-Aggressive Coffee Machine Note entry.

Writes exactly one note to /output/entry.txt, deterministically,
with no inputs or assets.  The field is crowded
with homeopathic coffee, legally-not-empty and the drops preserved
as evidence, so this note skips the chemistry and goes for office
governance instead: two drops is just enough coffee for the pot to
show up at the morning meeting and answer for itself.  The surface
stays lovely and polite; the sting is that somebody else is being
sent in your place.
"""

import os

LINE = (
    "Lovely, two drops left — just enough for the pot to attend "
    "the 9:30 stand-up in your place and explain itself."
)  # 110 characters


def main() -> None:
    # Gate: UTF-8 text of 1 to 180 characters, not only white space.
    # Release revision leaves the entry note itself unchanged.
    assert 1 <= len(LINE) <= 180 and "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
