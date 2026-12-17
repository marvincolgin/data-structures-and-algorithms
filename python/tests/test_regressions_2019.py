"""One test for each bug found in the 2019 code.

Every test here passes on this code and fails on the 2019 code, because of
its bug. To check that, run this file with ``DSA_2019_DIR`` set (see
README.md): every test must fail. The tests use only calls that exist in
both versions, through ``legacy.load``.
"""

from __future__ import annotations

from typing import Any

import pytest
from legacy import load


def drain(shelter: Any) -> list[int]:
    """Dequeue until the shelter is empty; return the animal types."""
    kinds = []
    for _ in range(20):
        animal = shelter.dequeue()
        if animal is None:
            break
        kinds.append(int(animal.animaltype))
    return kinds


@pytest.mark.parametrize("values", [list(range(5000)), [7] * 5000])
def test_quick_sort_sorted_or_equal_input_does_not_overflow_the_stack(values: list[int]) -> None:
    # 2019: the last element was always the pivot, so sorted input (or all
    # equal values) recursed once per element: RecursionError past ~1000.
    assert load("quick_sort").quick_sort(list(values)) == sorted(values)


def test_reverse_array_keeps_every_element() -> None:
    # 2019: the loop stopped at one element left, so the last was dropped.
    assert load("array_reverse").reverse_array([1, 2, 3]) == [3, 2, 1]


@pytest.mark.parametrize(
    ("arr", "val", "expected"),
    [([10, 20], 15, [10, 15, 20]), ([1, 3, 5], 4, [1, 3, 4, 5])],
)
def test_insert_shift_array_sorted_finds_the_place_by_position(
    arr: list[int], val: int, expected: list[int]
) -> None:
    # 2019: it read arr[x - 1] with x a value, not an index: IndexError for
    # [10, 20], and the wrong place for [1, 3, 5].
    assert load("array_shift").insert_shift_array_sorted(arr, val) == expected


def test_insert_shift_array_sorted_keeps_a_value_that_goes_last() -> None:
    # 2019: with no larger value to insert before, it returned arr without val.
    assert load("array_shift").insert_shift_array_sorted([1, 2], 5) == [1, 2, 5]


def test_shelter_dequeue_by_type_removes_that_animal_and_keeps_the_rest() -> None:
    # 2019: the chosen dog stayed in line, and the animals ahead of it were
    # put back as [True, json] pairs, so the next dequeue() raised TypeError.
    shelter_mod = load("fifo_animal_shelter")
    cat, dog = shelter_mod.AnimalType.CAT, shelter_mod.AnimalType.DOG
    shelter = shelter_mod.AnimalShelter()
    for kind in [cat, cat, dog, cat]:
        shelter.enqueue(shelter_mod.Animal(kind))
    assert shelter.dequeue(dog).animaltype == dog
    assert drain(shelter) == [cat, cat, cat]


def test_shelter_dequeue_by_type_with_no_match_keeps_every_animal() -> None:
    # 2019: the animals it looked past were moved to a stack and never put back.
    shelter_mod = load("fifo_animal_shelter")
    cat, dog = shelter_mod.AnimalType.CAT, shelter_mod.AnimalType.DOG
    shelter = shelter_mod.AnimalShelter()
    shelter.enqueue(shelter_mod.Animal(cat))
    shelter.enqueue(shelter_mod.Animal(cat))
    assert shelter.dequeue(dog) is None
    assert drain(shelter) == [cat, cat]


def test_find_maximum_value_exists() -> None:
    # 2019: the function had a signature and no body, so the module did not
    # even compile (IndentationError).
    tree_mod = load("tree")
    tree = tree_mod.BinaryTree()
    tree.root = tree_mod.Node(50)
    tree.root.left = tree_mod.Node(60)
    assert load("find_maximum_binary_tree").find_maximum_value(tree) == 60


def test_get_edges_does_not_change_the_path() -> None:
    # 2019: "path = path_ro" was meant as a copy; pop(0) emptied the caller's list.
    graph = load("graph").Graph()
    sea, pdx = graph.add_vertex("SEA"), graph.add_vertex("PDX")
    graph.add_edge(sea, pdx, 1)
    path = ["SEA", "PDX"]
    load("get_edges").get_edges(graph, path)
    assert path == ["SEA", "PDX"]


@pytest.mark.parametrize("s", [")", "())", "]["])
def test_multi_bracket_validation_unmatched_closer_is_false(s: str) -> None:
    # 2019: a closer with nothing open popped an empty list: IndexError.
    assert load("multi_bracket_validation").multi_bracket_validation(s) is False


def test_repeated_word_does_not_split_contractions() -> None:
    # 2019: every non-letter became a space, so "don't" and "won't" both
    # gave the word "t", which it returned as repeated.
    assert load("repeated_word").repeated_word("I don't know, they won't say") is None


def test_tree_intersection_compares_values_not_their_strings() -> None:
    # 2019: values were stored as str(value), so 1 matched "1".
    tree_mod = load("tree")
    numbers, strings = tree_mod.BinaryTree(), tree_mod.BinaryTree()
    numbers.root = tree_mod.Node(1)
    strings.root = tree_mod.Node("1")
    assert load("tree_intersection").tree_intersection(numbers, strings) == []
