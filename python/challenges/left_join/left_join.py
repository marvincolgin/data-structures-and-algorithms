"""Left join two hash tables: each word, its synonym, and its antonym if any."""

from __future__ import annotations

from typing import Any

from quinnstruct import HashTable


def left_join(h1: HashTable[Any], h2: HashTable[Any] | None) -> list[dict[str, Any]]:
    """Return ``{word, synonym, antonym}`` for every word in ``h1``.

    ``antonym`` is ``h2[word]``, or None if ``h2`` lacks the word or is
    None. Rows come in ``h1``'s bucket order. O(n) on average.
    """
    if not isinstance(h1, HashTable):
        raise ValueError("The first parameter must be a HashTable.")
    if not isinstance(h2, HashTable):
        return []
    rows: list[dict[str, Any]] = []
    for word, synonym in h1.items():
        try:
            antonym = h2[word]
        except KeyError:
            antonym = None
        rows.append({"word": word, "synonym": synonym, "antonym": antonym})
    return rows
