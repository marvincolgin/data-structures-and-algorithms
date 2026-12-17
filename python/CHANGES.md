# Changes

## 2.0.0 (2026-12)

The 2019 class code, brought up to date. The 2019 code is commit
`967eaa6` of this repository.

### Fixed

Each fix has a test in `tests/test_regressions_2019.py` that passes now
and fails on the 2019 code, because of that bug.
`tests/run_against_2019.py` checks the second half.

- `quick_sort` raised `RecursionError` on sorted input, or on many equal
  values, past about 1,000 items: the last item was always the pivot, so
  it recursed once per item.
  `test_quick_sort_sorted_or_equal_input_does_not_overflow_the_stack`
- `reverse_array` dropped the last item: `[1, 2, 3]` gave `[2, 1]`.
  `test_reverse_array_keeps_every_element`
- `insert_shift_array_sorted` used each value as an index: `[10, 20]`
  raised `IndexError`, and `4` went into `[1, 3, 5]` at the wrong place.
  `test_insert_shift_array_sorted_finds_the_place_by_position`
- `insert_shift_array_sorted` lost a value that belonged at the end:
  `[1, 2]` and `5` gave `[1, 2]`.
  `test_insert_shift_array_sorted_keeps_a_value_that_goes_last`
- `AnimalShelter.dequeue(pref)` left the chosen animal in line, and put
  the animals ahead of it back as `[True, json]` pairs, so the next
  `dequeue()` raised `TypeError`.
  `test_shelter_dequeue_by_type_removes_that_animal_and_keeps_the_rest`
- `AnimalShelter.dequeue(pref)` with no animal of that type lost every
  animal it looked past.
  `test_shelter_dequeue_by_type_with_no_match_keeps_every_animal`
- `find_maximum_binary_tree.py` did not compile: `find_maximum_value` had
  no body. `test_find_maximum_value_exists`
- `get_edges` emptied the caller's path list, though its comments promise
  to treat it as read-only. `test_get_edges_does_not_change_the_path`
- `multi_bracket_validation` raised `IndexError` on a closing bracket with
  nothing open, such as `")"`.
  `test_multi_bracket_validation_unmatched_closer_is_false`
- `repeated_word` split contractions, so `"don't ... won't"` reported the
  word `"t"`. `test_repeated_word_does_not_split_contractions`
- `tree_intersection` compared `str(value)`, so `1` matched `"1"`.
  `test_tree_intersection_compares_values_not_their_strings`

### Changed

- One uv project (`pyproject.toml`, hatchling) for all of `python/`,
  replacing a Pipfile per folder, `requirements.txt`, the `p.cmd` pep8
  scripts and a `.vscode` folder. Needs Python 3.11 or later. Typed,
  checked with `mypy --strict`, `ruff check` and `ruff format`; pytest
  treats warnings as errors.
- The data structures come from `QuinnStruct>=1.0`. The old copy in
  `src/` is gone, and so are the `sys.path` hacks that pointed at
  folders that no longer existed (9 of the 13 challenge test files could
  not be collected).
- The sorts raise `ValueError` on an empty list (a bare `Exception`
  before). `merge_sort` is now stable. `quick_sort` partitions three ways
  around the middle item.
- `array_binary_search` drops its loop limiter, which never applied.
- `reverse_array` returns a new list and leaves its input alone; in 2019
  it emptied the input on purpose. Importing `array_reverse` no longer
  prints.
- `insert_shift_array_sorted` always returns a new list.
- `AnimalShelter` keeps the animals themselves, so `dequeue` returns the
  `Cat` or `Dog` that was enqueued, and it has `len()`.
  `Animal.Factory` returns a `Cat` or `Dog`, and None without printing
  for anything else.
- `find_maximum_value(tree)` takes just the tree and raises `ValueError`
  when it is empty.
- `get_edges` returns a tuple, as its annotation always said (a list
  before), and accepts an empty graph.
- `tree_intersection` lists each common value once, and no longer raises
  when a tree holds a value twice.
- `repeated_word` treats a curly apostrophe like a straight one.
- Tests: the two `array_shift` tests expected a sorted insert from
  `insert_shift_array`, which inserts in the middle, and failed; they now
  test `insert_shift_array_sorted`, and new tests cover the middle insert.
  A `quick_sort` test that never ran (two tests shared a name) runs. Tests
  that asserted nothing, or compared a list with itself, now check the
  result. Property tests compare each sort, the search and the inserts
  with Python's own answers.
