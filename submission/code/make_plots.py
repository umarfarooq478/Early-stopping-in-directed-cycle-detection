"""Figures + numeric plot data + prediction-vs-measured table. From the ZIP root: python3 code/make_plots.py
Dependency: matplotlib (only here). Reads results/measurements.csv; writes report/figures/*.pdf,
results/plot_data/*.csv and code/slides_src/numbers.tex.
"""
import csv
import os
import sys
from collections import defaultdict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from predictions import predicted

M = defaultdict(dict)       # (case, method) -> metric -> value (deterministic)
T = {}                      # (case, method) -> {repeat: ns}
with open(os.path.join(ROOT, "results", "measurements.csv"), newline="") as f:
    for r in csv.DictReader(f):
        if r["metric"] == "time_ns":
            T.setdefault((r["case_id"], r["method"]), {})[r["repeat"]] = int(r["value"])
        else:
            M[(r["case_id"], r["method"])][r["metric"]] = int(r["value"])

PD = os.path.join(ROOT, "results", "plot_data")
FIG = os.path.join(ROOT, "report", "figures")
os.makedirs(PD, exist_ok=True)
os.makedirs(FIG, exist_ok=True)
FAM = [("ACY", "Acyclic chain"), ("CYC", "One long cycle"), ("LATE", "Late small cycle")]
SIZES = (30, 90, 270)


def w(name, header, rows):
    with open(os.path.join(PD, name), "w", newline="") as f:
        cw = csv.writer(f, lineterminator="\n")
        cw.writerow(header)
        cw.writerows(rows)


# ---- Fig 1 data/plot
rows = []
for tag, _ in FAM:
    for V in SIZES:
        c = f"A1_{tag}_{V:03d}"
        rows.append([c, V, M[(c, "dfs")]["edge_examinations"], M[(c, "kahn")]["indegree_build_edge_reads"],
                     M[(c, "kahn")]["total_edge_reads"], M[(c, "dfs")]["state_init_entries"]])
w("fig1_edge_reads_by_family.csv",
  ["case_id", "V", "dfs_edge_examinations_edges", "kahn_indegree_build_edge_reads_edges",
   "kahn_total_edge_reads_edges", "state_init_entries_entries"], rows)
fig, axs = plt.subplots(1, 3, figsize=(7.2, 2.1), sharey=False)
for ax, (tag, title) in zip(axs, FAM):
    sub = [r for r in rows if r[0].startswith(f"A1_{tag}_")]
    xs = [r[1] for r in sub]
    ax.plot(xs, [r[4] for r in sub], "s-", color="#c0392b", label="Kahn total")
    ax.plot(xs, [r[3] for r in sub], "^--", color="#e59866", label="Kahn build only")
    ax.plot(xs, [r[2] for r in sub], "o-", color="#1f4e79", label="DFS")
    ax.set_title(title, fontsize=9)
    ax.set_xlabel("V (vertices)", fontsize=8)
    ax.set_xticks(xs)
    ax.tick_params(labelsize=7)
    ax.grid(alpha=.3)
axs[0].set_ylabel("edge reads (edges)", fontsize=8)
axs[0].legend(fontsize=7)
fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig1_edge_reads.pdf"))
plt.close(fig)

# ---- Fig 2 challenge
pairs = [("A1_LATE_090", "original labelling"), ("A1_CHAL_LATE_090_RELAB", "cycle relabelled to 0,1,2")]
rows2 = []
for c, lab in pairs:
    rows2.append([c, lab, M[(c, "dfs")]["edge_examinations"], M[(c, "kahn")]["total_edge_reads"],
                  M[(c, "dfs")]["state_init_entries"]])
w("fig2_challenge.csv", ["case_id", "labelling", "dfs_edge_examinations_edges", "kahn_total_edge_reads_edges",
                         "state_init_entries_entries"], rows2)
fig, ax = plt.subplots(figsize=(4.2, 2.1))
x = range(2)
ax.bar([i - 0.2 for i in x], [r[2] for r in rows2], 0.4, color="#1f4e79", label="DFS edge reads")
ax.bar([i + 0.2 for i in x], [r[3] for r in rows2], 0.4, color="#c0392b", label="Kahn total edge reads")
for i, r in enumerate(rows2):
    ax.text(i - 0.2, r[2] + 3, str(r[2]), ha="center", fontsize=8)
    ax.text(i + 0.2, r[3] + 3, str(r[3]), ha="center", fontsize=8)
ax.axhline(rows2[0][4], color="gray", ls=":", lw=1)
ax.text(1.45, rows2[0][4] + 3, f"V={rows2[0][4]} state entries (both)", ha="right", fontsize=7, color="gray")
ax.set_xticks(list(x))
ax.set_xticklabels([f"{r[0]}\n({r[1]})" for r in rows2], fontsize=7)
ax.set_ylabel("edge reads (edges)", fontsize=8)
ax.tick_params(labelsize=7)
ax.legend(fontsize=7, loc="upper center")
ax.set_ylim(0, 215)
fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig2_challenge.pdf"))
plt.close(fig)

# ---- prediction vs measured
pv = []
for (c, m), d in sorted(M.items()):
    pr = predicted(c, m)
    for k in pr:
        pv.append([c, m, k, pr[k], d[k], "yes" if pr[k] == d[k] else "NO"])
w("prediction_vs_measured.csv", ["case_id", "method", "metric", "predicted", "measured", "match"], pv)

# ---- timing medians
rows3 = []
for (c, m), d in sorted(T.items()):
    rows3.append([c, m, d["median"]] + [d[str(i)] for i in range(1, 6)])
w("timing_ns.csv", ["case_id", "method", "median_ns"] + [f"repeat{i}_ns" for i in range(1, 6)], rows3)

# ---- macros for slides
with open(os.path.join(HERE, "slides_src", "numbers.tex"), "w") as f:
    def mac(n, v):
        f.write(f"\\newcommand{{\\{n}}}{{{v}}}\n")
    mac("WdfsEx", M[("A1_W06", "dfs")]["edge_examinations"])
    mac("WkahnTot", M[("A1_W06", "kahn")]["total_edge_reads"])
    mac("WkahnBuild", M[("A1_W06", "kahn")]["indegree_build_edge_reads"])
    mac("WkahnRem", M[("A1_W06", "kahn")]["removal_edge_reads"])
    mac("LdfsEx", M[("A1_LATE_090", "dfs")]["edge_examinations"])
    mac("LkahnTot", M[("A1_LATE_090", "kahn")]["total_edge_reads"])
    mac("CdfsEx", M[("A1_CHAL_LATE_090_RELAB", "dfs")]["edge_examinations"])
    mac("CkahnTot", M[("A1_CHAL_LATE_090_RELAB", "kahn")]["total_edge_reads"])
    for tag in ("ACY", "CYC", "LATE"):
        c = f"A1_{tag}_270"
        mac(f"{tag}dfs", M[(c, "dfs")]["edge_examinations"])
        mac(f"{tag}kahn", M[(c, "kahn")]["total_edge_reads"])
# ---- LaTeX tables (\input by report/main.tex)
import json
order = [f"A1_{t}_{V:03d}" for t in ("ACY", "CYC", "LATE") for V in SIZES] + ["A1_W06", "A1_CHAL_LATE_090_RELAB"]
def tex(c):
    return c.replace("_", "\\_")
lines = []
for c in order:
    with open(os.path.join(ROOT, "results", "outputs", f"{c}_dfs.json")) as f:
        o = json.load(f)
    d, k = M[(c, "dfs")], M[(c, "kahn")]
    ok = all(r[5] == "yes" for r in pv if r[0] == c)
    lines.append(f"\\Path{{{c}}} & {o['V']} & {o['E']} & {k['cycle']} & {d['edge_examinations']} & {d['vertices_entered']} & "
                 f"{d['peak_recursion_depth']} & {k['indegree_build_edge_reads']} & {k['removal_edge_reads']} & "
                 f"{k['total_edge_reads']} & {k['vertices_removed']} & {k['peak_queue_length']} & {'yes' if ok else 'NO'} \\\\")
with open(os.path.join(ROOT, "report", "table_results.tex"), "w") as f:
    f.write("\\begin{tabular}{@{}lrrcrrrrrrrrc@{}}\n\\toprule\n"
            "Case ID & $V$ & $E$ & cyc & D reads & D ent. & D depth & K build & K rem. & K total & K removed & K peak q & =pred\\\\\n"
            "\\midrule\n" + "\n".join(lines) + "\n\\bottomrule\n\\end{tabular}\n")
rows_t = []
for c in order:
    dm, km = T[(c, "dfs")]["median"], T[(c, "kahn")]["median"]
    rows_t.append((c.replace("A1_", "").replace("_", "\\_"), dm / 1000, km / 1000, km / dm))
half = (len(rows_t) + 1) // 2
lines = []
for a in range(half):
    r = rows_t[a]
    cells = f"\\texttt{{{r[0]}}} & {r[1]:.1f} & {r[2]:.1f} & {r[3]:.2f}"
    if a + half < len(rows_t):
        r = rows_t[a + half]
        cells += f" & \\texttt{{{r[0]}}} & {r[1]:.1f} & {r[2]:.1f} & {r[3]:.2f}"
    else:
        cells += " & & & &"
    lines.append(cells + " \\\\")
with open(os.path.join(ROOT, "report", "table_timing.tex"), "w") as f:
    f.write("\\begin{tabular}{@{}lrrrlrrr@{}}\n\\toprule\n"
            "Case (A1\\_ prefix) & DFS & Kahn & K/D & Case & DFS & Kahn & K/D\\\\\n\\midrule\n"
            + "\n".join(lines) + "\n\\bottomrule\n\\end{tabular}\n")
print("plots + plot data written; mismatches:", sum(1 for r in pv if r[5] != "yes"))
