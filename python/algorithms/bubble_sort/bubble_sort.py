"""Bubble sort: O(n^2) time, O(1) extra space."""

from __future__ import annotations

from algorithms._types import T, require_items


def bubble_sort(arr: list[T]) -> list[T]:
    """Sort ``arr`` in place and return it. ValueError if it is empty.

    Each pass bubbles the largest remaining value to the end; it stops
    early after a pass that makes no swap.
    """
    require_items(arr)
    unsorted = len(arr)
    swapped = True
    while swapped:
        swapped = False
        for i in range(unsorted - 1):
            if arr[i + 1] < arr[i]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True
        unsorted -= 1
    return arr
