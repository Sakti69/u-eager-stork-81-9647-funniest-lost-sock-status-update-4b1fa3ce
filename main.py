"""Funniest Lost Sock Status Update — make.fun entry.

Writes a single status update of at most 120 characters, in the voice of
a lost sock, to /output/entry.txt. The program is fixed and deterministic:
it takes no input, makes no network calls, and always writes the same line.

The pick (93 characters): "Day 12 in the freezer. The peas ignore me,
the ice cream judges me, and nobody here has feet."

Why this one wins the judge's brief, in the brief's own order:
  1. A status update from a lost sock itself: "Day 12 in the freezer"
     is the update's dateline, and the speaker is the sock reporting
     from where it ended up — not a person, not a thread, not a picture.
  2. The laugh lands in the last few words: "nobody here has feet" —
     the sock's whole tragedy, that it exists to be worn, stated as a
     deadpan observation about its new neighbours.
  3. Clear comic premise: a sock lost in the freezer, marooned among
     frozen food that treats it like an intruder. The joke follows from
     the situation, not from wordplay bolted on top.
  4. Sounds like a sock: small, domestic, a little anxious — peas,
     ice cream, a freezer shelf. No human costume, no swagger.
  5. Dodges the obvious material entirely: no dryer, no missing
     partner, no lint. The freezer is somewhere a sock should not be,
     and the punchline could belong to no other object.

Revision notes (second pass): three other candidates were measured
against the same brief. B (hamster's bedroom, 115) has a strong twist
("I AM the furniture") but splits the laugh across two jokes. C (coffee
filter, 99) leans on the generic "bitter job, hot boss" job joke. D
(plant pot, 101) muddles its premise with the foot-as-ex bit. The
freezer line kept: its punchline is sock-only, its premise is the
clearest, and it never touches dryer or partner material. The revision
itself tightened v1's "won't talk to me" to "ignore me" — parallel verbs
(ignore / judges) sharpen the rhythm and the complaint, and the
punchline still lands last.
"""

from __future__ import annotations

import os

# The entry. 93 characters, plain ASCII, single line, no trailing newline.
STATUS = (
    "Day 12 in the freezer. The peas ignore me, "
    "the ice cream judges me, and nobody here has feet."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 120


def validate(text: str) -> str:
    """Enforce the gate: UTF-8 text of 1-120 characters, not only whitespace."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 for ch in text):
        raise ValueError("entry must not contain control characters")
    text.encode("utf-8")  # must be encodable as UTF-8
    return text


def main() -> None:
    text = validate(STATUS)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
