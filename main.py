#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes exactly one text -- a sentence said out loud in a room and
immediately regretted, with at most one sentence of context before
it -- to /output/entry.txt.

The moment: a video call is on speaker in an open-plan office, so
every colleague nearby can hear it. The speaker, mid-sentence,
realises the whole room has been listening. The context sentence
makes the room visible (video call, speaker, open office); the
speech line carries the regret on its own -- the "Wait" is the
instant the speaker understands they were overheard -- and it
sounds said, not written, with the unevenness of interrupted
speech.
"""

import os

# One text, 80 characters: inside the 1-140 character gate.
TEXT = (
    "The video call was on speaker in the open office. "
    "'Wait \u2014 you guys can hear me?'"
)

MAX_CHARS = 140


def main() -> None:
    text = " ".join(TEXT.split())
    assert text, "entry must not be empty"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    assert len(text) <= MAX_CHARS, (
        f"entry is {len(text)} chars, over the {MAX_CHARS} limit"
    )
    # The gate reads /output/entry.txt as UTF-8 text; write the text
    # with no trailing newline so the file holds exactly the entry.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Read it back and confirm the file on disk is byte-for-byte the
    # text we meant to ship: a stray newline or a mangled em dash
    # would fail the gate, and this is cheaper than a rejected entry.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "entry.txt on disk differs from the text"
    print(f"{text} ({len(text)} chars)")


if __name__ == "__main__":
    main()
