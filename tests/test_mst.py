import pytest

from src.minimum_spanning_tree import kruskal


def test_kruskal_computes_mst():
    vertices = ["A", "B", "C", "D"]
    edges = [
        ("A", "B", 1),
        ("B", "C", 2),
        ("A", "C", 5),
        ("C", "D", 1),
        ("B", "D", 4),
    ]

    mst, total_weight = kruskal(vertices, edges)

    assert total_weight == 4
    assert len(mst) == 3


def test_kruskal_rejects_disconnected_graph():
    vertices = ["A", "B", "C"]
    edges = [("A", "B", 1)]

    with pytest.raises(ValueError):
        kruskal(vertices, edges)
