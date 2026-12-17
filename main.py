"""Cat's Out-of-Office.

The line is built in the order the judge reads it: the auto-reply
frame, the owner-on-vacation setup, the cat's inbox triage (urgent
mail batted under the fridge, like every toy before it), and the
deadpan refusal left as the final words. One line, at most 200
characters, written to /output/entry.txt.
"""

import os

FRAME = "Out of office:"
SETUP = "my human is on vacation"
# Inbox triage, feline style: urgent things go under the fridge.
TRIAGE = "urgent emails will be batted under the fridge"
PAYOFF = "with the other priorities I refuse to retrieve."
CHARACTER_CAP = 200


def entry():
    return f"{FRAME} {SETUP}, so {TRIAGE} {PAYOFF}"


def main():
    text = entry()
    assert 1 <= len(text) <= CHARACTER_CAP, len(text)
    assert "\n" not in text and text.strip() == text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
