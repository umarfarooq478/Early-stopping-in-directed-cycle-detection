"""Early-stopping recursive DFS cycle detection (A1, method label `dfs`).

Owner: S1 (Abdul Rehman) — lead; see report Appendix A.
Rules (GRAPH_SPEC A1 / brief):
  * white(0)/grey(1)/black(2); grey on entry, black on completion.
  * roots ascending ID, neighbours ascending (adjacency from graph_io.build_directed).
  * every read of ONE outgoing adjacency entry = 1 edge examination (counted before the
    colour is inspected, even if the target was already visited).
  * an edge to a GREY vertex is a cycle certificate -> stop ALL work (also the outer root loop).
    an edge to a BLACK vertex is not a certificate.
  * state initialisation (colour array of V entries) is reported as `state_init_entries`
    and is NOT part of `edge_examinations`.
"""
import sys

# Recursion depth needed is at most V frames (V <= 270 here) plus a few; 10000 is ample.
sys.setrecursionlimit(10000)

WHITE, GREY, BLACK = 0, 1, 2
_NAME = {WHITE: "white", GREY: "grey", BLACK: "black"}


def dfs_has_cycle(adj, trace=None):
    """Return (has_cycle, stats). `adj` = sorted adjacency lists. `trace` = list or None.

    stats keys: edge_examinations, vertices_entered, peak_recursion_depth,
    state_init_entries, certificate_edge ([u, v] or None).
    """
    n = len(adj)
    color = [WHITE] * n                       # state initialisation: n entries
    stats = {
        "edge_examinations": 0,
        "vertices_entered": 0,
        "peak_recursion_depth": 0,
        "state_init_entries": n,
        "certificate_edge": None,
    }

    def snapshot():
        return "".join("WGB"[c] for c in color)

    def visit(u, depth):
        color[u] = GREY
        stats["vertices_entered"] += 1
        if depth > stats["peak_recursion_depth"]:
            stats["peak_recursion_depth"] = depth
        if trace is not None:
            trace.append({"event": "enter", "v": u, "depth": depth, "colours": snapshot()})
        for v in adj[u]:
            stats["edge_examinations"] += 1   # one adjacency entry read
            c = color[v]
            if c == GREY:                     # back edge: certificate, stop everything
                stats["certificate_edge"] = [u, v]
                if trace is not None:
                    trace.append({"event": "edge", "u": u, "v": v, "target": "grey",
                                  "type": "back (CERTIFICATE)", "examinations": stats["edge_examinations"],
                                  "colours": snapshot()})
                return True
            if c == WHITE:
                if trace is not None:
                    trace.append({"event": "edge", "u": u, "v": v, "target": "white", "type": "tree",
                                  "examinations": stats["edge_examinations"], "colours": snapshot()})
                if visit(v, depth + 1):
                    return True
            else:                             # black: finished vertex, NOT a certificate
                if trace is not None:
                    trace.append({"event": "edge", "u": u, "v": v, "target": "black",
                                  "type": "forward/cross (not a certificate)",
                                  "examinations": stats["edge_examinations"], "colours": snapshot()})
        color[u] = BLACK
        if trace is not None:
            trace.append({"event": "finish", "v": u, "depth": depth, "colours": snapshot()})
        return False

    for root in range(n):                     # outer loop: colour test only, no edge read
        if color[root] == WHITE:
            if visit(root, 1):
                return True, stats            # stop outer root loop too
    return False, stats
