"""Independent verification (S2, Umar Farooq's lead). Writes results/checks.csv. From the ZIP root:
    python3 code/verify.py
INDEPENDENCE: this file imports neither dfs_cycle.py nor kahn_cycle.py. Cycle decisions are recomputed by
reachability (BFS from every vertex: a cycle exists iff some vertex reaches itself through >=1 edge), a
different algorithm from both compared methods. It runs OUTSIDE all counters/timing.
Exit status 1 if any check fails.
"""
import csv
import json
import os
import sys
from collections import deque

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from graph_io import build_directed, verify_topological   # supplied helpers
from predictions import predicted                          # frozen hand predictions


def succ_lists(n, edges):
    s = [[] for _ in range(n)]
    for u, v in edges:
        s[u].append(v)
    return s


def bfs_path(s, src, dst):
    """Shortest path src ~> dst with >=1 edge (for src==dst: a cycle through src). None if none."""
    prev = {}
    dq = deque()
    for v in s[src]:
        if v not in prev:
            prev[v] = src
            dq.append(v)
    while dq:
        u = dq.popleft()
        if u == dst:
            path = [u]
            while True:
                u = prev[u]
                path.append(u)
                if u == src and len(path) > 1:
                    break
            return path[::-1]
        for v in s[u]:
            if v not in prev:
                prev[v] = u
                dq.append(v)
    return None


def reach_sizes(s):
    sizes = []
    for a in range(len(s)):
        seen = {a}
        todo = [a]
        while todo:
            u = todo.pop()
            for v in s[u]:
                if v not in seen:
                    seen.add(v)
                    todo.append(v)
        sizes.append(len(seen))
    return sizes


def find_cycle(n, s):
    for v in range(n):
        p = bfs_path(s, v, v)
        if p:
            return p                      # [v, ..., v]
    return None


def main():
    with open(os.path.join(ROOT, "data", "manifest.csv"), newline="") as f:
        manifest = list(csv.DictReader(f))
    with open(os.path.join(ROOT, "data", "generation_settings.json")) as f:
        settings = json.load(f)
    rows = []

    def rec(cid, method, check, ok, details):
        rows.append([cid, method, check, "true" if ok else "false", details])

    for m in manifest:
        cid = m["case_id"]
        with open(os.path.join(ROOT, m["input_file"])) as f:
            data = json.load(f)
        n, edges = data["n"], data["edges"]
        eset = {tuple(e) for e in edges}
        s = succ_lists(n, edges)
        adj = build_directed(n, edges)
        expected = settings[cid]["expected_cycle"]
        cyc_path = find_cycle(n, s)
        indep = cyc_path is not None
        outs = {}
        for method in ("dfs", "kahn"):
            with open(os.path.join(ROOT, "results", "outputs", f"{cid}_{method}.json")) as f:
                outs[method] = json.load(f)
        for method in ("dfs", "kahn"):
            o = outs[method]
            other = outs["kahn" if method == "dfs" else "dfs"]
            rec(cid, method, "cycle_matches_generator_structure", o["cycle"] == expected,
                f"method cycle={o['cycle']}, generator known structure cycle={expected} ({settings[cid]['recipe']})")
            rec(cid, method, "agrees_with_other_method", o["cycle"] == other["cycle"],
                f"{method}={o['cycle']} vs {'kahn' if method == 'dfs' else 'dfs'}={other['cycle']}")
            rec(cid, method, "agrees_with_independent_reachability_decision", o["cycle"] == indep,
                f"verify.py BFS-reachability decision cycle={indep}"
                + (f"; independent witness cycle {cyc_path}" if indep else "; no vertex reaches itself"))
            rec(cid, method, "input_is_manifest_input_and_E_consistent",
                o["V"] == n and o["E"] == len(edges) and f"E={len(edges)}" in m["parameters"],
                f"file {m['input_file']}: V={n}, E={len(edges)} (manifest {m['parameters']})")
            # witness / topological evidence
            if o["cycle"]:
                if method == "dfs":
                    u, v = o["certificate_edge"]
                    p = bfs_path(s, v, u) if u != v else [v]
                    ok = (u, v) in eset and p is not None and all((a, b) in eset for a, b in zip(p, p[1:]))
                    rec(cid, method, "witness_certificate_edge_closes_real_cycle", ok,
                        f"certificate edge {u}->{v} is an input edge and path {p} runs v~>u on real edges, "
                        f"closing a cycle of length {len(p)}")
                else:
                    removed = set(o["removal_order"])
                    on = set(cyc_path)
                    rec(cid, method, "witness_no_cycle_vertex_removed", not (removed & on),
                        f"independent cycle {cyc_path} shares no vertex with the {len(removed)} removed vertices")
            else:
                if method == "dfs":
                    sizes = reach_sizes(s)
                    order = sorted(range(n), key=lambda x: (-sizes[x], x))
                    rec(cid, method, "witness_topological_order_exists",
                        verify_topological(adj, order),
                        "independent order by descending reachable-set size passes graph_io.verify_topological "
                        "(so the graph is acyclic)")
                else:
                    rec(cid, method, "witness_removal_order_is_topological",
                        verify_topological(adj, o["removal_order"]),
                        f"kahn removal_order ({len(o['removal_order'])} vertices) passes graph_io.verify_topological")
            if method == "kahn":
                pos = {v: i for i, v in enumerate(o["removal_order"])}
                ok = all(a in pos and pos[a] < pos[b] for a, b in edges if b in pos)
                rec(cid, method, "removal_order_respects_predecessors", ok,
                    "every in-neighbour of a removed vertex was removed earlier (Kahn invariant)")
            # counter identities
            c = o["counters"]
            if method == "dfs":
                ok = c["edge_examinations"] <= len(edges) and c["vertices_entered"] <= n \
                    and c["peak_recursion_depth"] <= c["vertices_entered"] and c["state_init_entries"] == n
                det = (f"edge_examinations {c['edge_examinations']} <= E={len(edges)}; entered "
                       f"{c['vertices_entered']} <= V={n}; depth {c['peak_recursion_depth']}; init {c['state_init_entries']}=V")
            else:
                ok = c["indegree_build_edge_reads"] == len(edges) \
                    and c["total_edge_reads"] == c["indegree_build_edge_reads"] + c["removal_edge_reads"] \
                    and c["removal_edge_reads"] == sum(len(adj[v]) for v in o["removal_order"]) \
                    and (c["vertices_removed"] < n) == o["cycle"] and c["state_init_entries"] == n
                det = (f"build={c['indegree_build_edge_reads']}=E; total=build+removal={c['total_edge_reads']}; "
                       f"removal={c['removal_edge_reads']}=sum outdeg of removed; removed {c['vertices_removed']}<V={n} iff cycle")
            rec(cid, method, "counter_identities", ok, det)
            rec(cid, method, "instrumented_run_counters_equal_counter_run",
                bool(o.get("instrumented_run_matches_counter_run")),
                "trace=[] run returned identical counters to the trace=None run")
            # frozen prediction
            pred = predicted(cid, method)
            meas = {k: int(v) for k, v in c.items()}
            diffs = [f"{k}: predicted {pred[k]} measured {meas.get(k)}" for k in pred if meas.get(k) != pred[k]]
            rec(cid, method, "counters_match_frozen_hand_prediction", not diffs,
                "all %d counters equal the FROZEN prediction (results/analysis/D01-D04)" % len(pred) if not diffs
                else "MISMATCH " + "; ".join(diffs))
            tm = o["time_ns"]
            ok = len(tm["repeats"]) == 5 and tm["median"] == sorted(tm["repeats"])[2] and all(t > 0 for t in tm["repeats"])
            rec(cid, method, "timing_has_5_repeats_and_median", ok,
                f"5 repeats {tm['repeats']} ns, median {tm['median']} ns")
        # cross-method edge-read relation (DFS <= E <= Kahn total)
        d, k = outs["dfs"]["counters"]["edge_examinations"], outs["kahn"]["counters"]["total_edge_reads"]
        for method in ("dfs", "kahn"):
            rec(cid, method, "dfs_reads_le_E_le_kahn_total", d <= len(edges) <= k,
                f"dfs edge_examinations {d} <= E {len(edges)} <= kahn total_edge_reads {k}")
    with open(os.path.join(ROOT, "results", "checks.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["case_id", "method", "check", "passed", "details"])
        w.writerows(rows)
    bad = [r for r in rows if r[3] != "true"]
    print(f"{len(rows)} checks, {len(bad)} failed")
    for r in bad:
        print("FAIL", r)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
