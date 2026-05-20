"""Minimum spanning tree algorithms."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Hashable, Iterable, List, Tuple


Vertex = Hashable
Edge = Tuple[Vertex, Vertex, float]


@dataclass
class DisjointSetUnion:
    """Disjoint-set union data structure with path compression and union by rank."""

    parent: dict[Vertex, Vertex]
    rank: dict[Vertex, int]

    @classmethod
    def from_vertices(cls, vertices: Iterable[Vertex]) -> "DisjointSetUnion":
        parent = {v: v for v in vertices}
        rank = {v: 0 for v in vertices}
        return cls(parent=parent, rank=rank)

    def find(self, x: Vertex) -> Vertex:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x: Vertex, y: Vertex) -> bool:
        root_x = self.find(x)
        root_y = self.find(y)

        if root_x == root_y:
            return False

        if self.rank[root_x] < self.rank[root_y]:
            root_x, root_y = root_y, root_x

        self.parent[root_y] = root_x

        if self.rank[root_x] == self.rank[root_y]:
            self.rank[root_x] += 1

        return True


def kruskal(vertices: Iterable[Vertex], edges: Iterable[Edge]) -> Tuple[List[Edge], float]:
    """Compute a minimum spanning tree using Kruskal's algorithm.

    Args:
        vertices: iterable of vertices
        edges: iterable of undirected weighted edges (u, v, weight)

    Returns:
        mst_edges, total_weight

    Raises:
        ValueError: if the graph is disconnected.
    """
    vertex_list = list(vertices)
    edge_list = sorted(list(edges), key=lambda edge: edge[2])

    dsu = DisjointSetUnion.from_vertices(vertex_list)

    mst: List[Edge] = []
    total_weight = 0.0

    for u, v, weight in edge_list:
        if u not in dsu.parent or v not in dsu.parent:
            raise ValueError("Every edge endpoint must be contained in the vertex set.")

        if dsu.union(u, v):
            mst.append((u, v, weight))
            total_weight += weight

        if len(mst) == len(vertex_list) - 1:
            break

    if len(vertex_list) > 0 and len(mst) != len(vertex_list) - 1:
        raise ValueError("The graph is disconnected; no spanning tree exists.")

    return mst, total_weight
