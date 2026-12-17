import random

import pytest

from algorithms.quick_sort.quick_sort import quick_sort


def test_func_exists() -> None:
    assert quick_sort([1]) == [1]


def test_sort() -> None:
    assert quick_sort([1, 5, 3, 2, 4]) == [1, 2, 3, 4, 5]


def test_all_same() -> None:
    assert quick_sort([3, 3, 3, 3, 3, 3, 3]) == [3, 3, 3, 3, 3, 3, 3]


def test_sort_zero() -> None:
    with pytest.raises(ValueError):
        quick_sort([])


def test_sort_lots() -> None:
    values = [random.randint(1, 1000) for _ in range(1000)]
    expected = sorted(values)
    assert quick_sort(values) == expected


def test_sorts_in_place() -> None:
    values = [3, 1, 2]
    assert quick_sort(values) is values
    assert values == [1, 2, 3]


def test_sort_other() -> None:
    # In 2019 this test shared the name test_sort with the next one, so it
    # never ran; it also asserted True == False while the sort was unfinished.
    assert quick_sort([5, 15, 3, 9, 10]) == [3, 5, 9, 10, 15]
