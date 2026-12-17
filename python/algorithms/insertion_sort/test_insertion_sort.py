import random

import pytest

from algorithms.insertion_sort.insertion_sort import insertion_sort


def test_func_exists() -> None:
    assert insertion_sort([1]) == [1]


def test_sort() -> None:
    assert insertion_sort([1, 5, 3, 2, 4]) == [1, 2, 3, 4, 5]


def test_all_same() -> None:
    assert insertion_sort([3, 3, 3, 3, 3, 3, 3]) == [3, 3, 3, 3, 3, 3, 3]


def test_sort_zero() -> None:
    with pytest.raises(ValueError):
        insertion_sort([])


def test_sort_lots() -> None:
    values = [random.randint(1, 1000) for _ in range(1000)]
    expected = sorted(values)
    assert insertion_sort(values) == expected


def test_sorts_in_place() -> None:
    values = [3, 1, 2]
    assert insertion_sort(values) is values
    assert values == [1, 2, 3]
