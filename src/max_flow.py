"""Maximum flow algorithms."""

from __future__ import annotations

from collections import deque
from typing import Dict, Hashable, Optional, Tuple


Vertex = Hashable
CapacityGraph = Dict[Vertex, Dict[Vertex, float]]


def _build_residual_graph(capacity: CapacityGraph) -> CapacityGraph:
    residual: CapacityGraph = {}

    for u, neighbors in capacity.items():
        residual.setdefault(u, {})
        for v, cap in neighbors.items():
            if cap < 0:
                raise ValueError("Capacities must be non-negative.")

            residual.setdefault(v, {})
            residual[u][v] = residual[u].get(v, 0.0) + cap
            residual[v].setdefault(u, 0.0)

    return residual


def _bfs_augmenting_path(
    residual: CapacityGraph,
    source: Vertex,
    sink: Vertex,
) -> Tuple[Optional[dict[Vertex, Vertex]], float]:
    parent: dict[Vertex, Vertex] = {}
    visited = {source}
    queue = deque([(source, float("inf"))])

    while queue:
        u, flow_so_far = queue.popleft()

        for v, residual_capacity in residual.get(u, {}).items():
            if v in visited or residual_capacity <= 0:
                continue

            parent[v] = u
            new_flow = min(flow_so_far, residual_capacity)

            if v == sink:
                return parent, new_flow

            visited.add(v)
            queue.append((v, new_flow))

    return None, 0.0


def edmonds_karp(capacity: CapacityGraph, source: Vertex, sink: Vertex) -> Tuple[float, CapacityGraph]:
    """Compute a maximum s-t flow using the Edmonds-Karp algorithm.

    Args:
        capacity: directed capacity graph capacity[u][v] = capacity of arc u -> v
        source: source vertex
        sink: sink vertex

    Returns:
        max_flow_value, flow_graph
    """
    if source == sink:
        raise ValueError("Source and sink must be distinct.")

    residual = _build_residual_graph(capacity)

    if source not in residual:
        raise ValueError(f"Source vertex {source!r} is not contained in the graph.")
    if sink not in residual:
        raise ValueError(f"Sink vertex {sink!r} is not contained in the graph.")

    max_flow = 0.0

    while True:
        parent, path_flow = _bfs_augmenting_path(residual, source, sink)

        if parent is None:
            break

        max_flow += path_flow
        v = sink

        while v != source:
            u = parent[v]
            residual[u][v] -= path_flow
            residual[v][u] += path_flow
            v = u

    flow: CapacityGraph = {}
    for u, neighbors in capacity.items():
        flow[u] = {}
        for v in neighbors:
            flow[u][v] = residual.get(v, {}).get(u, 0.0)

    return max_flow, flow
