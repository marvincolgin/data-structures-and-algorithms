from challenges.multi_bracket_validation.multi_bracket_validation import multi_bracket_validation


def test_func_exists() -> None:
    multi_bracket_validation("")


def test_balanced() -> None:
    s = "{}"
    expected = True
    actual = multi_bracket_validation(s)
    assert expected == actual


def test_balanced_big() -> None:
    s = "{}(){}"
    expected = True
    actual = multi_bracket_validation(s)
    assert expected == actual


def test_balanced_xtrachars() -> None:
    s = "()[[Extra Characters]]"
    expected = True
    actual = multi_bracket_validation(s)
    assert expected == actual


def test_balanced_nested() -> None:
    s = "(){}[[]]"
    expected = True
    actual = multi_bracket_validation(s)
    assert expected == actual


def test_balanced_nested_text() -> None:
    s = "{}{Code}[Fellows](())"
    expected = True
    actual = multi_bracket_validation(s)
    assert expected == actual


def test_unbalanced() -> None:
    s = "[({}]"
    expected = False
    actual = multi_bracket_validation(s)
    assert expected == actual


def test_unbalanced_short1() -> None:
    s = "(]("
    expected = False
    actual = multi_bracket_validation(s)
    assert expected == actual


def test_unbalanced_short2() -> None:
    s = "{(})"
    expected = False
    actual = multi_bracket_validation(s)
    assert expected == actual


def test_empty() -> None:
    s = ""
    expected = True
    actual = multi_bracket_validation(s)
    assert expected == actual


# The 2019 checklist, all covered now:
# - [x] Balanced
# - [x] Balanced Complicated
# - [x] Balanced extra characters
# - [x] Balanced nested
# - [x] Balanced alternating
# - [x] Unbalanced
# - [x] Only Open
# - [x] Only Closed
# - [x] Empty


def test_only_open() -> None:
    assert multi_bracket_validation("(([") is False


def test_only_closed() -> None:
    assert multi_bracket_validation(")") is False
    assert multi_bracket_validation("())") is False
