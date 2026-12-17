"""Insertion sort: O(n^2) time, O(1) extra space; fast on nearly sorted input."""

from __future__ import annotations

from algorithms._types import T, require_items


def insertion_sort(arr: list[T]) -> list[T]:
    """Sort ``arr`` in place and return it. ValueError if it is empty.

    Each value is shifted left past every larger value before it.
    """
    require_items(arr)
    for i in range(1, len(arr)):
        val = arr[i]
        j = i - 1
        while j >= 0 and val < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = val
    return arr
