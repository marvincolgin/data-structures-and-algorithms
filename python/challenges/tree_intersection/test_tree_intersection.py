from typing import Any

import pytest
from quinnstruct import BinaryTree, Node

from challenges.tree_intersection.tree_intersection import tree_intersection


def build(values_missing: tuple[int, ...] = ()) -> BinaryTree[int]:
    nodes = {n: Node(n) for n in range(1, 10)}
    links = [(1, "left", 2), (1, "right", 3), (3, "left", 4), (3, "right", 5)]
    links += [(2, "left", 6), (6, "right", 7), (7, "left", 8), (7, "right", 9)]
    for parent, side, child in links:
        if child not in values_missing:
            setattr(nodes[parent], side, nodes[child])
    tree: BinaryTree[int] = BinaryTree()
    tree.root = nodes[1]
    return tree


@pytest.fixture()
def tree() -> BinaryTree[int]:
    return build()


def test_fixture(tree: BinaryTree[int]) -> None:
    assert tree.root is not None


def test_func_emptytree() -> None:
    # In 2019 this test computed the result but never asserted it.
    assert tree_intersection(BinaryTree(), BinaryTree()) == []


def test_func_invalidparams() -> None:
    bad: Any = None
    with pytest.raises(ValueError):
        tree_intersection(bad, bad)


def test_func_matches_allofit(tree: BinaryTree[int]) -> None:
    assert tree_intersection(tree, tree) == [6, 8, 7, 9, 2, 1, 4, 3, 5]


def test_func_match_none(tree: BinaryTree[int]) -> None:
    assert tree_intersection(tree, BinaryTree()) == []


def test_func_match_some(tree: BinaryTree[int]) -> None:
    assert tree_intersection(tree, build(values_missing=(5, 9))) == [6, 8, 7, 2, 1, 4, 3]


def test_duplicates_listed_once() -> None:
    a: BinaryTree[int] = BinaryTree()
    a.root = Node(1)
    a.root.left = Node(1)
    b: BinaryTree[int] = BinaryTree()
    b.root = Node(1)
    b.root.right = Node(1)
    assert tree_intersection(a, b) == [1]
