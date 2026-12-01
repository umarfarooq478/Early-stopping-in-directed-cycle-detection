"""Kahn indegree-elimination cycle detection (A1, method label `kahn`).

Owner: S2 (Umar Farooq) — lead; see report Appendix A.
Rules (GRAPH_SPEC A1 / brief):
  * pass 1 builds every indegree: one `indegree_build_edge_reads` per outgoing entry scanned (=E).
  * FIFO queue seeded with zero-indegree vertices in ascending ID.
  * removal: dequeue u, read each outgoing entry (one `removal_edge_reads` each), decrement the
    neighbour; a neighbour is enqueued exactly when its indegree first becomes 0.
  * cycle = (vertices_removed < V).
  * peak_queue_length = max queue length observed after any enqueue (0 if nothing was enqueued).
  * state initialisation (indegree array of V entries) reported as `state_init_entries`.
"""
from collections import deque


def kahn_has_cycle(adj, trace=None):
    """Return (has_cycle, stats). `trace` = list or None.

    stats keys: indegree_build_edge_reads, removal_edge_reads, total_edge_reads,
    vertices_removed, peak_queue_length, state_init_entries.
    """
    n = len(adj)
    indeg = [0] * n                            # state initialisation: n entries
    stats = {
        "indegree_build_edge_reads": 0,
        "removal_edge_reads": 0,
        "total_edge_reads": 0,
        "vertices_removed": 0,
        "peak_queue_length": 0,
        "state_init_entries": n,
    }
    # pass 1: indegrees
    for u in range(n):
        for v in adj[u]:
            stats["indegree_build_edge_reads"] += 1
            indeg[v] += 1
    if trace is not None:
        trace.append({"event": "indegrees_built", "indegree": list(indeg),
                      "reads": stats["indegree_build_edge_reads"]})
    queue = deque()
    for v in range(n):                         # ascending seeding
        if indeg[v] == 0:
            queue.append(v)
            if len(queue) > stats["peak_queue_length"]:
                stats["peak_queue_length"] = len(queue)
            if trace is not None:
                trace.append({"event": "enqueue", "v": v, "why": "initial zero indegree",
                              "queue": list(queue)})
    # pass 2: removal
    while queue:
        u = queue.popleft()
        stats["vertices_removed"] += 1
        if trace is not None:
            trace.append({"event": "dequeue", "v": u, "queue": list(queue)})
        for v in adj[u]:
            stats["removal_edge_reads"] += 1
            before = indeg[v]
            indeg[v] -= 1
            enq = indeg[v] == 0
            if trace is not None:
                trace.append({"event": "decrement", "u": u, "v": v, "indegree_before": before,
                              "indegree_after": indeg[v], "removal_reads": stats["removal_edge_reads"]})
            if enq:
                queue.append(v)
                if len(queue) > stats["peak_queue_length"]:
                    stats["peak_queue_length"] = len(queue)
                if trace is not None:
                    trace.append({"event": "enqueue", "v": v, "why": "indegree reached 0",
                                  "queue": list(queue)})
    stats["total_edge_reads"] = stats["indegree_build_edge_reads"] + stats["removal_edge_reads"]
    has_cycle = stats["vertices_removed"] < n
    if trace is not None:
        trace.append({"event": "done", "removed": stats["vertices_removed"], "V": n, "cycle": has_cycle,
                      "indegree": list(indeg)})
    return has_cycle, stats
