"""Generate all A1 inputs (GRAPH_SPEC A1 recipes), data/manifest.csv and data/generation_settings.json.

Run from the ZIP root:  python3 code/generate.py
Deterministic; seeds blank. Joint work (COLLAB). Validates each input with graph_io.build_directed.
"""
import csv
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from graph_io import build_directed  # supplied helper (credited in code/CREDITS.md)

SIZES = (30, 90, 270)


def acyclic(V):
    return [[i, i + 1] for i in range(V - 1)] + [[i, i + 2] for i in range(V - 2)]


def long_cycle(V):
    return [[i, (i + 1) % V] for i in range(V)]


def late_cycle(V):
    return [[i, i + 1] for i in range(V - 4)] + [[V - 3, V - 2], [V - 2, V - 1], [V - 1, V - 3]]


def relabel_late(V):
    """Challenge: V-3,V-2,V-1 -> 0,1,2 ; chain vertex i -> i+3, applied to every edge."""
    def m(x):
        return x - (V - 3) if x >= V - 3 else x + 3
    return [[m(u), m(v)] for u, v in late_cycle(V)]


# Worked example A1_W06 (design rationale: work/decisions.md D4)
W06 = [[0, 1], [0, 2], [0, 5], [1, 5], [2, 1], [2, 3], [3, 4], [4, 2]]


def cases():
    out = []
    for tag, fam, fn, expect, rule in (
        ("ACY", "acyclic_chain", acyclic, False, "edges (i,i+1) 0<=i<V-1 and (i,i+2) 0<=i<V-2"),
        ("CYC", "one_long_cycle", long_cycle, True, "edges (i,(i+1) mod V) 0<=i<V"),
        ("LATE", "late_small_cycle", late_cycle, True,
         "chain (i,i+1) 0<=i<V-4 plus 3-cycle (V-3,V-2),(V-2,V-1),(V-1,V-3)"),
    ):
        for V in SIZES:
            out.append((f"A1_{tag}_{V:03d}", fam, V, fn(V), expect, rule, "core"))
    out.append(("A1_W06", "worked_example", 6, W06, True,
                "hand-designed six-vertex graph: acyclic branch {0,1,5} + cycle 2->3->4->2 (decisions.md D4)",
                "worked example"))
    out.append(("A1_CHAL_LATE_090_RELAB", "challenge_relabelled", 90, relabel_late(90), True,
                "A1_LATE_090 with V-3,V-2,V-1 -> 0,1,2 and chain vertex i -> i+3 on every edge",
                "challenge"))
    return out


def main():
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    manifest, settings = [], {}
    for cid, fam, V, edges, expect, rule, role in cases():
        build_directed(V, edges)          # validation only (raises on a bad input)
        rel = f"data/{cid}.json"
        with open(os.path.join(ROOT, rel), "w") as f:
            json.dump({"directed": True, "n": V, "edges": edges}, f)
            f.write("\n")
        manifest.append([cid, fam, f"V={V}", rel,
                         f"V={V};E={len(edges)};role={role};settings=data/generation_settings.json", ""])
        settings[cid] = {"family": fam, "V": V, "E": len(edges), "role": role,
                         "expected_cycle": expect, "recipe": rule, "seed": None}
    settings["_notes"] = {
        "generator": "code/generate.py",
        "deterministic": True,
        "relabel_mapping_V90": "v -> v-87 for v in {87,88,89}; v -> v+3 for chain v in 0..86",
        "expected_cycle": "ground truth from construction: ACY acyclic by i<j ordering; CYC and LATE/W06/CHAL contain a known 3-/V-cycle",
    }
    with open(os.path.join(ROOT, "data", "manifest.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["case_id", "family", "size_or_setting", "input_file", "parameters", "seed"])
        w.writerows(manifest)
    with open(os.path.join(ROOT, "data", "generation_settings.json"), "w") as f:
        json.dump(settings, f, indent=2)
        f.write("\n")
    print(f"wrote {len(manifest)} inputs, data/manifest.csv, data/generation_settings.json")


if __name__ == "__main__":
    main()
