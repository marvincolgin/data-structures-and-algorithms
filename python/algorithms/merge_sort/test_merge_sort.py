import random

import pytest

from algorithms.merge_sort.merge_sort import merge_sort


def test_func_exists() -> None:
    assert merge_sort([1]) == [1]


def test_sort() -> None:
    assert merge_sort([1, 5, 3, 2, 4]) == [1, 2, 3, 4, 5]


def test_all_same() -> None:
    assert merge_sort([3, 3, 3, 3, 3, 3, 3]) == [3, 3, 3, 3, 3, 3, 3]


def test_sort_zero() -> None:
    with pytest.raises(ValueError):
        merge_sort([])


def test_sort_lots() -> None:
    values = [random.randint(1, 1000) for _ in range(1000)]
    expected = sorted(values)
    assert merge_sort(values) == expected


def test_sorts_in_place() -> None:
    values = [3, 1, 2]
    assert merge_sort(values) is values
    assert values == [1, 2, 3]


def test_stable() -> None:
    # 1 and 1.0 compare equal; a stable sort keeps them in input order.
    values: list[float] = [2, 1, 1.0]
    result = merge_sort(values)
    assert result == [1, 1, 2]
    assert type(result[0]) is int
    assert type(result[1]) is float
