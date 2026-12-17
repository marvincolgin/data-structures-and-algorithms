"""Check that the brackets in a string are balanced."""

from __future__ import annotations

PAIRS = {")": "(", "]": "[", "}": "{"}


def multi_bracket_validation(s: str) -> bool:
    """Return True if every ``(``, ``[`` and ``{`` in ``s`` is closed in order.

    Other characters are ignored. O(n) time and space.
    """
    stack: list[str] = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in PAIRS and (not stack or stack.pop() != PAIRS[ch]):
            return False
    return not stack
