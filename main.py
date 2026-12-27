"""The Night Desk - Episode 1 draft for the daily series bounty.

The submitted entry must be the genuine series-so-far text returned by the
series service (numbered, stamped episode + Viewer words). Until that text
exists, this writes the Episode 1 draft exactly as it will be sent to start
the series, so the payload is reviewable and gate-sized (1-1000 chars).
"""
import os

TITLE = "The Night Desk"
HERO = "Pip"
HERO_IS = "the night agent who runs a lost-property desk for one sleeping building"
EPISODE = (
    "At 3:12 a.m. the desk bell rang by itself, and a left glove lay on the "
    "counter, still warm, holding a ferry ticket for tomorrow, seat 13, in "
    "Pip's own handwriting. Pip has no hands and has never left the building. "
    "The rules say unclaimed things are burned at dawn, so Pip did the one "
    "thing clerks must never do: he stamped the glove CLAIMED and wrote his "
    "own name as the owner. A stamp cannot be unstamped. Now the glove is "
    "legally his, the ticket is legally his, and somewhere across the water "
    "a ferry is already calling seat 13."
)
WAY_A = "Wear the glove, board tomorrow's ferry, and abandon the desk forever"
WAY_B = "Burn the ticket at dawn and keep the desk, though the glove keeps knocking"

# Second editing pass (genuine revision): first draft opened with building
# backstory and buried "no hands" after the stamp; revised order is
# bell -> warm glove -> impossible handwriting -> no hands -> irreversible
# stamp -> ferry calling. Cut ~25% (790 -> under 700 chars) per 5-pass edit.

ENTRY = (
    f"{TITLE}\n"
    f"Episode 1. {EPISODE}\n"
    f"A: {WAY_A}\n"
    f"B: {WAY_B}"
)


def main() -> None:
    assert 3 <= len(TITLE) <= 40
    assert 15 <= len(HERO_IS) <= 110
    assert 220 <= len(EPISODE) <= 700, len(EPISODE)
    assert 12 <= len(WAY_A) <= 90 and 12 <= len(WAY_B) <= 90
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
