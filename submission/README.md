# CS5005 A1 — Early stopping in directed cycle detection (Group G15)

Students: **Abdul Rehman (26I-7828, Student 1)**, **Umar Farooq (26I-7832, Student 2)**.
Question: *When does early-stopping DFS reduce cycle-detection work compared with indegree elimination, after preprocessing is included?*

## Environment
- Python **3.13.18** (CPython, Linux x86_64) used for the saved results; the code uses only features of Python 3.10+, but only 3.13.18 was tested.
- Algorithms, generator, runner, verifier: **standard library only**. Plots: `matplotlib==3.11.2` (`pip install -r code/requirements.txt`).
- Report/slides: TeX Live (`pdflatex`, packages `beamer`, `tikz`, `seqsplit`, `booktabs`, `tabularx`, `needspace`, `enumitem`, `fancyhdr`).
- `sys.setrecursionlimit(10000)` is set in `code/dfs_cycle.py` (largest input V=270 needs about 275 frames).
- Credit: `code/graph_io.py` is the **supplied, unmodified** course helper (we use `build_directed` outside measurement and `verify_topological` in the checker). See `code/CREDITS.md`.

## Commands (run from the ZIP root; all paths relative)
```
python3 code/generate.py            # data/*.json, data/manifest.csv, data/generation_settings.json
python3 code/run_experiments.py     # results/outputs, results/traces, results/measurements.csv, results/environment.json
python3 code/verify.py              # results/checks.csv   (exit code 1 if any check fails)
python3 code/labelling_study.py     # results/plot_data/labelling_study_v08.csv, results/labelling_study_v08_summary.json
pip install -r code/requirements.txt
python3 code/make_plots.py          # report/figures/*.pdf, results/plot_data/*.csv, report/table_results.tex, code/slides_src/numbers.tex
(cd report && pdflatex -interaction=nonstopmode -halt-on-error main.tex && pdflatex -interaction=nonstopmode -halt-on-error main.tex)
(cd code/slides_src && pdflatex -interaction=nonstopmode -halt-on-error presentation.tex && cp presentation.pdf ../../slides/presentation.pdf)
```
Analysis evidence cited by the report (frozen derivations D01–D04, SHA-256 list, erratum M00, independent re-derivation R0, cross-reviews) is in `results/analysis/`.
Re-running regenerates counters exactly; the `time_ns` rows change (machine dependent); the timing sentences and the 18.9 ratio in the report text then describe the saved run only.

**Reproduce one report result** (the challenge row of Table 1, DFS 3 reads / Kahn 175):
`python3 code/reproduce_result.py A1_CHAL_LATE_090_RELAB` — recomputes both methods from `data/A1_CHAL_LATE_090_RELAB.json` and compares every counter with `results/measurements.csv` (all lines print `OK`).

## Method labels, metrics, units
Methods: `dfs` (early-stopping recursive DFS, `code/dfs_cycle.py`), `kahn` (indegree elimination, `code/kahn_cycle.py`).
| metric | method | unit | definition |
|---|---|---|---|
| `cycle` | both | bool | 1 iff a directed cycle was found (DFS: grey edge; Kahn: removed < V) |
| `edge_examinations` | dfs | edges | +1 for every adjacency entry read, even if the target is visited; counted before the colour test |
| `vertices_entered` | dfs | vertices | first entries (white→grey) |
| `peak_recursion_depth` | dfs | frames | max simultaneously live `visit` frames (root = 1) |
| `indegree_build_edge_reads` | kahn | edges | one per outgoing entry scanned in pass 1 (= E) |
| `removal_edge_reads` | kahn | edges | one per outgoing entry of each dequeued vertex |
| `total_edge_reads` | kahn | edges | build + removal |
| `vertices_removed` | kahn | vertices | dequeued vertices |
| `peak_queue_length` | kahn | vertices | max FIFO length after any enqueue (0 if none) |
| `state_init_entries` | both | entries | cells of the colour / indegree array (= V); not part of edge counts |
| `time_ns` | both | ns | `time.perf_counter_ns` around ONE algorithm call (includes state/indegree init and counter overhead; excludes file I/O, validation, `build_directed`, verification, writing); repeats `1..5` and `median` |
Deterministic counts have a blank `repeat`.

## Files
- `data/manifest.csv` (header `case_id,family,size_or_setting,input_file,parameters,seed`), `data/<case_id>.json` = `{"directed":true,"n":V,"edges":[[u,v],...]}`, `data/generation_settings.json` (expected cycle truth, recipes).
- `results/measurements.csv` (`case_id,method,metric,value,unit,repeat`), `results/checks.csv` (`case_id,method,check,passed,details`).
- `results/outputs/<case_id>_<method>.json` (22 files). Fields: `case_id, method, input_file, V, E, cycle, instrumented_run_matches_counter_run, counters{metric:value}, units, time_ns{repeats[5], median, unit}`; dfs adds `certificate_edge` `[u,v]` and `entry_order`; kahn adds `removal_order`.
- `results/traces/A1_W06_{dfs,kahn}_trace.{json,csv}` (worked example) and `A1_CHAL_LATE_090_RELAB_{dfs,kahn}_trace.{json,csv}`. DFS events: `enter` (depth, colours W/G/B string), `edge` (target colour, type, running examinations), `finish`. Kahn events: `indegrees_built`, `enqueue`, `dequeue`, `decrement` (before/after), `done`.
- `results/plot_data/*.csv` numeric data behind every figure/table; `results/environment.json`.
- `slides/presentation.pdf` (10 slides following the course two-student presentation template; source `code/slides_src/presentation.tex`, built with pdflatex twice).

## Cases
`A1_ACY_030|090|270` (acyclic_chain), `A1_CYC_030|090|270` (one_long_cycle), `A1_LATE_030|090|270` (late_small_cycle), `A1_W06` (worked_example, V=6, E=8, own design — see report §3), `A1_CHAL_LATE_090_RELAB` (challenge_relabelled). 11 cases × 2 methods = 22 outputs.

## Report figure/table → cases → inputs → results → command
| report item | case IDs | inputs | result files | command |
|---|---|---|---|---|
| §3 worked-example table | `A1_W06` | `data/A1_W06.json` | `results/traces/A1_W06_*_trace.*`, `results/outputs/A1_W06_*.json` | `python3 code/run_experiments.py` |
| Table 1 (counters, 11 cases) | all 11 | `data/*.json` | `results/measurements.csv`, `results/plot_data/prediction_vs_measured.csv`, `report/table_results.tex` | `run_experiments.py` then `make_plots.py` |
| Fig. 1 (edge reads vs V) | ACY/CYC/LATE × 30,90,270 | `data/A1_{ACY,CYC,LATE}_*.json` | `results/plot_data/fig1_edge_reads_by_family.csv`, `report/figures/fig1_edge_reads.pdf` | `make_plots.py` |
| §7.1/§7.2 timing sentences (no table) | all 11 | same | `results/plot_data/timing_ns.csv`, `time_ns` rows | `run_experiments.py`, `make_plots.py` |
| Fig. 2 + §7.2 challenge | `A1_LATE_090`, `A1_CHAL_LATE_090_RELAB` | `data/A1_LATE_090.json`, `data/A1_CHAL_LATE_090_RELAB.json` | `results/plot_data/fig2_challenge.csv`, `results/traces/A1_CHAL_*` | `make_plots.py`; `reproduce_result.py A1_CHAL_LATE_090_RELAB` |
| §5 labelling extremes / §7.2 V=8 study | (supporting enumeration, in-memory, not one of the 11 cases) | generated by `code/labelling_study.py` | `results/labelling_study_v08_summary.json`, `results/plot_data/labelling_study_v08.csv` | `python3 code/labelling_study.py` |
| §7.1 "231 checks true" | all 11 | – | `results/checks.csv` | `python3 code/verify.py` |

## Member → role → files → functions (consistent with report Appendix A)
| member | assigned role (brief p.4) | files | functions |
|---|---|---|---|
| Abdul Rehman (26I-7828, S1) | implement/instrument DFS; derive small-example edge counts and min/max relabelling counts; justify grey-edge rule | `code/dfs_cycle.py`, `code/labelling_study.py`; analysis: report §3 (DFS), §4 (grey edge), §5 (DFS, labelling extremes) | `dfs_has_cycle` (+ nested `visit`), `labelling_study.main` |
| Umar Farooq (26I-7832, S2) | implement/instrument Kahn; derive two-pass counts; justify stopping criterion; independently check all cycle decisions | `code/kahn_cycle.py`, `code/verify.py`, `code/predictions.py`; analysis: report §3 (Kahn), §4 (stopping), §5 (Kahn) | `kahn_has_cycle`, `verify.main`, `find_cycle`, `bfs_path`, `reach_sizes`, `predicted` |
| joint | inputs, experiments, interpretation, conclusion | `code/generate.py`, `code/run_experiments.py`, `code/make_plots.py`, `code/reproduce_result.py`, `report/main.tex`, `slides/` | `acyclic`, `long_cycle`, `late_cycle`, `relabel_late`, `W06`, `run_experiments.main`, … |
**Planned vs actual:** the roles above are the planned ones from the brief. In this build the first drafts of all code, derivations and text were produced with an AI assistant (see report Appendix B); each student's actual personal work, re-runs and corrections are for them to state in Appendix A (`TODO-STUDENT-CONFIRM` markers in `report/main.tex`).
