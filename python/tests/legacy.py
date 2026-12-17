"""Import a module from this project, or from the 2019 code.

Set ``DSA_2019_DIR`` to a directory holding the 2019 ``.py`` files side by
side (the algorithms, the challenges and the old ``python/src`` data
structures) and :func:`load` imports them from there instead. That is how
``test_regressions_2019.py`` shows that every test in it fails on the 2019
code. See README.md.
"""

from __future__ import annotations

import importlib
import os
import sys
from typing import Any

OLD_DIR = os.environ.get("DSA_2019_DIR")

NEW_NAMES = {
    "bubble_sort": "algorithms.bubble_sort.bubble_sort",
    "insertion_sort": "algorithms.insertion_sort.insertion_sort",
    "merge_sort": "algorithms.merge_sort.merge_sort",
    "quick_sort": "algorithms.quick_sort.quick_sort",
    "array_binary_search": "challenges.array_binary_search.array_binary_search",
    "array_reverse": "challenges.array_reverse.array_reverse",
    "array_shift": "challenges.array_shift.array_shift",
    "fifo_animal_shelter": "challenges.fifo_animal_shelter.fifo_animal_shelter",
    "find_maximum_binary_tree": "challenges.find_maximum_binary_tree.find_maximum_binary_tree",
    "get_edges": "challenges.get_edges.get_edges",
    "multi_bracket_validation": "challenges.multi_bracket_validation.multi_bracket_validation",
    "queue_with_stacks": "challenges.queue_with_stacks.queue_with_stacks",
    "repeated_word": "challenges.repeated_word.repeated_word",
    "tree_intersection": "challenges.tree_intersection.tree_intersection",
    # The data structures: python/src in 2019, QuinnStruct now.
    "graph": "quinnstruct",
    "tree": "quinnstruct",
}


def load(name: str) -> Any:
    """Return the module ``name``, by its 2019 file name."""
    if OLD_DIR:
        if OLD_DIR not in sys.path:
            sys.path.insert(0, OLD_DIR)
        return importlib.import_module(name)
    return importlib.import_module(NEW_NAMES[name])
