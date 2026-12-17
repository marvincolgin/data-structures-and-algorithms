import pytest

from challenges.array_reverse.array_reverse import reverse_array, reverse_array2


@pytest.mark.parametrize("func", [reverse_array, reverse_array2])
@pytest.mark.parametrize(
    ("orig", "expected"),
    [([1, 2, 3, 4, 5], [5, 4, 3, 2, 1]), ([1], [1]), ([], []), (["a", "b"], ["b", "a"])],
)
def test_reverse(func: object, orig: list[object], expected: list[object]) -> None:
    assert callable(func)
    assert func(orig) == expected


@pytest.mark.parametrize("func", [reverse_array, reverse_array2])
def test_does_not_change_input(func: object) -> None:
    orig = [1, 2, 3]
    assert callable(func)
    func(orig)
    assert orig == [1, 2, 3]
