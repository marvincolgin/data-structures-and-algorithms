"""Is a trip possible with direct flights, and what does it cost?"""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any

from quinnstruct import Graph


def get_edges(graph: Graph[Any], path_ro: Sequence[Any]) -> tuple[bool, float]:
    """Follow ``path_ro``, a list of vertex values, through ``graph``.

    Returns ``(True, total weight)`` if each value is reached from the one
    before by a direct edge, else ``(False, 0.0)``. ``path_ro`` is not
    changed. O(V + P * E) time, where P is the length of the path.
    """
    if not isinstance(graph, Graph):
        raise ValueError("@param 'graph': must be an instance of Graph.")
    if not isinstance(path_ro, list | tuple) or not path_ro:
        raise ValueError("@param 'path_ro': must be a list with entries.")

    first, *rest = path_ro
    cur = next((v for v in graph.get_vertexes() if v.value == first), None)
    if cur is None:
        return False, 0.0

    cost = 0.0
    for target in rest:
        edge = next((e for e in cur.neighbors if e.vertex.value == target), None)
        if edge is None:
            return False, 0.0
        cur = edge.vertex
        cost += edge.weight
    return True, cost
