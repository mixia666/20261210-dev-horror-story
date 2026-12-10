#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story: one sentence, one scare.

The program writes a single-sentence developer horror story to
/output/entry.txt. Two real nightmares share the sentence: the deploy
goes out on a Friday night, and the database's only backup is not a
backup at all - a screenshot of the schema from March. The scare lands
in the final clause, when the safety net is revealed to be no net.
Gate: 1-200 characters, exactly one sentence, one line.
"""

import os
import re

# The setup names the first nightmare; the payoff names the second and
# turns it: the backup is a screenshot, so there is nothing to restore.
_SETUP = "I deployed on Friday night, and the only backup of the database"
_PAYOFF = "was a screenshot of the schema I took in March."
STORY = f"{_SETUP} {_PAYOFF}"


def main() -> None:
    text = STORY.strip()
    # Gate checks, mirrored locally: 1-200 chars, exactly one sentence.
    assert 1 <= len(text) <= 200, f"story is {len(text)} chars, must be 1-200"
    assert "\n" not in text, "story must be a single line"
    assert text.strip(), "story must not be only whitespace"
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", text) if s]
    assert len(sentences) == 1, f"story has {len(sentences)} sentences, must be 1"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)

    print(f"Wrote {len(text)} chars to /output/entry.txt")
    print(text)


if __name__ == "__main__":
    main()
