# VERIFY_R1 — submission verification, round 1
Verifier: VERIFY agent. Date 2026-12-01. Subject: `work/upload/CS5005_G15_A1_Submission.zip` (+ `CS5005_G15_A1_Report.pdf`).
Method: ZIP extracted into a fresh temp dir (outside the repo); every README command executed there in order; nothing in the repo was modified except this file.

## 0. Run log (fresh extract)
| step | command | result |
|---|---|---|
| extract | `unzip ... -d $D` | root = `README.md code data report results slides`, no enclosing folder; 73 entries |
| generate | `python3 code/generate.py` | `wrote 11 inputs ...` exit 0; regenerated `data/` byte-identical to ZIP (`diff -r` empty) |
| run | `python3 code/run_experiments.py` | `wrote 264 measurement rows, 22 outputs` exit 0 |
| verify | `python3 code/verify.py` | `231 checks, 0 failed` exit 0 |
| labelling | `python3 code/labelling_study.py` | exit 0; `labellings 40320, dfs 3..7, fraction_with_dfs_reads_equal_E 0.25, vertex0_on_cycle 0.375, kahn total {11: 40320}` |
| reproduce | `python3 code/reproduce_result.py A1_CHAL_LATE_090_RELAB` | 12 lines, all `OK` (dfs 3, kahn 89+86=175); also `A1_W06` all OK |
| plots | `python3 code/make_plots.py` (matplotlib 3.11.2 already present) | `plots + plot data written; mismatches: 0` |
| report x2 | `pdflatex -interaction=nonstopmode -halt-on-error main.tex` twice | exit 0 / 0, 11 pages, 612x792 pt (Letter), only Underfull warnings, no undefined refs/citations |
| slides | `pdflatex ... presentation.tex` | exit 0, 8 pages; shipped `slides/presentation.pdf` also 8 pages |
| counter diff | regenerated vs ZIP `results/measurements.csv`, all rows with metric != time_ns | 133 vs 133 rows, **identical** (`True`). Only `time_ns` rows, `outputs/*.json` timing fields, `checks.csv` timing-detail strings and `plot_data/timing_ns.csv` differ (expected, machine-dependent) |
| PDF vs recompile | `pdftotext` diff of shipped Report.pdf vs recompiled | differ only in Table 2 timing numbers (same 11 pages, same line counts) |

## 1. Structural facts
- ZIP names: `CS5005_G15_A1_Report.pdf`, `CS5005_G15_A1_Submission.zip` (correct).
- CSV headers byte-exact: `case_id,family,size_or_setting,input_file,parameters,seed` / `case_id,method,metric,value,unit,repeat` / `case_id,method,check,passed,details`.
- manifest: 11 rows, all `input_file` exist, seed blank in all rows. measurements: 264 rows, no duplicate (case,method,metric,repeat) keys, repeat blank for all 132 non-time rows, `1..5`+`median` for 132 time rows, units consistent. checks: 231 rows, `passed` = 231 x `true`, 0 empty `details`.
- outputs: 22 files `results/outputs/<case>_<method>.json`; traces: `A1_W06_{dfs,kahn}_trace.{json,csv}` and `A1_CHAL_LATE_090_RELAB_{dfs,kahn}_trace.{json,csv}`.
- Case IDs in `report/main.tex`, `table_results.tex`, slides, `numbers.tex` are all in the manifest (the only other `A1_*_` tokens are glob prefixes `A1_ACY_*`, `A1_CYC_*`, `A1_LATE_*`, `..._`).
- Hygiene: ZIP contains no `__pycache__`, `.pyc`, venv, `.aux/.log/.out/.nav/.snm/.toc`, `.DS_Store`. `code/graph_io.py` is byte-identical to the supplied `A1/support/graph_io.py`.
- Independent recipe re-derivation: ACY, CYC, LATE (chain `i->i+1`, `0<=i<V-4`, plus 3-cycle) and the challenge relabelling (`V-3..V-1 -> 0..2`, `i -> i+3`) match the saved JSON edge sets exactly for all V; W06 edges equal decisions D4.
- Derivation freeze: `sha256sum -c work/derivations_sha256.txt` all OK; freeze 17:18:32Z precedes first code file (17:20); header times in D01-D04 are wrong but disclosed in `M00_freeze_timestamp_erratum.md`.

## 2. Report checks
- Page count: References starts on PDF page 9 and Section 8 ends at the bottom of page 8, so Sections 1-8 = **8 pages** (limit 6-8; PASS but with zero slack). Pages 9 (references), 10-11 (Appendix A/B).
- Letter, `\documentclass[12pt,letterpaper]{article}`, `geometry margin=1in`, one column.
- Preamble diff vs template (`diff` of lines up to `\begin{document}`): only (a) `\usepackage{seqsplit}` added, (b) identity macros filled (G15, A1, title, names, rolls, `\MethodA`=Early-stopping DFS, `\MethodB`=Kahn elimination), (c) `\Guide` and `\Fill` removed, (d) `\Cmd` added and `\Path` redefined with `seqsplit`. Nothing else changed. Section/subsection order identical to template.
- Placeholders: `grep -nE 'Replace|\\Guide|\\Fill|GXX|AX|YYi-0000'` -> only line 3, a template comment `% Replace every guidance paragraph and placeholder...` (not rendered; see advisory A2).
- Informational (INTENTIONAL, not failures): 12 `% TODO-STUDENT-CONFIRM` comments and the visible sentences "Differences from the plan: to be stated by the student", "Student 1 to complete after personally hand-tracing ...", "Student 2 to complete ...", "Student to state personally what was traced, re-run, corrected or rejected" in Appendix A/B. Students must replace these.
- Identity block: Abdul Rehman 26I-7828, Umar Farooq 26I-7832, Group G15, Investigation A1 (verified in compiled text).

## 3. Number spot-check (report/slides vs results/)
| number in text | where found in results | verdict |
|---|---|---|
| 89 / 3 / 175 (challenge) | measurements: LATE_090 dfs edge_examinations 89; CHAL dfs 3; kahn total 175 | OK |
| 89 + 86 = 175 | CHAL kahn build 89, removal 86 | OK |
| V+3 = 93, 90+89+86 = 265 | state_init 90 + 3 / 90+89+86 | OK (arithmetic) |
| 231 checks | `verify.py` output, checks.csv rows 231, all true | OK |
| 40320, 1/4, 3/8, values 3..7, Kahn 11 | labelling_study_v08_summary.json | OK |
| 18.9 time ratio | original `table_timing.tex` 18.92 = 20040/1059 ns (saved medians) | OK (changes to ~17-19 on re-run; README states this) |
| Table 1 all 11 rows x 12 columns (e.g. ACY_270 537/270/270, 537/537/1074/270/1; CYC_* 30/90/270, 0 removal, peak queue 0; LATE_270 269/270/267, 269/266/535/267/1) | measurements.csv (table generated from it, `mismatches: 0`) | OK |
| W06 7/6/4 and 8/3/11/1/1 | measurements + traces | OK |
| E = 2V-3, V, V-1; Kahn 4V-6 -> 114/354/1074, 2V-5 -> 55/175/535 | measurements | OK |
| acyclic family has V-2 black reads | re-derived from recipe | OK |
| certificate edge 2->0 (challenge) | `A1_CHAL_LATE_090_RELAB_dfs.json` `certificate_edge [2,0]` | OK |
| depth 87 / 3 (LATE_090 / CHAL) | measurements | OK |
| "99/99", "all 99 counters" (report Sec.1, Sec.7.1; slide 6) | `prediction_vs_measured.csv` has **132** data rows (all `yes`), 99 appears nowhere in results | **MISMATCH** (see F1) |
| Table 2 ratios and prose "medians follow the read counts on acyclic and late-cycle inputs; on long cycle Kahn faster" | holds for the saved medians (LATE ratios 1.10/1.23/1.05); after a fresh run LATE_090 and LATE_270 flipped to 0.88/0.97 | OK for saved data, fragile on rerun (advisory A3) |

## 4. Ledger table
Legend: PASS / FAIL / N-A(reason). Evidence refers to section 0-3 above or to files read.

| ID | Verdict | Evidence |
|---|---|---|
| R-001 | PASS | data JSON `n`, distinct edges, no self-loops; `build_directed` validation passes in all runs |
| R-002 | PASS | `run_experiments.py` builds `adj` once per case via `build_directed`, same object passed to both methods |
| R-003 | PASS | `dfs_cycle.py` `for root in range(n)`; `kahn_cycle.py` seeds `for v in range(n)` |
| R-004 | PASS | recursive `visit`, colours WHITE/GREY/BLACK, grey on entry, black on completion |
| R-005 | PASS | `c == GREY` returns True; black branch ignored; W06 trace `2->1` black, `4->2` grey |
| R-006 | PASS | `return True` propagates through `visit` and root loop; CHAL reads 3 of 89 |
| R-007 | PASS | `edge_examinations += 1` before colour test; ACY reads = E (537) incl. V-2 black reads |
| R-008 | PASS | `vertices_entered`, `peak_recursion_depth` present (LATE_090: 90, 87) |
| R-009 | PASS | state init reported separately (`state_init_entries`), included in report cost model (Sec. 5: V+3 vs 265) |
| R-010 | PASS | `kahn_cycle.py` pass 1, ascending FIFO seeding, enqueue exactly when indegree hits 0 |
| R-011 | PASS | `indegree_build_edge_reads`, `removal_edge_reads`, `total_edge_reads` separate rows (CHAL 89/86/175) |
| R-012 | PASS | `vertices_removed`, `peak_queue_length` (definition after any enqueue, 0 if none) in code/README/report |
| R-013 | PASS | `has_cycle = vertices_removed < n` |
| R-014 | PASS | `cycle` row for both methods all 11 cases; check `agrees_with_other_method` 22/22 true |
| R-015 | PASS | stdlib only (imports listed; matplotlib only in `make_plots.py`); no library cycle/topological routine in algorithms; no enumeration. `verify_topological` used only by checker |
| R-016 | PASS | single `adj` object per case; report states identical adjacency |
| R-017 | PASS | `sys.setrecursionlimit(10000)` in `dfs_cycle.py`; Python 3.13.18 in README and `environment.json` |
| R-020 | PASS | 9 core cases, V=30/90/270 x 3 families, recipes re-derived and match |
| R-021 | PASS | ACY edge sets equal recipe (E=2V-3: 57/177/537) |
| R-022 | PASS | CYC edge sets equal `(i,(i+1) mod V)` |
| R-023 | PASS | LATE equals chain `0<=i<V-4` + 3-cycle on V-3..V-1; E=V-1 |
| R-024 | PASS | CHAL equals relabelled LATE_090 (`V-3..V-1 -> 0..2`, `i -> i+3`), n=90, E=89 |
| R-025 | PASS | A1_W06 V=6,E=8, cycle 2-3-4 plus acyclic branch {0,1,5} |
| R-026 | PASS | exactly the 11 fixed IDs in manifest |
| R-027 | PASS | JSON `{"directed":true,"n":V,"edges":[...]}`; seed blank |
| R-028 | PASS | all 11 input JSONs + `generate.py` + `generation_settings.json` in ZIP |
| R-029 | PASS | families acyclic_chain, one_long_cycle, late_small_cycle, worked_example, challenge_relabelled in manifest |
| R-030 | PASS | report Sec. 3/6/7.2 and manifest state W06 = worked example only, CHAL = separate challenge |
| R-040 | PASS | `work/derivations/D01,D02` frozen (sha256 OK, 17:18:32Z < code 17:20) with traces; report Sec. 3 table + 7/6/4, 8/3/11 predictions; traces saved |
| R-041 | PASS | report Sec. 4 grey-edge soundness/completeness/black argument |
| R-042 | PASS | report Sec. 4 Kahn invariant + `cycle iff removed<V` + termination |
| R-043 | PASS | report Sec. 5 table + derivation, early stop stated as input-dependent saving, not worst-case improvement |
| R-044 | PASS | Sec. 5 min 3 / max V-1 with labellings; verified by V=8 exhaustive study (3..7 all attained) |
| R-045 | PASS | Sec. 5 "Why constant edge reads still leave V initialisations" (93 vs 265) |
| R-046 | PASS | Sec. 3 predicts challenge DFS 3 / Kahn 175; Sec. 7.2 states Boolean unchanged (isomorphism) |
| R-047 | PASS | closed forms 2V-3, 4V-6, V, V-1, 2V-5 in Sec. 3; match all 9 core cases |
| R-048 | PASS | sha256 list OK; freeze precedes code; wrong header times disclosed in M00 erratum (advisory A4) |
| R-049 | PASS | Sec. 1 claim + conditions; Sec. 7.2 shows original claim false as stated; Sec. 8 limits |
| R-050 | PASS | reads vs time kept apart (Table 1 vs Table 2, "Reads and time are different quantities") |
| R-051 | PASS | cost model stated (one read or cell write = 1 unit) and includes state init/indegree pass |
| R-060 | PASS | edge work, state/outcome counters, verification (checks.csv) all present |
| R-061 | PASS | all 11 metric names/units present exactly as decided (`measurements.csv` units table) |
| R-062 | PASS | method labels only `dfs`, `kahn` in CSVs, outputs, checks |
| R-063 | PASS | `run_experiments.py` times only `fn(adj)`; load/validation/build/verification/writing outside |
| R-064 | PASS | 5 repeats + median for all 22 method-case pairs, unit `ns`, secondary role disclosed |
| R-065 | PASS | `cycle_matches_generator_structure` 22 true; `agrees_with_independent_reachability_decision` 22 true |
| R-066 | PASS | W06 and CHAL traces (json+csv) for dfs (colours/edges) and kahn (indegree/queue) |
| R-067 | PASS | `verify.py` imports only `graph_io`, `predictions`; witnesses (topological order, certificate cycle) checked |
| R-068 | PASS | 22 `results/outputs/<case>_<method>.json`, fields as README |
| R-069 | PASS | one row per observation, blank repeat for counters, `1..5`+`median` for time, no duplicates |
| R-070 | PASS | `results/plot_data/*.csv` for Fig.1, Fig.2, Table 2, predictions, labelling study |
| R-071 | PASS | README metric/unit/field table present |
| R-080 | PASS | `work/upload/CS5005_G15_A1_Report.pdf` and `..._Submission.zip` |
| R-081 | PASS | ZIP root = report code data results slides README.md, no wrapper folder |
| R-082 | PASS | `report/main.tex`, `table_results.tex`, `table_timing.tex`, `figures/*.pdf`; compiles from the extract with no external file (bibliography inline) |
| R-083 | PASS | generator, algorithms, runner, verifier, plotting, reproduce script, `CREDITS.md`; `graph_io.py` identical to supplied; no caches |
| R-084 | PASS | 11 inputs, manifest.csv, generation_settings.json |
| R-085 | PASS | measurements, outputs (22), traces (8 files), checks, plot_data |
| R-086 | PASS | `slides/presentation.pdf`, 8 pages; slides assign parts to both Abdul and Umar |
| R-087 | PASS | README: language/version, deps, commands (generate, run, verify, labelling, plots, report, slides), reproduce command, report-item map, member map identical in content to Appendix A (files, functions, sections). See advisory A1 |
| R-088 | PASS | headers byte-exact (section 1) |
| R-089 | PASS | passed true/false only; details non-empty; parameters use `;` (no unquoted commas); paths ZIP-relative |
| R-090 | PASS | all manifest inputs exist; every case ID in report/slides exists in CSVs |
| R-091 | PASS | `unzip -l | grep` for pycache/venv/aux/log/out/nav/snm/toc/pyc: empty |
| R-092 | PASS | full README sequence run in a fresh extract, exit 0 throughout, reproduce OK, report compiled twice |
| R-100 | PASS | template sections 1-8 in same order; 8 pages (zero slack, advisory A5) |
| R-101 | PASS | Letter 612x792, 12pt, margin=1in, `article` one column, no cover page |
| R-102 | PASS | G15, A1, names/rolls in published order |
| R-103 | PASS | `\MethodA` Early-stopping DFS, `\MethodB` Kahn elimination |
| R-104 | PASS | no rendered placeholders; only hit is comment line 3 (advisory A2) |
| R-105 | PASS | Tables 1-2, Figs 1-2 numbered, units in captions, case IDs and data files named; README maps table/figure -> cases -> files -> command (Table 2 caption itself has no command, covered by README) |
| R-106 | PASS | two passes, `-halt-on-error`, exit 0 |
| R-107 | PASS | refs: Sedgewick-Wayne 4.2, CLRS ch.22, Kahn 1962, supplied graph_io; no LLM cited as source; graph_io credited |
| R-108 | PASS | Appendix A has all 5 fields + joint actions for both students with file/function/section/case IDs; TODO-STUDENT-CONFIRM present (informational) |
| R-109 | PASS | Appendix B declares Claude assistance truthfully; student verification left explicit for students (informational) |
| R-110 | PASS | challenge (7.2), limitations (7.3), prediction-vs-measured (Table 1 `=pred` column, `prediction_vs_measured.csv`), direct answer in Sec. 1 and 8 |
| R-111 | PASS | references and appendices on pages 9-11, outside 8-page body |
| R-120 | **FAIL** | "99/99" / "all 99 counters" (report Sec. 1, Sec. 7.1, slide 6) not present in results; `prediction_vs_measured.csv` has 132 rows, all `yes`. Everything else spot-checked (>=25 numbers) is exact. See F1 |
| R-121 | **FAIL** (process, minor) | `work/STATUS.md` task table still shows T05-T14 `pending` (all done) and P5 log lacks later steps; `work/handoffs/` empty; `work/agents/*/` contain only `INSTRUCTIONS.md` (no LOG/OUTPUT) although decisions.md D7 says "work/agents/*/LOG.md says which". See F2 |
| R-122 | PASS (partial, as expected) | P0-P5 done with gates evidenced (derivation hashes, code, results, upload); P6 now running, P7-P9 pending by design |
| R-123 | PASS | this file `work/reviews/VERIFY_R1.md` written; CHECK_R1 not part of this task |
| R-124 | PASS | `work/reviews/S1_reviews_kahn.md` (14 lines) and `S2_reviews_dfs.md` (16 lines) exist; content not re-audited here |
| R-125 | N-A | `work/guide/` is empty: GUIDE phase P8 is explicitly pending and depends on this verification |
| R-126 | N-A | final Master reply, not yet produced (P9) |

Totals: 84 ledger items checked (R-001..R-017, R-020..R-030, R-040..R-051, R-060..R-071, R-080..R-092, R-100..R-111, R-120..R-126). **PASS 80 (incl. R-122 partial/expected), FAIL 2 (R-120, R-121), N-A 2 (R-125, R-126).**
(R-123 and R-124 counted PASS.)

## 5. FAIL list and exact fixes
**F1 (R-120, minor but a stated-number mismatch).** "99" is not in results. In `results/plot_data/prediction_vs_measured.csv` there are 132 comparisons (22 cycle + 22 state_init + 88 counters), all `yes`.
Fix: in `report/main.tex` Sec. 1 replace "all 99 counters of the 11 cases equal hand predictions" with "all 132 predicted values (cycle bits, counters and state sizes of the 11 cases x 2 methods) equal hand predictions"; in Sec. 7.1 replace "99/99" with "132/132"; in `code/slides_src/presentation.tex` line 73 replace "All 99 counters" with "All 132 predicted values". Then rebuild PDF/slides/ZIP (`work/build_package.sh`). Alternative: have `make_plots.py` print and save the count and cite that.
**F2 (R-121, process).** Update `work/STATUS.md` task table (T05-T14 done, T15 in progress) and log; add short `LOG.md` (or `OUTPUT.md`) per agent that did work, or edit decisions D7 so it does not cite non-existent LOG.md; fill or remove `work/handoffs/`. Does not affect the submission ZIP.

## 6. Advisories (not failures)
- A1: Appendix A/B and Sec. 3 cite `work/derivations/D01..`, `work/reviews/*` which are NOT in the ZIP (reviewers only see the ZIP). Consider copying the frozen derivations and cross-reviews into `results/` or `report/` or note "(kept outside the ZIP)". Optional.
- A2: `report/main.tex` line 3 comment contains the word "Replace" (template residue). Delete that comment line so a plain grep for placeholders is clean.
- A3: Re-running regenerates different timings; Sec. 7.1 prose ("medians follow reads on acyclic and late-cycle inputs") and the 18.9 ratio hold only for the saved run (README already warns). If students re-run, they must regenerate `table_timing.tex` and re-read that sentence, or soften it to "in the saved run".
- A4: D01-D04 headers show freeze times 17:20Z-17:35Z that are wrong; authoritative record is the sha256 list (17:18:32Z) and M00. Disclosed already; mention in viva.
- A5: Sections 1-8 occupy exactly 8 pages with page 8 ending near full; any edit by students (e.g. in-body text) or different TeX Live version could push to 9 pages. Keep edits in the appendices or trim before adding anything.
- A6: Student-only actions remain: complete Appendix A (actual work, personal checks) and B, delete `TODO-STUDENT-CONFIRM` comments and the visible "Student to ..." sentences, re-run README commands themselves, and hand-trace A1_W06.
