"""Run dfs and kahn on all 11 saved inputs. From the ZIP root:  python3 code/run_experiments.py

Outside measurement: JSON load, validation, build_directed (graph_io), output writing.
Per case x method:
  1. counter run (trace=None) -> deterministic counters
  2. instrumented run (trace=[]) -> traces / orders; its counters must equal run 1
  3. 5 fresh timed runs (time.perf_counter_ns around ONE algorithm call; includes state/indegree
     initialisation, excludes everything else) -> time_ns repeats 1..5 + median
Writes results/measurements.csv, results/outputs/<case>_<method>.json, results/traces/*.
"""
import csv
import json
import os
import platform
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from graph_io import build_directed
from dfs_cycle import dfs_has_cycle
from kahn_cycle import kahn_has_cycle
from predictions import UNITS, DFS_METRICS, KAHN_METRICS

METHODS = {"dfs": (dfs_has_cycle, DFS_METRICS), "kahn": (kahn_has_cycle, KAHN_METRICS)}
TRACED = {"A1_W06", "A1_CHAL_LATE_090_RELAB"}      # full traces saved in results/traces/
REPEATS = 5


def counters(stats, cycle, metrics):
    row = {"cycle": int(cycle)}
    row.update({k: stats[k] for k in metrics if k != "cycle"})
    return row


def main():
    res = os.path.join(ROOT, "results")
    for sub in ("outputs", "traces", "plot_data"):
        os.makedirs(os.path.join(res, sub), exist_ok=True)
    with open(os.path.join(ROOT, "data", "manifest.csv"), newline="") as f:
        manifest = list(csv.DictReader(f))
    rows = []
    for m in manifest:
        cid = m["case_id"]
        with open(os.path.join(ROOT, m["input_file"])) as f:
            data = json.load(f)
        n, edges = data["n"], data["edges"]
        adj = build_directed(n, edges)         # validation + adjacency, OUTSIDE measurement
        for name, (fn, metrics) in METHODS.items():
            cyc, st = fn(adj)                                   # 1. counter run
            tr = []
            cyc_t, st_t = fn(adj, trace=tr)                     # 2. instrumented run
            same = (cyc == cyc_t) and all(st[k] == st_t[k] for k in st if k != "certificate_edge") \
                and st.get("certificate_edge") == st_t.get("certificate_edge")
            assert same, f"trace run changed counters on {cid}/{name}"
            cnt = counters(st, cyc, metrics)
            for k, v in cnt.items():
                rows.append([cid, name, k, v, UNITS[k], ""])
            times = []
            for rep in range(1, REPEATS + 1):                   # 3. timing
                t0 = time.perf_counter_ns()
                fn(adj)
                t1 = time.perf_counter_ns()
                times.append(t1 - t0)
                rows.append([cid, name, "time_ns", t1 - t0, "ns", rep])
            rows.append([cid, name, "time_ns", sorted(times)[REPEATS // 2], "ns", "median"])
            out = {"case_id": cid, "method": name, "input_file": m["input_file"], "V": n, "E": len(edges),
                   "cycle": bool(cyc), "instrumented_run_matches_counter_run": bool(same), "counters": cnt,
                   "units": {k: UNITS[k] for k in cnt},
                   "time_ns": {"repeats": times, "median": sorted(times)[REPEATS // 2], "unit": "ns"}}
            if name == "dfs":
                out["certificate_edge"] = st["certificate_edge"]
                out["entry_order"] = [e["v"] for e in tr if e["event"] == "enter"]
            else:
                out["removal_order"] = [e["v"] for e in tr if e["event"] == "dequeue"]
            with open(os.path.join(res, "outputs", f"{cid}_{name}.json"), "w") as f:
                json.dump(out, f, indent=1)
                f.write("\n")
            if cid in TRACED:
                with open(os.path.join(res, "traces", f"{cid}_{name}_trace.json"), "w") as f:
                    json.dump({"case_id": cid, "method": name, "edges": edges, "events": tr}, f, indent=1)
                    f.write("\n")
                with open(os.path.join(res, "traces", f"{cid}_{name}_trace.csv"), "w", newline="") as f:
                    keys = sorted({k for e in tr for k in e})
                    keys = ["event"] + [k for k in keys if k != "event"]
                    w = csv.DictWriter(f, fieldnames=keys, lineterminator="\n")
                    w.writeheader()
                    for e in tr:
                        w.writerow({k: json.dumps(v) if isinstance(v, (list, dict)) else v
                                    for k, v in e.items()})
    with open(os.path.join(res, "measurements.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["case_id", "method", "metric", "value", "unit", "repeat"])
        w.writerows(rows)
    env = {"python": platform.python_version(), "implementation": platform.python_implementation(),
           "platform": platform.platform(), "machine": platform.machine(), "timer": "time.perf_counter_ns",
           "repeats": REPEATS}
    with open(os.path.join(res, "environment.json"), "w") as f:
        json.dump(env, f, indent=1)
        f.write("\n")
    print(f"wrote {len(rows)} measurement rows, {2 * len(manifest)} outputs")


if __name__ == "__main__":
    main()
