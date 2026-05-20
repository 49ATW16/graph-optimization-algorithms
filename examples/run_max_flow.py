"""Example: maximum flow with Edmonds-Karp."""

from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(PROJECT_ROOT))

from src.max_flow import edmonds_karp


def main() -> None:
    capacity = {
        "s": {"a": 10, "c": 10},
        "a": {"b": 4, "c": 2, "d": 8},
        "b": {"t": 10},
        "c": {"d": 9},
        "d": {"b": 6, "t": 10},
        "t": {},
    }

    value, flow = edmonds_karp(capacity, "s", "t")

    print(f"Maximum flow value: {value}\n")
    print("Flow on original arcs:")
    for u, neighbors in flow.items():
        for v, f in neighbors.items():
            if f > 0:
                print(f"  {u} -> {v}: {f} / {capacity[u][v]}")


if __name__ == "__main__":
    main()
