"""Breadth-first (level-order) traversal of a binary tree."""

from __future__ import annotations

from collections.abc import Callable
from typing import TypeVar

from quinnstruct import BinaryTree, Node, Queue

T = TypeVar("T")


def breadth_first(tree: BinaryTree[T] | None, action_func: Callable[[T], object]) -> None:
    """Call ``action_func`` with each value, level by level, left to right.

    Does nothing for ``None`` or an empty tree.
    """
    if tree is None or tree.root is None:
        return
    pending: Queue[Node[T]] = Queue([tree.root])
    while pending:
        node = pending.dequeue()
        if node.left is not None:
            pending.enqueue(node.left)
        if node.right is not None:
            pending.enqueue(node.right)
        action_func(node.value)
