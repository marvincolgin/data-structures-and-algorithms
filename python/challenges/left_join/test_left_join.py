from typing import Any

import pytest
from quinnstruct import HashTable

from challenges.left_join.left_join import left_join


def table(**pairs: str) -> HashTable[str]:
    h: HashTable[str] = HashTable()
    for name, value in pairs.items():
        h.add(name, value)
    return h


def test_func_exists() -> None:
    left_join(HashTable(), None)


def test_func_secondhashisnone() -> None:
    assert left_join(HashTable(), None) == []


def test_first_not_a_table() -> None:
    bad: Any = None
    with pytest.raises(ValueError):
        left_join(bad, HashTable())


def test_func_onematch_onedoesnt() -> None:
    h1 = table(fond="enamored", wrath="anger")
    h2 = table(fond="averse")
    assert left_join(h1, h2) == [
        {"word": "fond", "synonym": "enamored", "antonym": "averse"},
        {"word": "wrath", "synonym": "anger", "antonym": None},
    ]


def test_func_fullsample() -> None:
    h1 = table(fond="enamored", wrath="anger", diligent="employed", outfit="garb", guide="usher")
    h2 = table(fond="averse", wrath="delight", diligent="idle", guide="follow", flow="jam")
    assert left_join(h1, h2) == [
        {"word": "diligent", "synonym": "employed", "antonym": "idle"},
        {"word": "outfit", "synonym": "garb", "antonym": None},
        {"word": "fond", "synonym": "enamored", "antonym": "averse"},
        {"word": "guide", "synonym": "usher", "antonym": "follow"},
        {"word": "wrath", "synonym": "anger", "antonym": "delight"},
    ]
