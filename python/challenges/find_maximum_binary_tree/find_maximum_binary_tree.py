"""Find the largest value in a binary tree (not a search tree)."""

from __future__ import annotations

from quinnstruct import BinaryTree, TraverseMethod

from algorithms._types import T


def find_maximum_value(tree: BinaryTree[T] | None) -> T:
    """Return the largest value anywhere in ``tree``.

    The tree is not assumed to be ordered, so every node is visited: O(n).
    Raises ValueError for ``None`` or an empty tree.
    """
    if tree is None or tree.root is None:
        raise ValueError("an empty tree has no maximum")
    values = tree.to_list(TraverseMethod.PRE_ORDER)
    best = values[0]
    for value in values[1:]:
        if best < value:
            best = value
    return best
