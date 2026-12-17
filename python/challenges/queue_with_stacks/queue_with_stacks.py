"""A first-in, first-out queue built from a stack."""

from __future__ import annotations

from typing import Generic, TypeVar

from quinnstruct import Stack

T = TypeVar("T")


class PseudoQueue(Generic[T]):
    """A FIFO queue that stores its values in a :class:`quinnstruct.Stack`.

    ``enqueue`` is O(1). ``dequeue`` is O(n): it unloads the stack into a
    second stack to reach the bottom value, then puts the rest back.
    """

    def __init__(self) -> None:
        self._data: Stack[T] = Stack()

    def count(self) -> int:
        """Return the number of values."""
        return self._data.count()

    def enqueue(self, val: T) -> bool:
        """Add ``val`` at the back. Always returns True."""
        self._data.push(val)
        return True

    def dequeue(self) -> tuple[T | str, bool]:
        """Remove the front value and return ``(value, True)``.

        Returns ``('', False)`` when the queue is empty.
        """
        if not self._data:
            return "", False
        temp: Stack[T] = Stack()
        while self._data:
            temp.push(self._data.pop())
        front = temp.pop()
        while temp:
            self._data.push(temp.pop())
        return front, True
