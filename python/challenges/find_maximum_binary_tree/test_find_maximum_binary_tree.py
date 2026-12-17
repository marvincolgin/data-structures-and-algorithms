import pytest
from quinnstruct import BinaryTree, Node

from challenges.find_maximum_binary_tree.find_maximum_binary_tree import find_maximum_value


def test_tree_find_max() -> None:
    tree: BinaryTree[int] = BinaryTree()
    tree.root = Node(50)
    tree.root.left = Node(25)
    tree.root.right = Node(60)
    tree.root.left.right = Node(30)
    assert find_maximum_value(tree) == 60


def test_max_not_on_the_right() -> None:
    tree: BinaryTree[int] = BinaryTree()
    tree.root = Node(5)
    tree.root.left = Node(99)
    tree.root.right = Node(7)
    assert find_maximum_value(tree) == 99


def test_empty() -> None:
    with pytest.raises(ValueError):
        find_maximum_value(BinaryTree())
    with pytest.raises(ValueError):
        find_maximum_value(None)
