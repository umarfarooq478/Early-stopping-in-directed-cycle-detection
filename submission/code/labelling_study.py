"""Exhaustive check of the min/max-DFS-reads-over-labellings derivation (D03) at V=8.
From the ZIP root:  python3 code/labelling_study.py
Structure: path p0->p1->p2->p3->p4 plus a disjoint 3-cycle c0->c1->c2->c0. All 8! = 40320 bijections of
IDs 0..7 onto these structure vertices are built with graph_io.build_directed and run through BOTH
methods. Supporting study of the derivation (not one of the 11 saved cases). Writes
results/plot_data/labelling_study_v08.csv and results/labelling_study_v08_summary.json.
"""
import csv
import itertools
import json
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from graph_io import build_directed
from dfs_cycle import dfs_has_cycle
from kahn_cycle import kahn_has_cycle

V = 8
# structure vertices 0..4 = p0..p4 ; 5,6,7 = c0,c1,c2
STRUCT = [(0, 1), (1, 2), (2, 3), (3, 4), (5, 6), (6, 7), (7, 5)]


def main():
    dist, kahn_totals, kahn_peaks = Counter(), Counter(), Counter()
    formula_ok = True
    n_max_head = n_zero_on_cycle = 0
    total = 0
    best = {}
    for perm in itertools.permutations(range(V)):          # perm[s] = ID given to structure vertex s
        edges = [[perm[a], perm[b]] for a, b in STRUCT]
        adj = build_directed(V, edges)
        cyc, st = dfs_has_cycle(adj)
        assert cyc
        r = st["edge_examinations"]
        dist[r] += 1
        total += 1
        kc, ks = kahn_has_cycle(adj)
        assert kc
        kahn_totals[ks["total_edge_reads"]] += 1
        kahn_peaks[ks["peak_queue_length"]] += 1
        m = min(perm[5], perm[6], perm[7])
        below = [k for k in range(5) if perm[k] < m]
        pred = 3 + (V - 4 - min(below)) if below else 3     # D03 formula
        formula_ok &= (pred == r)
        n_max_head += perm[0] < m
        n_zero_on_cycle += (perm[5] == 0 or perm[6] == 0 or perm[7] == 0)
        best.setdefault(r, perm)
    summary = {
        "V": V, "E": V - 1, "labellings": total,
        "dfs_min": min(dist), "dfs_max": max(dist),
        "dfs_values_attained": sorted(dist),
        "all_values_3_to_E_attained": sorted(dist) == list(range(3, V)),
        "formula_3_plus_(V-4-k*)_matches_every_labelling": bool(formula_ok),
        "fraction_with_dfs_reads_equal_E": dist[V - 1] / total,
        "fraction_path_head_below_all_cycle_ids": n_max_head / total,
        "fraction_vertex0_on_cycle": n_zero_on_cycle / total,
        "kahn_total_edge_reads_values": dict(kahn_totals),
        "kahn_peak_queue_values": dict(kahn_peaks),
        "example_permutation_per_value": {str(k): list(v) for k, v in sorted(best.items())},
        "example_note": "perm[s] = ID assigned to structure vertex s; s=0..4 path p0..p4, s=5..7 cycle c0..c2",
    }
    os.makedirs(os.path.join(ROOT, "results", "plot_data"), exist_ok=True)
    with open(os.path.join(ROOT, "results", "plot_data", "labelling_study_v08.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["dfs_edge_examinations", "labellings", "fraction"])
        for k in sorted(dist):
            w.writerow([k, dist[k], dist[k] / total])
    with open(os.path.join(ROOT, "results", "labelling_study_v08_summary.json"), "w") as f:
        json.dump(summary, f, indent=1)
        f.write("\n")
    print(json.dumps({k: v for k, v in summary.items() if k != "example_permutation_per_value"}, indent=1))


if __name__ == "__main__":
    main()
