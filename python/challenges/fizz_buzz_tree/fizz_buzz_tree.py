"""Replace the values of a tree of integers with Fizz, Buzz or FizzBuzz."""

from __future__ import annotations

from typing import Any

from quinnstruct import BinaryTree, Node, TraverseMethod


def fizz_buzz_valueswitch(node: Node[Any] | None) -> None:
    """Set the node's value to Fizz (divisible by 3), Buzz (5) or FizzBuzz (both)."""
    if node is None:
        return
    if node.value % 15 == 0:
        node.value = "FizzBuzz"
    elif node.value % 5 == 0:
        node.value = "Buzz"
    elif node.value % 3 == 0:
        node.value = "Fizz"


def fizz_buzz_tree(tree: BinaryTree[Any] | None) -> BinaryTree[Any] | None:
    """Apply FizzBuzz to every value of ``tree``, in place, and return it."""
    if tree is None or tree.root is None:
        return tree
    tree.traverse(TraverseMethod.IN_ORDER, fizz_buzz_valueswitch)
    return tree
