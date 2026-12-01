"""Pitch a Game in One Line — entry program.

Writes a single original game pitch line (<=140 chars) to
/output/entry.txt. Deterministic: the same line every run.

Candidate lines considered (scored against the judge criteria in
order: one-line pitch naming game + hook, originality, clarity,
concrete moment of play, no filler):
  1. DEAD LETTERS — postman for the dead; a letter from your own
     grave arrives tonight. Strongest: original premise, instantly
     clear, one concrete moment, every word earns its place.
  2. ECHO AUCTION — bidding on memories at a black-market auction.
     Original, but the moment is less immediate.
  3. STATIC HARVEST — harvesting TV static; one channel airs
     tomorrow's news. Good hook, slightly less clear at first read.
  4. PAPER TIDE — origami boats carry a village's debts; one folds
     into a shark. Charming but the stakes are softer.
  5. LAST LIBRARIAN — books rewrite themselves; your own biography
     appears on the restricted shelf. Closest to a familiar trope.
Winner: candidate 1, DEAD LETTERS (110 characters).
"""

import os

ENTRY = (
    "DEAD LETTERS: you deliver mail to the dead, and tonight a letter "
    "addressed to you arrives from your own grave."
)


def main() -> None:
    # Pure and deterministic: no input, no randomness, no network.
    # The file holds exactly one line plus a trailing newline; the
    # line itself is 110 characters, inside the 1-140 gate.
    assert 1 <= len(ENTRY) <= 140, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip() == ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
