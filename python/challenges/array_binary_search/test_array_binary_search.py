from challenges.array_binary_search.array_binary_search import array_binary_search


def test_function_exists() -> None:
    assert callable(array_binary_search)


def test_search_exists_firstidx() -> None:
    assert array_binary_search([1, 3, 5, 7, 9], 3) == 1


def test_search_exists2() -> None:
    assert array_binary_search([1, 3, 5, 7, 9], 7) == 3


def test_search_exists_lastidx() -> None:
    assert array_binary_search([1, 3, 5, 7, 9], 9) == 4


def test_search_noexists() -> None:
    assert array_binary_search([1, 2, 4, 7, 9], 5) == -1


def test_assignment_test1() -> None:
    assert array_binary_search([4, 8, 15, 16, 23, 42], 15) == 2


def test_assignment_test2() -> None:
    assert array_binary_search([11, 22, 33, 44, 55, 66, 77], 90) == -1


def test_empty() -> None:
    assert array_binary_search([], 1) == -1
