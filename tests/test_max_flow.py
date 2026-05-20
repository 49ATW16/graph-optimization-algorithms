from src.max_flow import edmonds_karp


def test_edmonds_karp_computes_max_flow():
    capacity = {
        "s": {"a": 10, "c": 10},
        "a": {"b": 4, "c": 2, "d": 8},
        "b": {"t": 10},
        "c": {"d": 9},
        "d": {"b": 6, "t": 10},
        "t": {},
    }

    value, flow = edmonds_karp(capacity, "s", "t")

    assert value == 19
    assert sum(flow["s"].values()) == 19
    assert flow["b"]["t"] + flow["d"]["t"] == 19


def test_edmonds_karp_zero_flow_when_sink_unreachable():
    capacity = {
        "s": {"a": 3},
        "a": {},
        "t": {},
    }

    value, flow = edmonds_karp(capacity, "s", "t")

    assert value == 0
