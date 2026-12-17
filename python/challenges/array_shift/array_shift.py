"""Insert a value into a list without list.insert()."""

from __future__ import annotations

from collections.abc import Sequence
from typing import TypeVar

from algorithms._types import T as Ordered

T = TypeVar("T")


def insert_shift_array_sorted(arr: Sequence[Ordered], val: Ordered) -> list[Ordered]:
    """Return a new list: the sorted ``arr`` with ``val`` in its sorted place.

    ``val`` goes after any equal values. ``arr`` is not changed.
    """
    c = 0
    while c < len(arr) and not val < arr[c]:
        c += 1
    return [*arr[:c], val, *arr[c:]]


def insert_shift_array(arr: Sequence[T], val: T) -> list[T]:
    """Return a new list: ``arr`` with ``val`` inserted in the middle.

    For an odd length the middle is rounded up: ``[1, 2, 3]`` and ``0``
    give ``[1, 2, 0, 3]``. ``arr`` is not changed.
    """
    c = len(arr) - len(arr) // 2
    return [*arr[:c], val, *arr[c:]]
