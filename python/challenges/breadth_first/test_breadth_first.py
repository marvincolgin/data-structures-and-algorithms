from quinnstruct import BinaryTree, Node

from challenges.breadth_first.breadth_first import breadth_first


def build_tree() -> BinaryTree[int]:
    tree: BinaryTree[int] = BinaryTree()
    tree.root = Node(50)
    tree.root.left = Node(25)
    tree.root.right = Node(60)
    tree.root.left.right = Node(30)
    return tree


def test_func_exists() -> None:
    breadth_first(None, print)


def test_breadth_first() -> None:
    seen: list[int] = []
    breadth_first(build_tree(), seen.append)
    assert ", ".join(map(str, seen)) == "50, 25, 60, 30"


def test_breadth_empty() -> None:
    seen: list[int] = []
    breadth_first(BinaryTree(), seen.append)
    assert seen == []
