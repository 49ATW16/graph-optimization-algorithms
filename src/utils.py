"""Utility functions for examples and visualization."""

from __future__ import annotations

from pathlib import Path
from typing import Hashable, Iterable, Tuple

import matplotlib.pyplot as plt
import networkx as nx


Vertex = Hashable
WeightedEdge = Tuple[Vertex, Vertex, float]


def ensure_figures_dir() -> Path:
    figures = Path(__file__).resolve().parents[1] / "figures"
    figures.mkdir(exist_ok=True)
    return figures


def draw_weighted_graph(
    edges: Iterable[WeightedEdge],
    highlighted_edges: Iterable[Tuple[Vertex, Vertex]] | None = None,
    directed: bool = False,
    title: str = "Weighted graph",
    filename: str = "example_graph.png",
) -> Path:
    """Draw a weighted graph and optionally highlight selected edges."""
    highlighted = set(highlighted_edges or [])
    if not directed:
        highlighted |= {(v, u) for (u, v) in highlighted}

    graph = nx.DiGraph() if directed else nx.Graph()
    for u, v, weight in edges:
        graph.add_edge(u, v, weight=weight)

    pos = nx.spring_layout(graph, seed=7)

    normal_edges = []
    special_edges = []

    for u, v in graph.edges():
        if (u, v) in highlighted:
            special_edges.append((u, v))
        else:
            normal_edges.append((u, v))

    plt.figure(figsize=(7, 5))
    nx.draw_networkx_nodes(graph, pos, node_size=900)
    nx.draw_networkx_labels(graph, pos)
    nx.draw_networkx_edges(graph, pos, edgelist=normal_edges, width=1.5)
    nx.draw_networkx_edges(graph, pos, edgelist=special_edges, width=3.5)
    edge_labels = nx.get_edge_attributes(graph, "weight")
    nx.draw_networkx_edge_labels(graph, pos, edge_labels=edge_labels)

    plt.title(title)
    plt.axis("off")

    output_path = ensure_figures_dir() / filename
    plt.tight_layout()
    plt.savefig(output_path, dpi=180)
    plt.close()

    return output_path
