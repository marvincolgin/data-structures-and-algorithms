import random

import pytest

from algorithms.bubble_sort.bubble_sort import bubble_sort


def test_func_exists() -> None:
    assert bubble_sort([1]) == [1]


def test_sort() -> None:
    assert bubble_sort([1, 5, 3, 2, 4]) == [1, 2, 3, 4, 5]


def test_all_same() -> None:
    assert bubble_sort([3, 3, 3, 3, 3, 3, 3]) == [3, 3, 3, 3, 3, 3, 3]


def test_sort_zero() -> None:
    with pytest.raises(ValueError):
        bubble_sort([])


def test_sort_lots() -> None:
    values = [random.randint(1, 1000) for _ in range(1000)]
    expected = sorted(values)
    assert bubble_sort(values) == expected


def test_sorts_in_place() -> None:
    values = [3, 1, 2]
    assert bubble_sort(values) is values
    assert values == [1, 2, 3]
