"""Re-derive one case's counters from its saved input and compare with results/measurements.csv.
Usage (ZIP root):  python3 code/reproduce_result.py A1_CHAL_LATE_090_RELAB
Prints OK/MISMATCH per metric; exit 1 on mismatch. Time is not compared (machine dependent)."""
import csv
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from graph_io import build_directed
from dfs_cycle import dfs_has_cycle
from kahn_cycle import kahn_has_cycle

cid = sys.argv[1] if len(sys.argv) > 1 else "A1_CHAL_LATE_090_RELAB"
data = json.load(open(os.path.join(ROOT, "data", f"{cid}.json")))
adj = build_directed(data["n"], data["edges"])
saved = {}
for r in csv.DictReader(open(os.path.join(ROOT, "results", "measurements.csv"))):
    if r["case_id"] == cid and r["metric"] != "time_ns":
        saved[(r["method"], r["metric"])] = int(r["value"])
bad = 0
for name, fn in (("dfs", dfs_has_cycle), ("kahn", kahn_has_cycle)):
    cyc, st = fn(adj)
    st = dict(st, cycle=int(cyc))
    for (m, k), v in sorted(saved.items()):
        if m == name:
            ok = st[k] == v
            bad += not ok
            print(f"{'OK      ' if ok else 'MISMATCH'} {cid} {name} {k}: recomputed {st[k]} saved {v}")
sys.exit(1 if bad else 0)
