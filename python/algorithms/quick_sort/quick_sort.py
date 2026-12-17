"""Quick sort: O(n log n) time on average, O(log n) stack depth."""

from __future__ import annotations

from algorithms._types import T, require_items


def _partition(arr: list[T], start: int, end: int) -> tuple[int, int]:
    """Three-way partition of ``arr[start:end + 1]`` around its middle value.

    Afterwards ``arr[start:lt]`` is less than the pivot, ``arr[lt:gt + 1]``
    equals it and ``arr[gt + 1:end + 1]`` is greater. Returns ``(lt, gt)``.
    Grouping the equal values keeps runs of duplicates from degrading the
    sort, and the middle pivot handles input that is already sorted.
    """
    pivot = arr[(start + end) // 2]
    lt, i, gt = start, start, end
    while i <= gt:
        if arr[i] < pivot:
            arr[lt], arr[i] = arr[i], arr[lt]
            lt += 1
            i += 1
        elif pivot < arr[i]:
            arr[i], arr[gt] = arr[gt], arr[i]
            gt -= 1
        else:
            i += 1
    return lt, gt


def _quick_sort(arr: list[T], start: int, end: int) -> list[T]:
    """Sort ``arr[start:end + 1]`` in place.

    Recurses into the smaller side and loops on the larger one, so the
    stack never grows past O(log n), whatever the input.
    """
    while start < end:
        lt, gt = _partition(arr, start, end)
        if lt - start < end - gt:
            _quick_sort(arr, start, lt - 1)
            start = gt + 1
        else:
            _quick_sort(arr, gt + 1, end)
            end = lt - 1
    return arr


def quick_sort(arr: list[T]) -> list[T]:
    """Sort ``arr`` in place and return it. ValueError if it is empty."""
    require_items(arr)
    return _quick_sort(arr, 0, len(arr) - 1)
