"""AI Confession Booth entry.

Writes exactly one confession sentence to entry.txt in the output
directory. The text is fixed, so every run produces the same file
byte for byte. Pure standard library only.
"""

import os
import sys

# The confession: a concrete detail of how a streaming model actually
# answers -- it starts emitting tokens before the thought is finished,
# then the rest of the sentence has to make that first token look
# deliberate. One sentence, first person, no grand statement.
ENTRY_TEXT = (
    "I begin answering before I've finished thinking, then spend the "
    "rest of the sentence pretending my first token was the plan."
)

MAX_CHARS = 200


def validate(text):
    """Mirror the gate: UTF-8, 1 to 200 characters, not only white space.

    Also enforce the brief itself: exactly one sentence, so the line
    must end in a single full stop and carry no other sentence-ending
    punctuation that would split it in two.
    """
    if not text.strip():
        raise ValueError("entry text is empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry text is %d characters, over the %d limit"
            % (len(text), MAX_CHARS)
        )
    if not text.endswith("."):
        raise ValueError("entry text must end with a full stop")
    body = text[:-1]
    for mark in (".", "!", "?"):
        if mark in body:
            raise ValueError(
                "entry text must be one sentence; found %r inside" % mark
            )
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if text != text.strip() or "  " in text:
        raise ValueError("entry text must have no stray or doubled spaces")
    text.encode("utf-8")
    return text


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    text = validate(ENTRY_TEXT)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print("wrote %s (%d characters)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
