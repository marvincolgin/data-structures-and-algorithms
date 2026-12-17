from typing import Any

from quinnstruct import BinaryTree, Node, TraverseMethod

from challenges.fizz_buzz_tree.fizz_buzz_tree import fizz_buzz_tree


def build_tree(root: int, left: int, right: int, left_right: int) -> BinaryTree[Any]:
    tree: BinaryTree[Any] = BinaryTree()
    tree.root = Node(root)
    tree.root.left = Node(left)
    tree.root.right = Node(right)
    tree.root.left.right = Node(left_right)
    return tree


def test_func_exists() -> None:
    assert fizz_buzz_tree(None) is None


def test_fizz_buzz_tree_all() -> None:
    tree = build_tree(50, 25, 60, 30)
    fizz_buzz_tree(tree)
    assert tree.to_list(TraverseMethod.IN_ORDER) == ["Buzz", "FizzBuzz", "Buzz", "FizzBuzz"]


def test_fizz_buzz_empty() -> None:
    tree: BinaryTree[Any] = BinaryTree()
    assert isinstance(fizz_buzz_tree(tree), BinaryTree)


def test_fizz_buzz_tree_none() -> None:
    tree = build_tree(49, 23, 61, 31)
    fizz_buzz_tree(tree)
    assert tree.to_list(TraverseMethod.IN_ORDER) == [23, 31, 49, 61]


def test_fizz() -> None:
    tree = build_tree(9, 3, 1, 6)
    fizz_buzz_tree(tree)
    assert tree.to_list(TraverseMethod.IN_ORDER) == ["Fizz", "Fizz", "Fizz", 1]
