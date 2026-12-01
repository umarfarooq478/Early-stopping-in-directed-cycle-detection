"""Frozen hand predictions (results/analysis/D01, D02 — NOT derived from program output).

Closed forms in V (D01 §2, D02 §2) plus the W06 and challenge constants (D01 §1,§3; D02 §1,§3).
Used only for the prediction-vs-measured comparison (verify.py, make_plots.py).
"""
import re

UNITS = {
    "cycle": "bool", "edge_examinations": "edges", "vertices_entered": "vertices",
    "peak_recursion_depth": "frames", "indegree_build_edge_reads": "edges",
    "removal_edge_reads": "edges", "total_edge_reads": "edges", "vertices_removed": "vertices",
    "peak_queue_length": "vertices", "state_init_entries": "entries", "time_ns": "ns",
}
DFS_METRICS = ["cycle", "edge_examinations", "vertices_entered", "peak_recursion_depth", "state_init_entries"]
KAHN_METRICS = ["cycle", "indegree_build_edge_reads", "removal_edge_reads", "total_edge_reads",
                "vertices_removed", "peak_queue_length", "state_init_entries"]


def predicted(case_id, method):
    """Return {metric: predicted value} for (case_id, method)."""
    if case_id == "A1_W06":
        return ({"cycle": 1, "edge_examinations": 7, "vertices_entered": 6, "peak_recursion_depth": 4,
                 "state_init_entries": 6} if method == "dfs" else
                {"cycle": 1, "indegree_build_edge_reads": 8, "removal_edge_reads": 3,
                 "total_edge_reads": 11, "vertices_removed": 1, "peak_queue_length": 1,
                 "state_init_entries": 6})
    if case_id == "A1_CHAL_LATE_090_RELAB":
        V = 90
        return ({"cycle": 1, "edge_examinations": 3, "vertices_entered": 3, "peak_recursion_depth": 3,
                 "state_init_entries": V} if method == "dfs" else
                {"cycle": 1, "indegree_build_edge_reads": V - 1, "removal_edge_reads": V - 4,
                 "total_edge_reads": 2 * V - 5, "vertices_removed": V - 3, "peak_queue_length": 1,
                 "state_init_entries": V})
    m = re.fullmatch(r"A1_(ACY|CYC|LATE)_(\d{3})", case_id)
    if not m:
        raise KeyError(case_id)
    fam, V = m.group(1), int(m.group(2))
    if fam == "ACY":
        E = 2 * V - 3
        return ({"cycle": 0, "edge_examinations": E, "vertices_entered": V, "peak_recursion_depth": V,
                 "state_init_entries": V} if method == "dfs" else
                {"cycle": 0, "indegree_build_edge_reads": E, "removal_edge_reads": E,
                 "total_edge_reads": 2 * E, "vertices_removed": V, "peak_queue_length": 1,
                 "state_init_entries": V})
    if fam == "CYC":
        return ({"cycle": 1, "edge_examinations": V, "vertices_entered": V, "peak_recursion_depth": V,
                 "state_init_entries": V} if method == "dfs" else
                {"cycle": 1, "indegree_build_edge_reads": V, "removal_edge_reads": 0,
                 "total_edge_reads": V, "vertices_removed": 0, "peak_queue_length": 0,
                 "state_init_entries": V})
    return ({"cycle": 1, "edge_examinations": V - 1, "vertices_entered": V, "peak_recursion_depth": V - 3,
             "state_init_entries": V} if method == "dfs" else
            {"cycle": 1, "indegree_build_edge_reads": V - 1, "removal_edge_reads": V - 4,
             "total_edge_reads": 2 * V - 5, "vertices_removed": V - 3, "peak_queue_length": 1,
             "state_init_entries": V})
