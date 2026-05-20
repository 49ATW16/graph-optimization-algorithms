"""Example: minimum spanning tree with Kruskal."""

from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(PROJECT_ROOT))

from src.minimum_spanning_tree import kruskal
from src.utils import draw_weighted_graph


def main() -> None:
    vertices = ["A", "B", "C", "D", "E", "F"]
    edges = [
        ("A", "B", 4),
        ("A", "C", 4),
        ("B", "C", 2),
        ("B", "D", 5),
        ("C", "D", 5),
        ("C", "E", 11),
        ("D", "E", 2),
        ("D", "F", 1),
        ("E", "F", 7),
    ]

    mst, total_weight = kruskal(vertices, edges)

    print("Minimum spanning tree edges:")
    for edge in mst:
        print(f"  {edge}")

    print(f"\nTotal weight: {total_weight}")

    highlighted_edges = [(u, v) for u, v, _ in mst]
    output = draw_weighted_graph(
        edges,
        highlighted_edges=highlighted_edges,
        directed=False,
        title="Minimum spanning tree by Kruskal",
        filename="minimum_spanning_tree.png",
    )

    print(f"\nSaved visualization to {output}")


if __name__ == "__main__":
    main()
