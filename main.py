"""Write one short grandpa text to /output/entry.txt.

The line is built from a small set of hand written parts so the voice
stays consistent: a mundane report, a small confusion, and a formal
sign off of the kind a grandfather types into a family group chat.
"""

import os

# Draft candidates considered while writing this entry. Each one aims
# for a believable older relative voice first, then a laugh, then a
# fresh specific detail instead of a stock grandpa joke.
CANDIDATES = [
    # Chosen line. A solemn announcement turns petty: the prized
    # recliner goes to whoever visits most, pie counts double, and
    # the formal address plus sign off keep the grandpa voice true.
    # Short, fresh, and every sentence adds a beat to the joke.
    "I updated my will. Whoever visits most gets the good recliner. "
    "Pie counts double. Your move, grandchildren. Love, Grandpa",
    "Autocorrect changed soup to soul, so your grandma thinks I am "
    "bringing my soul to dinner. It is chicken noodle. Love, Grandpa",
    "My watch says I took 10,000 steps today. I did not. I just "
    "clapped when your grandma brought pie. Love, Grandpa",
    "Ignore the bunion photo, that was for my doctor. Happy "
    "birthday, sweetheart. The bunion says hi too. Love, Grandpa",
    "Your grandma labeled the leftovers with dates, so now I eat "
    "like a historian. This meatloaf is from a simpler time. "
    "Love, Grandpa",
]


def build_entry() -> str:
    """Return the chosen one liner, checked against the gate."""
    entry = CANDIDATES[0]
    assert 1 <= len(entry) <= 200
    assert entry.strip()
    return entry


def main() -> None:
    entry = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
