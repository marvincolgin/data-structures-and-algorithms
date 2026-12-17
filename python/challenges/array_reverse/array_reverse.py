"""Reverse a list, two ways."""

from __future__ import annotations

from collections.abc import Sequence
from typing import TypeVar

T = TypeVar("T")


def reverse_array(orig: Sequence[T]) -> list[T]:
    """Return a new list with ``orig`` in reverse order, built with a loop.

    ``orig`` is not changed.
    """
    new: list[T] = []
    for value in orig:
        new.insert(0, value)
    return new


def reverse_array2(orig: Sequence[T]) -> list[T]:
    """Return a new list with ``orig`` in reverse order, with a -1 slice."""
    return list(orig[::-1])
