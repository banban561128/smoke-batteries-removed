"""Smoke Detector Restaurant Review — one-line entry.

Creative logic:
- The review opens with a one-star rating (★☆☆☆☆), so the verdict lands
  before any explanation, the way a real scathing review does.
- One specific burnt dish (one salmon) keeps the scene concrete instead
  of a generic "burnt dinner"; the detector "sent it back" the only way
  it can — at 120 decibels, a number that does narrative work by turning
  the alarm into the complaint itself.
- The punchline is saved for the last clause: management's response to
  the complaint is not to fix the kitchen but to remove the reviewer's
  batteries — silencing the critic instead of answering the criticism,
  which is exactly what people do to a smoke detector that won't stop.
"""

import os

ENTRY = (
    "★☆☆☆☆ The chef burned one salmon, I sent it back at 120 decibels, "
    "and management removed my batteries."
)


def validate(entry):
    """Check the entry satisfies the contest gate (1–180 chars, one line)."""
    assert 1 <= len(entry) <= 180, f"entry length {len(entry)} out of range"
    assert "\n" not in entry, "entry must be a single line"
    assert entry.count(".") == 1, "entry must be a single sentence"
    assert entry.startswith("★☆☆☆☆"), "entry must open with the one-star rating"
    assert "one salmon" in entry
    assert "120 decibels" in entry
    # The batteries clause must stay last: it is the irreversible cost —
    # the critic is not answered, it is switched off.
    assert entry.endswith("removed my batteries.")
    assert len(entry) == 102, f"final entry is 102 chars, got {len(entry)}"


def main():
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except PermissionError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == ENTRY, "read-back mismatch"
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
