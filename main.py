#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Writes one single-line product review of being an adult to
/output/entry.txt: witty, painfully honest, specific, in the voice of a
store review. Deterministic: the sentence is fixed, and the program checks
it against its pinned SHA-256 and exact byte count before writing it out,
so a changed output can never slip through silently.
"""

import hashlib
import os
import sys

# The entry: one sentence, 19 words, 108 characters, a single line.
SENTENCE = (
    "Adulthood sold me freedom and delivered rent, laundry, "
    "and a knee that predicts rain \u2014 one star, no returns."
)

# Pinned expectations for the exact bytes written to /output/entry.txt.
EXPECTED_SHA256 = "160e4e9c15de8e59085f88e40d6e0cd515f93a6d85815e0519710d909b511894"
EXPECTED_BYTES = 110
EXPECTED_CHARS = 108
MAX_WORDS = 25
MAX_CHARS = 160


def check_sentence(text: str) -> bytes:
    """Validate the sentence against the competition gate, then pin it."""
    if not text or not text.strip():
        raise SystemExit("entry is empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if len(text.split()) > MAX_WORDS:
        raise SystemExit(f"entry is {len(text.split())} words, over the {MAX_WORDS} cap")
    if len(text) != EXPECTED_CHARS:
        raise SystemExit(
            f"entry is {len(text)} chars, expected {EXPECTED_CHARS}"
        )
    data = text.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        raise SystemExit(
            f"entry is {len(data)} bytes, expected {EXPECTED_BYTES}"
        )
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(f"entry sha256 {digest} does not match the pinned value")
    return data


def main() -> int:
    data = check_sentence(SENTENCE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as handle:
        handle.write(data)
    with open(out_path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise SystemExit("read-back mismatch: entry.txt differs from the checked bytes")
    print(f"wrote {len(data)} bytes to {out_path}")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
