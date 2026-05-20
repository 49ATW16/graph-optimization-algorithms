"""Example: shortest paths with Dijkstra and Bellman-Ford."""

from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(PROJECT_ROOT))

from src.shortest_paths import bellman_ford, dijkstra, reconstruct_path
from src.utils import draw_weighted_graph


def main() -> None:
    graph = {
        "A": [("B", 4), ("C", 2)],
        "B": [("C", 1), ("D", 5)],
        "C": [("B", 1), ("D", 8), ("E", 10)],
        "D": [("E", 2), ("F", 6)],
        "E": [("F", 3)],
        "F": [],
    }

    distances, predecessor = dijkstra(graph, "A")
    path = reconstruct_path(predecessor, "F")

    print("Dijkstra distances from A:")
    for vertex in sorted(distances):
        print(f"  {vertex}: {distances[vertex]}")

    print(f"\nShortest path A -> F: {path}")
    print(f"Path length: {distances['F']}")

    bf_distances, _ = bellman_ford(graph, "A")
    print(f"\nBellman-Ford distance A -> F: {bf_distances['F']}")

    edges = [(u, v, w) for u, neighbors in graph.items() for v, w in neighbors]
    highlighted_edges = list(zip(path, path[1:]))

    output = draw_weighted_graph(
        edges,
        highlighted_edges=highlighted_edges,
        directed=True,
        title="Shortest path from A to F",
        filename="shortest_path.png",
    )

    print(f"\nSaved visualization to {output}")


if __name__ == "__main__":
    main()
