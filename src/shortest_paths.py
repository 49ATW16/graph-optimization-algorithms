"""Shortest path algorithms.

Graphs are represented as adjacency dictionaries:

    graph[u] = [(v, weight), ...]

Vertices may be strings, integers, or any hashable Python objects.
"""

from __future__ import annotations

import heapq
from math import inf
from typing import Dict, Hashable, List, Optional, Tuple


Vertex = Hashable
WeightedGraph = Dict[Vertex, List[Tuple[Vertex, float]]]


def vertices_of(graph: WeightedGraph) -> set[Vertex]:
    """Return all vertices appearing either as keys or as edge endpoints."""
    vertices: set[Vertex] = set(graph.keys())
    for neighbors in graph.values():
        for v, _ in neighbors:
            vertices.add(v)
    return vertices


def reconstruct_path(predecessor: Dict[Vertex, Optional[Vertex]], target: Vertex) -> List[Vertex]:
    """Reconstruct a path from predecessor information.

    Returns an empty list if the target was not reached.
    """
    if target not in predecessor:
        return []

    path: List[Vertex] = []
    current: Optional[Vertex] = target

    while current is not None:
        path.append(current)
        current = predecessor[current]

    path.reverse()
    return path


def dijkstra(graph: WeightedGraph, source: Vertex) -> Tuple[Dict[Vertex, float], Dict[Vertex, Optional[Vertex]]]:
    """Compute shortest paths from source using Dijkstra's algorithm.

    Assumption:
        All edge weights must be non-negative.

    Returns:
        distances, predecessors
    """
    vertices = vertices_of(graph)
    if source not in vertices:
        raise ValueError(f"Source vertex {source!r} is not contained in the graph.")

    for neighbors in graph.values():
        for _, weight in neighbors:
            if weight < 0:
                raise ValueError("Dijkstra's algorithm requires non-negative edge weights.")

    dist: Dict[Vertex, float] = {v: inf for v in vertices}
    pred: Dict[Vertex, Optional[Vertex]] = {v: None for v in vertices}

    dist[source] = 0.0
    pq: List[Tuple[float, Vertex]] = [(0.0, source)]

    while pq:
        current_dist, u = heapq.heappop(pq)

        if current_dist != dist[u]:
            continue

        for v, weight in graph.get(u, []):
            candidate = current_dist + weight
            if candidate < dist[v]:
                dist[v] = candidate
                pred[v] = u
                heapq.heappush(pq, (candidate, v))

    return dist, pred


def bellman_ford(graph: WeightedGraph, source: Vertex) -> Tuple[Dict[Vertex, float], Dict[Vertex, Optional[Vertex]]]:
    """Compute shortest paths from source using the Bellman-Ford algorithm.

    The graph may contain negative edge weights.

    Raises:
        ValueError: if a negative cycle is reachable from the source.
    """
    vertices = vertices_of(graph)
    if source not in vertices:
        raise ValueError(f"Source vertex {source!r} is not contained in the graph.")

    edges: List[Tuple[Vertex, Vertex, float]] = []
    for u, neighbors in graph.items():
        for v, weight in neighbors:
            edges.append((u, v, weight))

    dist: Dict[Vertex, float] = {v: inf for v in vertices}
    pred: Dict[Vertex, Optional[Vertex]] = {v: None for v in vertices}
    dist[source] = 0.0

    for _ in range(len(vertices) - 1):
        changed = False

        for u, v, weight in edges:
            if dist[u] == inf:
                continue

            candidate = dist[u] + weight
            if candidate < dist[v]:
                dist[v] = candidate
                pred[v] = u
                changed = True

        if not changed:
            break

    for u, v, weight in edges:
        if dist[u] != inf and dist[u] + weight < dist[v]:
            raise ValueError("Negative cycle detected.")

    return dist, pred
