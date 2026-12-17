from typing import Any

import pytest
from quinnstruct import Graph

from challenges.get_edges.get_edges import get_edges

PATH = ["SEA", "PDX", "SLC", "LAX", "FLA"]


def build_graph(with_last_leg: bool) -> Graph[str]:
    g: Graph[str] = Graph()
    sea, pdx, slc, lax, fla = (g.add_vertex(city) for city in PATH)
    legs = [(sea, pdx, 1), (pdx, slc, 10), (slc, lax, 100)]
    if with_last_leg:
        legs.append((lax, fla, 1000))
    for a, b, weight in legs:
        g.add_edge(a, b, weight)
        g.add_edge(b, a, weight)
    return g


def test_invalid_input() -> None:
    bad: Any = None
    with pytest.raises(ValueError):
        get_edges(bad, [])
    with pytest.raises(ValueError):
        get_edges(Graph(), bad)
    with pytest.raises(ValueError):
        get_edges(Graph(), [])


def test_valid() -> None:
    assert get_edges(build_graph(True), list(PATH)) == (True, 1111.0)


def test_invalid() -> None:
    assert get_edges(build_graph(False), list(PATH)) == (False, 0.0)


def test_start_missing() -> None:
    assert get_edges(build_graph(True), ["BOS", "SEA"]) == (False, 0.0)


def test_single_stop() -> None:
    assert get_edges(build_graph(True), ["SEA"]) == (True, 0.0)


def test_path_not_changed() -> None:
    path = list(PATH)
    get_edges(build_graph(True), path)
    assert path == PATH
