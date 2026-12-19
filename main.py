"""Cat's Out-of-Office, v2.

The line is built in the order the judge reads it: the auto-reply
frame, the owner-on-vacation setup, the cat's inbox triage (urgent
mail gets an eleven-minute stare), and the exit as if insulted, left
as the final words. One line, at most 200 characters, written to
/output/entry.txt.
"""

import os

FRAME = "Out of office:"
SETUP = "my human is on vacation"
# Inbox triage, feline style: urgent things are stared at, at length.
TRIAGE = "I will stare at urgent emails for eleven minutes"
PAYOFF = "then leave the room as if they insulted me."
CHARACTER_CAP = 200


def entry():
    return f"{FRAME} {SETUP}, so {TRIAGE}, {PAYOFF}"


def main():
    text = entry()
    assert 1 <= len(text) <= CHARACTER_CAP, len(text)
    assert "\n" not in text and text.strip() == text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
