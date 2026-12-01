# VERIFY_R2 - submission verification, round 2
Date 2026-12-01. Subject: `work/upload/CS5005_G15_A1_Submission.zip` (+ `CS5005_G15_A1_Report.pdf`). ZIP extracted into a fresh `mktemp -d` outside the repo (a second pristine copy kept for diffs); every README command run in order. No project file modified except this file and CHECK_R2.md.

## 0. Run log (fresh extract; 81 zip entries incl. dirs)
| step | result |
|---|---|
| generate | `wrote 11 inputs ...` exit 0; `diff -r data` vs ZIP empty |
| run_experiments | `wrote 264 measurement rows, 22 outputs` exit 0 |
| verify | `231 checks, 0 failed` exit 0 |
| labelling_study | exit 0; 40320 labellings, values 3..7, 0.25 / 0.375, Kahn total {11: 40320} |
| reproduce_result A1_CHAL_LATE_090_RELAB | 12 lines, all `OK` (dfs 3; kahn 89+86=175) |
| make_plots | `plots + plot data written; mismatches: 0` |
| report x2 | `pdflatex -halt-on-error` exit 0 / 0; 12 pp Letter; no undefined refs; one Overfull hbox (25 pt, lines 165-166, table row) |
| slides | exit 0; 8 pp (shipped PDF also 8 pp) |
| counter diff | measurements.csv rows with metric != time_ns: 132 vs 132, identical (True). `outputs/*.json` non-time fields identical. Only time_ns / timing_ns.csv differ (expected) |
| shipped Report.pdf vs recompiled | `pdftotext` diff empty (report no longer contains timing tables; the 18.9 / ratio text is prose from the saved run) |

## 1. Structure and hygiene
- ZIP root: `README.md code data report results slides`, no wrapper folder. Names `CS5005_G15_A1_Report.pdf`, `CS5005_G15_A1_Submission.zip`.
- CSV headers byte-exact: `case_id,family,size_or_setting,input_file,parameters,seed` / `case_id,method,metric,value,unit,repeat` / `case_id,method,check,passed,details`.
- 22 files in `results/outputs/`, 8 trace files (W06 and CHAL x dfs/kahn x json/csv), `results/plot_data/` 5 csv.
- No `__pycache__`, `.pyc`, `.aux .log .out .nav .snm .toc`, `.DS_Store`, venv in the ZIP; `report/` holds only main.tex, table_results.tex, figures/; `code/slides_src/` only numbers.tex, presentation.tex.
- `results/analysis/` has D01-D04, M00, CHECK_R0, S1/S2 reviews, `derivations_sha256.txt`; `cd results/analysis && sha256sum -c derivations_sha256.txt` -> D01-D04 all OK (bare filenames work).
- Page count: Sections 1-8 = pp.1-8 (Section 8 ends on p.8 with 4 blank lines of slack); References start p.9; Appendix A p.10-11, B p.12. PASS (6-8).
- Placeholders: `grep -nE 'Replace|\\Guide|\\Fill|GXX|AX|YYi-0000' report/main.tex` -> only line 3 `% Replace every guidance paragraph and placeholder...` (comment, not rendered). Minor: delete it.
- Preamble vs template: only `\usepackage{seqsplit}`, identity macros filled, `\Guide`/`\Fill` removed, `\Cmd` added, `\Path` redefined (seqsplit). Unchanged otherwise.
- Remaining `work/` strings inside the ZIP: `code/verify.py:168` (and thus all 22 `counters_match_frozen_hand_prediction` details in `results/checks.csv`: "(work/derivations)"), `code/predictions.py:1`, `code/generate.py:38` ("work/decisions.md D4"), D01 and M00 text. Not in the ZIP: see CHECK_R2 m-new-1.
- Searches: no `Table 2`, `tab:time`, "99" as a count anywhere in report/slides/README/code (digits 99 occur only inside the 270-vertex data files). Report cites `results/analysis/...` ZIP-relative paths.

## 2. Statement correctness
- Kahn_total - DFS_ex = R + (E - ex): Kahn total = E + R, so difference = (E - ex) + R. Correct; checked W06 (11-7 = 3+1) and challenge (175-3 = 86+86).
- Black-vertex lemma (Sec. 4): "before any report, every vertex reachable from a finished v is black (a path from v to a grey g contains an entry scanned while g was grey)" - correct (the predecessor w of g on the path either scans w->g while g grey = report, or g would be white then and entered below w).
- 3/7 = 17280/40320: `labelling_study_v08.csv` row `3,17280,0.4286`; correct. 1/4 (10080/40320) correct; 3/8 vertex-0-on-cycle correct.
- Iff for minimum: reads = 3+(V-4-k*) with k* first path position having ID < min cycle ID; = 3 iff k* absent or k* is the sink p_{V-4} (zero remaining entries), i.e. iff no non-sink path vertex has an ID below the smallest cycle ID. Report text matches. Correct.
- 18.9 = 20040/1059 = 18.92 (`timing_ns.csv`, CHAL kahn median 20040, dfs 1059). Correct. Unit model 265/93 = 2.85 -> "2.9". Correct. Sentence order is slightly ambiguous (see CHECK_R2).
- Time claims: Kahn/DFS median ratios ACY 1.22/1.32/1.01, LATE 1.10/1.23/1.05 (report: 1.01-1.32, sign only, repeat ranges overlap at V=270); CYC 0.75/0.52/0.37 (report 0.37-0.75). All match. No claim that time follows reads remains.
- 132 counter values: `prediction_vs_measured.csv` 132 data rows. Report Sec. 1/7.1 and slide 6 say 132.

## 3. Ledger (R-001..R-017, R-020..R-030, R-040..R-051, R-060..R-071, R-080..R-092, R-100..R-111, R-120..R-126 = 84 items)
All R1 PASS items re-verified by the full re-run and re-diff above and remain PASS (R-001..R-111; changes: R-087 README still maps all items; R-105 Tables/Figs now Table 1 + Figs 1-2 only, no Table 2; R-104 still only line-3 comment; R-100 8 pp).
- R-120 (numbers in text match results): now PASS (99 -> 132; 18.9, 3/7, 17280, 2.9 checked).
- R-121 (process records): **FAIL (minor, process only)**: `work/decisions.md` D7 still says "work/agents/*/LOG.md says which" but `work/agents/*/` hold only INSTRUCTIONS.md; `work/handoffs/` empty; STATUS phase table shows P6-P9 `pending` while task table says T15/T16 in progress. No effect on the ZIP.
- R-122 PASS (P0-P5 done with evidence; P6/P7 in progress), R-123 PASS (this file), R-124 PASS (S1/S2 reviews exist and now ship in results/analysis), R-125 N-A (guide pending by design), R-126 N-A (final Master reply).

**Totals: PASS 81, FAIL 1 (R-121), N-A 2 (R-125, R-126).** (R-122 counted PASS as in R1.)

## 4. FAIL list
- R-121 (process): fix decisions.md D7 sentence or add one-line LOG.md per agent; update STATUS P6/P7 to in_progress/done. Does not affect submission.
No new FAIL in the submission itself.
