"""The values two binary trees have in common."""

from __future__ import annotations

from typing import Any

from quinnstruct import BinaryTree, HashTable, Node, TraverseMethod


def tree_intersection(tree1: BinaryTree[Any], tree2: BinaryTree[Any]) -> list[Any]:
    """Return the values found in both trees, in ``tree2``'s in-order order.

    Each common value is listed once. Values must be hashable. O(n + m)
    time on average, O(n) space for the hash table of ``tree1``'s values.
    """
    if not isinstance(tree1, BinaryTree) or not isinstance(tree2, BinaryTree):
        raise ValueError("Must pass BinaryTree for parameters.")

    # Key on the value itself, so values match by ==: 1 and "1" do not.
    in_tree1: HashTable[bool] = HashTable()
    reported: HashTable[bool] = HashTable()
    result: list[Any] = []

    def remember(node: Node[Any]) -> None:
        in_tree1[node.value] = True

    def check(node: Node[Any]) -> None:
        key = node.value
        if key in in_tree1 and key not in reported:
            reported.add(key, True)
            result.append(node.value)

    tree1.traverse(TraverseMethod.IN_ORDER, remember)
    tree2.traverse(TraverseMethod.IN_ORDER, check)
    return result
