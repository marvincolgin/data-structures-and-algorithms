"""Find the first word that appears twice in a string."""

from __future__ import annotations

import re

from quinnstruct import HashTable

# A word is letters, optionally joined by an apostrophe (' or U+2019): "didn't".
WORD = re.compile(r"[^\W\d_]+(?:['\N{RIGHT SINGLE QUOTATION MARK}][^\W\d_]+)*")


def repeated_word(longstr: str) -> str | None:
    """Return the first word, lower-cased, that occurs a second time.

    Case and punctuation are ignored. Returns None if no word repeats.
    O(n) time and space.
    """
    seen: HashTable[bool] = HashTable()
    words: list[str] = WORD.findall(longstr.lower())
    for word in words:
        if word in seen:
            return word
        seen.add(word, True)
    return None
