"""Binary search of a sorted list."""

from __future__ import annotations

from collections.abc import Sequence

from algorithms._types import T


def array_binary_search(arr: Sequence[T], val: T) -> int:
    """Return an index of ``val`` in the sorted ``arr``, or -1. O(log n)."""
    start, end = 0, len(arr) - 1
    while start <= end:
        mid = (start + end) // 2
        if val < arr[mid]:
            end = mid - 1
        elif arr[mid] < val:
            start = mid + 1
        else:
            return mid
    return -1
