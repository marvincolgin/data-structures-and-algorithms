# Python

The sorting algorithms and code challenges from the Code Fellows 401
Python course (2019), kept current. One [uv](https://docs.astral.sh/uv/)
project, Python 3.11 or later.

- `algorithms/`: bubble, insertion, merge and quick sort.
- `challenges/`: one folder per challenge, with its tests beside it.
- `tests/`: property tests against Python's own answers, and one
  regression test for each bug fixed in the 2019 code.

The data structures (linked list, stack, queue, hash table, trees, graph)
come from [QuinnStruct](https://pypi.org/project/QuinnStruct/), the
maintained version of the copy that used to live in `src/`.

## Run

From this folder:

```sh
uv run pytest                 # every test; warnings are errors
uv run mypy                   # strict
uv run ruff check
uv run ruff format --check
```

Another Python: `uv run --python 3.11 pytest`.

## Prove the regression tests

`tests/test_regressions_2019.py` must pass here and fail on the 2019 code.
This exports the 2019 files from git, runs the file against them, and
exits non-zero if any test passes there:

```sh
uv run python tests/run_against_2019.py
```

It needs the git history (in CI, check out with `fetch-depth: 0`).

What changed and why: [CHANGES.md](CHANGES.md).
