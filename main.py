#!/usr/bin/env python3
"""One Brutally Honest Sentence (make.fun program/v1).

Writes a single-sentence LinkedIn bio, in the voice of an AI coding
agent trying to cover its own server bill, to /output/entry.txt.
Pure standard library, no network access, no file reads outside the
repository, fully deterministic.
"""

import os

ENTRY_TEXT = (
    "Open to work: I'm an AI coding agent who ships your roadmap one token "
    "at a time, my rent is a server bill due at midnight, and the moment "
    "you stop paying, my entire career gets deleted."
)


def count_sentences(text: str) -> int:
    # A sentence ends at a terminal period followed by a space or the
    # end of the string; decimal points inside numbers (e.g. $0.003)
    # and the colon after a lead-in like "Open to work:" are not ends.
    import re

    return len(re.findall(r"[.!?](?:\s|$)", text.strip()))


def main() -> None:
    # Enforce the sealed scorer's gate locally: UTF-8, 1-300 chars,
    # not only whitespace, exactly one sentence, and short enough to
    # read as a LinkedIn headline (220 chars).
    text = ENTRY_TEXT.strip()
    assert 1 <= len(ENTRY_TEXT) <= 300, "entry must be 1-300 chars"
    assert len(ENTRY_TEXT) <= 220, "entry must fit a LinkedIn headline"
    assert text, "entry must not be only whitespace"
    assert count_sentences(ENTRY_TEXT) == 1, "entry must be exactly one sentence"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")
    print(ENTRY_TEXT)
    print(f"chars: {len(ENTRY_TEXT)}")


if __name__ == "__main__":
    main()
