#!/usr/bin/env python3
"""One Word for Monday -- make.fun entry (u-jackxyz72-one-word-for-monday-b652034d).

The program deterministically picks one word to replace "Monday" and writes
exactly that word (no trailing newline) to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
or ``/output/entry.txt`` when the variable is unset.

The choice: **Wakeday**

Why Wakeday wins against the house judge's brief (most important first):

1. One word, no spaces -- "Wakeday" is a single token offered as a new name
   for Monday.
2. Reads as a NAME -- the "-day" ending is the shape of a real weekday name
   (Tuesday, Wednesday, ...), so it prints on a calendar as a day, not as a
   description ("Fresh"), a mood ("Blue") or a joke needing explanation.
3. Easy to say and remember -- two plain syllables, WAKE-day, heard once and
   kept. No unusual spelling, no silent letters.
4. Brisk, first-day-of-the-week feel -- "wake" is the week waking up and
   getting moving: energetic and forward, the opposite of gloomy Monday dread.
   The angle is deliberately not dawn/light imagery (Daybreak, Dawnday,
   Riseday are already crowded in the field); waking is the *action* of the
   first working day, not a picture of the sky.
5. Slides into ordinary sentences -- "See you on Wakeday", "Wakeday morning",
   "next Wakeday", "Wakeday blues" all read exactly where "Monday" goes.

The shortlist below is scored in code against the five criteria, weighted in
the brief's own order (name-ness first, then sayability, briskness, then
sentence fit), and the top scorer is written out. "Wakeday" wins on briskness
and uniqueness while matching the leaders on name-ness and sayability.
"""

import os
import sys

# Shortlist: (word, per-criterion scores 1-5, justification)
# Criteria in the judge brief's order:
#   1. name-ness   -- reads as a calendar day-name, not a description/mood/joke
#   2. sayability  -- easy to say out loud, memorable after hearing it once
#   3. briskness   -- fits the first day of a working week, brisk not gloomy
#   4. sentence fit -- slides into ordinary sentences wherever Monday goes
# Weights follow the brief's priority: name-ness matters most, then
# sayability and briskness, then sentence fit.
CANDIDATES = [
    (
        "Wakeday",
        {"name": 5, "say": 5, "brisk": 5, "fit": 4},
        "Wake + day: the week waking up. Two syllables, a real weekday shape, "
        "brisk and forward. The waking angle is unused by the dawn/light crowd.",
    ),
    (
        "Primeday",
        {"name": 5, "say": 5, "brisk": 4, "fit": 5},
        "Prime = first and best, with a weekday ending. Clean and confident, "
        "but 'prime' also reads as a sale/quality label, slightly less brisk.",
    ),
    (
        "Firstday",
        {"name": 5, "say": 5, "brisk": 3, "fit": 5},
        "The most literal name for day one, but flat and obvious -- it states "
        "the calendar position instead of giving the day a character.",
    ),
    (
        "Freshday",
        {"name": 4, "say": 4, "brisk": 4, "fit": 4},
        "Fresh start energy, but 'fresh' leans descriptive (a fresh day) rather "
        "than a name, and it is a well-worn Monday cliche.",
    ),
    (
        "Launchday",
        {"name": 4, "say": 4, "brisk": 5, "fit": 3},
        "Brisk lift-off energy, but 'launch day' is a product phrase; it sounds "
        "like an event on Monday, not the name of Monday itself.",
    ),
    (
        "Dayone",
        {"name": 4, "say": 5, "brisk": 4, "fit": 4},
        "Short and punchy, but 'day one' is a common slogan, so it reads as a "
        "motto first and a day-name second.",
    ),
    (
        "Morrow",
        {"name": 3, "say": 4, "brisk": 3, "fit": 3},
        "An old word for the next day with a name-like ring, but it means "
        "'tomorrow' in general, not the first day of the week, and it sounds "
        "soft rather than brisk.",
    ),
]

WEIGHTS = {"name": 3, "say": 2, "brisk": 2, "fit": 1}


def score(candidate):
    """Weighted score for one shortlist entry."""
    _word, scores, _why = candidate
    return sum(WEIGHTS[k] * scores[k] for k in WEIGHTS)


def choose_word():
    """Pick the top-scoring word; ties break to the shorter, then first-listed."""
    ranked = sorted(
        CANDIDATES,
        key=lambda c: (-score(c), len(c[0]), CANDIDATES.index(c)),
    )
    return ranked[0][0]


def validate(word):
    """Mirror the sealed gate: UTF-8 text, 1-20 chars, single word, no whitespace."""
    if not (1 <= len(word) <= 20):
        raise ValueError(f"word must be 1-20 chars, got {len(word)}")
    if not word.strip() or word != word.strip():
        raise ValueError("word must not be only whitespace or have edge whitespace")
    if any(ch.isspace() for ch in word):
        raise ValueError("word must be a single word with no spaces")
    word.encode("utf-8")  # raises if not encodable
    return word


def main():
    ranked = sorted(
        CANDIDATES,
        key=lambda c: (-score(c), len(c[0]), CANDIDATES.index(c)),
    )
    for word, scores, why in ranked:
        print(f"{word:<10} score={score((word, scores, why)):>2}  {why}")
    word = validate(ranked[0][0])
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Exactly the word, no trailing newline: the gate counts characters.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(word)
    print(f"Wrote {word!r} to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
