# Graph Optimization Algorithms

A small Python toolkit implementing classical graph optimization algorithms from scratch.

The project focuses on readable implementations, correctness, test cases, and visual examples. It is intended as a portfolio project at the intersection of mathematics, algorithms, and optimization.

## Overview

This repository contains implementations of several fundamental algorithms from graph theory and discrete optimization:

- Dijkstra's algorithm for shortest paths with non-negative edge weights
- Bellman-Ford algorithm for shortest paths with negative edge weights and negative-cycle detection
- Kruskal's algorithm for minimum spanning trees
- Edmonds-Karp algorithm for maximum flows

The algorithms are implemented manually. `networkx` is only used in the examples for visualization.

## Installation

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

## Run Tests

```bash
pytest
```

## Examples

Shortest paths:

```bash
python examples/run_shortest_path.py
```

Minimum spanning tree:

```bash
python examples/run_mst.py
```

Maximum flow:

```bash
python examples/run_max_flow.py
```

The visualization examples save images to the `figures/` directory.

## Algorithms

### Dijkstra

Computes shortest paths from a source vertex in a weighted directed graph with non-negative edge weights. The implementation uses a priority queue and stores both distances and predecessor information.

### Bellman-Ford

Computes shortest paths from a source vertex in a weighted directed graph that may contain negative edge weights. The algorithm also detects negative cycles reachable from the source.

### Kruskal

Computes a minimum spanning tree of a weighted undirected graph. The implementation uses a disjoint-set union data structure, also known as Union-Find.

### Edmonds-Karp

Computes a maximum flow in a directed capacitated network. This is a concrete implementation of the Ford-Fulkerson method using breadth-first search to choose shortest augmenting paths in the residual network.

## Project Structure

```text
.
├── examples/
│   ├── run_max_flow.py
│   ├── run_mst.py
│   └── run_shortest_path.py
├── figures/
├── src/
│   ├── __init__.py
│   ├── max_flow.py
│   ├── minimum_spanning_tree.py
│   ├── shortest_paths.py
│   └── utils.py
├── tests/
│   ├── test_max_flow.py
│   ├── test_mst.py
│   └── test_shortest_paths.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Technologies

- Python
- Matplotlib
- NetworkX
- pytest

## What I Learned

- How classical optimization algorithms can be implemented from first principles
- How shortest-path algorithms are based on repeated edge relaxation
- How greedy algorithms appear in minimum spanning tree problems
- How Union-Find makes Kruskal's algorithm efficient
- How maximum-flow algorithms use residual networks and augmenting paths
- How to combine algorithmic code with tests and visual examples
