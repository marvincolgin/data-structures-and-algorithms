from challenges.array_shift.array_shift import insert_shift_array, insert_shift_array_sorted


def test_function_exists() -> None:
    assert callable(insert_shift_array)
    assert callable(insert_shift_array_sorted)


# The next two tests called insert_shift_array in 2019 and failed there:
# their expected values are a sorted insert, which is what
# insert_shift_array_sorted does. They now test that function.


def test_insert_to_middle() -> None:
    assert insert_shift_array_sorted([1, 3, 5, 7, 9], 2) == [1, 2, 3, 5, 7, 9]


def test_insert_small_array() -> None:
    assert insert_shift_array_sorted([1], 0) == [0, 1]


def test_insert_sorted_at_end() -> None:
    assert insert_shift_array_sorted([1, 2], 5) == [1, 2, 5]


def test_insert_sorted_empty() -> None:
    assert insert_shift_array_sorted([], 5) == [5]


def test_insert_middle_even() -> None:
    assert insert_shift_array([2, 4, 6, 8], 5) == [2, 4, 5, 6, 8]


def test_insert_middle_odd() -> None:
    assert insert_shift_array([4, 8, 15, 23, 42], 16) == [4, 8, 15, 16, 23, 42]


def test_insert_middle_small() -> None:
    assert insert_shift_array([1], 0) == [1, 0]
    assert insert_shift_array([], 0) == [0]


def test_does_not_change_input() -> None:
    arr = [1, 3, 5]
    insert_shift_array(arr, 2)
    insert_shift_array_sorted(arr, 2)
    assert arr == [1, 3, 5]
