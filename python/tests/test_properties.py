"""Property tests: each algorithm against Python's own answer."""

from __future__ import annotations

import bisect
from collections import deque
from collections.abc import Callable
from typing import Any

import pytest
from hypothesis import given
from hypothesis import strategies as st
from legacy import load

SORTS = ["bubble_sort", "insertion_sort", "merge_sort", "quick_sort"]

values = st.one_of(
    st.lists(st.integers(), min_size=1),
    st.lists(st.floats(allow_nan=False), min_size=1),
    st.lists(st.text(max_size=5), min_size=1),
    st.lists(st.integers(0, 3), min_size=1, max_size=300),  # many duplicates
)


def sort_func(name: str) -> Callable[[list[Any]], list[Any]]:
    func: Callable[[list[Any]], list[Any]] = getattr(load(name), name)
    return func


@pytest.mark.parametrize("name", SORTS)
@given(arr=values)
def test_sort_matches_sorted(name: str, arr: list[Any]) -> None:
    assert sort_func(name)(list(arr)) == sorted(arr)


@given(arr=st.lists(st.integers(-50, 50)).map(sorted), val=st.integers(-60, 60))
def test_binary_search(arr: list[int], val: int) -> None:
    index = load("array_binary_search").array_binary_search(arr, val)
    if val in arr:
        assert arr[index] == val
    else:
        assert index == -1


@given(arr=st.lists(st.integers()))
def test_reverse(arr: list[int]) -> None:
    module = load("array_reverse")
    for func in (module.reverse_array, module.reverse_array2):
        original = list(arr)
        assert func(original) == arr[::-1]
        assert original == arr


@given(arr=st.lists(st.integers(-50, 50)).map(sorted), val=st.integers(-60, 60))
def test_insert_sorted(arr: list[int], val: int) -> None:
    expected = list(arr)
    bisect.insort_right(expected, val)
    assert load("array_shift").insert_shift_array_sorted(list(arr), val) == expected


@given(arr=st.lists(st.integers()), val=st.integers())
def test_insert_middle(arr: list[int], val: int) -> None:
    result = load("array_shift").insert_shift_array(list(arr), val)
    middle = (len(arr) + 1) // 2
    assert result == [*arr[:middle], val, *arr[middle:]]


def balanced() -> st.SearchStrategy[str]:
    return st.recursive(
        st.text(alphabet="ab ", max_size=3),
        lambda inner: st.one_of(
            st.tuples(st.sampled_from(["()", "[]", "{}"]), inner).map(
                lambda t: t[0][0] + t[1] + t[0][1]
            ),
            st.tuples(inner, inner).map("".join),
        ),
    )


@given(s=balanced())
def test_balanced_brackets(s: str) -> None:
    assert load("multi_bracket_validation").multi_bracket_validation(s) is True


@given(s=balanced(), cut=st.integers(0, 100))
def test_dropping_one_bracket_unbalances(s: str, cut: int) -> None:
    positions = [i for i, ch in enumerate(s) if ch in "()[]{}"]
    if positions:
        i = positions[cut % len(positions)]
        broken = s[:i] + s[i + 1 :]
        assert load("multi_bracket_validation").multi_bracket_validation(broken) is False


@given(ops=st.lists(st.one_of(st.integers(0, 9), st.none()), max_size=40))
def test_pseudo_queue_matches_deque(ops: list[int | None]) -> None:
    pq = load("queue_with_stacks").PseudoQueue()
    model: deque[int] = deque()
    for op in ops:
        if op is None:
            expected = (model.popleft(), True) if model else ("", False)
            assert pq.dequeue() == expected
        else:
            pq.enqueue(op)
            model.append(op)
    assert pq.count() == len(model)
