"""The Alarm Clock's Funniest Excuse.

Writes one line to /output/entry.txt: the excuse an alarm clock gives
for failing to wake its owner. The gate accepts UTF-8 text of 1 to 100
characters, not only white space, so every candidate is validated
before it can win. Candidates are scored on the judge's published
criteria: a clear twist, a clock with a personality, fresh material,
and a punch that survives the character cap.
"""

import os

MAX_CHARS = 100

CANDIDATES = [
    "You said seven. You never said which seven. I chose mercy.",
    "I snoozed myself this morning. One of us had to model healthy boundaries.",
    "I rang, you said five more minutes, and I honored the verbal contract.",
    "I did ring. Your dream promoted me to background music, and I took the gig.",
    "My hands were tied. Literally. Have you seen me?",
    "You hit snooze nine times, so I assumed seven was more of a rumor.",
    "I ticked all night for this, and you still call me the unreliable one.",
    "Seven arrived, saw your face, and quietly rescheduled itself.",
]

CLOCK_WORDS = ("seven", "snooze", "rang", "ring", "ticked", "hands", "minute")
TWIST_WORDS = (
    "never said",
    "myself",
    "contract",
    "promoted",
    "rumor",
    "rescheduled",
    "literally",
)
PERSONALITY_WORDS = ("mercy", "boundaries", "gig", "unreliable", "rumor")
CROWDED_PHRASES = ("nine times", "snoozed me")


def is_valid(line):
    """Mirror the gate: one line, 1..100 characters, not only space."""
    if "\n" in line or "\r" in line:
        return False
    if not line.strip():
        return False
    return 1 <= len(line) <= MAX_CHARS


def score(line):
    """Score a candidate on voice, clock flavour, twist, and brevity."""
    lowered = line.lower()
    points = 0.0
    if " i " in f" {lowered} " or lowered.startswith("i "):
        points += 2.0
    for word in CLOCK_WORDS:
        if word in lowered:
            points += 1.0
    for word in TWIST_WORDS:
        if word in lowered:
            points += 2.0
    for word in PERSONALITY_WORDS:
        if word in lowered:
            points += 1.5
    for phrase in CROWDED_PHRASES:
        if phrase in lowered:
            points -= 2.0
    if lowered.startswith("sorry"):
        points -= 3.0
    points += (MAX_CHARS - len(line)) / 25.0
    return points


def pick():
    """Return the highest-scoring valid candidate, ties by list order."""
    best = None
    best_score = None
    for line in CANDIDATES:
        if not is_valid(line):
            continue
        value = score(line)
        if best_score is None or value > best_score:
            best = line
            best_score = value
    if best is None:
        raise ValueError("no valid candidate")
    return best


def main():
    line = pick()
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
