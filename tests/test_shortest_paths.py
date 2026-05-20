import pytest

from src.shortest_paths import bellman_ford, dijkstra, reconstruct_path


def test_dijkstra_computes_shortest_paths():
    graph = {
        "A": [("B", 4), ("C", 2)],
        "B": [("C", 1), ("D", 5)],
        "C": [("B", 1), ("D", 8), ("E", 10)],
        "D": [("E", 2), ("F", 6)],
        "E": [("F", 3)],
        "F": [],
    }

    dist, pred = dijkstra(graph, "A")

    assert dist["F"] == 13
    assert reconstruct_path(pred, "F") == ["A", "C", "B", "D", "E", "F"]


def test_dijkstra_rejects_negative_edges():
    graph = {"A": [("B", -1)], "B": []}

    with pytest.raises(ValueError):
        dijkstra(graph, "A")


def test_bellman_ford_allows_negative_edges():
    graph = {
        "s": [("a", 4), ("b", 5)],
        "a": [("c", -2)],
        "b": [("c", 3)],
        "c": [],
    }

    dist, pred = bellman_ford(graph, "s")

    assert dist["c"] == 2
    assert reconstruct_path(pred, "c") == ["s", "a", "c"]


def test_bellman_ford_detects_negative_cycle():
    graph = {
        "A": [("B", 1)],
        "B": [("C", -2)],
        "C": [("A", -2)],
    }

    with pytest.raises(ValueError):
        bellman_ford(graph, "A")
