"""Merge sort: O(n log n) time, O(n) extra space, stable."""

from __future__ import annotations

from algorithms._types import T, require_items


def merge_array(arr: list[T], left: list[T], right: list[T]) -> list[T]:
    """Merge the sorted ``left`` and ``right`` into ``arr`` and return it.

    On a tie the value from ``left`` goes first, which keeps the sort stable.
    """
    i = j = k = 0
    while i < len(left) and j < len(right):
        if right[j] < left[i]:
            arr[k] = right[j]
            j += 1
        else:
            arr[k] = left[i]
            i += 1
        k += 1
    for rest, start in ((left, i), (right, j)):
        for val in rest[start:]:
            arr[k] = val
            k += 1
    return arr


def merge_split(arr: list[T]) -> list[T]:
    """Sort ``arr`` in place by splitting, sorting each half and merging."""
    if len(arr) > 1:
        mid = len(arr) // 2
        left = merge_split(arr[:mid])
        right = merge_split(arr[mid:])
        merge_array(arr, left, right)
    return arr


def merge_sort(arr: list[T]) -> list[T]:
    """Sort ``arr`` in place and return it. ValueError if it is empty."""
    require_items(arr)
    return merge_split(arr)
