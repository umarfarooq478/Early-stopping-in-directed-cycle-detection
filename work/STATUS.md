# STATUS — CS5005 A1 G15 (Master: Prof. Orchestrator)
Last updated: 2026-12-01 (UTC)

## Phase gates
| Phase | State |
|---|---|
| P0 Setup | done — ledger (R-001..R-126), plan, decisions, trees, cards |
| P1 Predict | done — D01–D04 FROZEN (sha256 in work/derivations_sha256.txt, freeze time 17:18:32Z, see M00 erratum) |
| P2 Implement | done |
| P3 Experiment | done |
| P4 Write | done (report 8 pp for §1–8, slides 8 frames, README) |
| P5 Package | done (work/upload/*) |
| P6 Verify | pending |
| P7 Check | pending |
| P8 Guide | pending |
| P9 Handover | pending |

## Task table
| ID | title | owner | status | depends_on | outputs |
|---|---|---|---|---|---|
| T01 | Read sources, ledger, plan, decisions | Master | done | – | work/00_*, 01_*, decisions.md |
| T02 | Design A1_W06 | COLLAB | done | T01 | decisions.md D4 |
| T03 | Frozen DFS derivations | S1-DFS | done | T02 | D01, D03, D04§A,C |
| T04 | Frozen Kahn derivations | S2-KAHN | done | T02 | D02, D04§B,C |
| T05 | generate.py + data/ | COLLAB | done | T03,T04 | code/generate.py, data/ |
| T06 | dfs_cycle.py | S1-DFS | done | T03 | code/dfs_cycle.py |
| T07 | kahn_cycle.py | S2-KAHN | done | T04 | code/kahn_cycle.py |
| T08 | verify.py (independent) | S2-KAHN | done | T05 | code/verify.py, results/checks.csv |
| T09 | run_experiments.py + results | COLLAB | done | T05,T06,T07 | results/** |
| T10 | Cross-reviews | S1/S2 | done | T06,T07,T09 | work/reviews/S*_reviews_*.md |
| T11 | make_plots.py + figures | COLLAB | done | T09 | report/figures, results/plot_data |
| T12 | Report text + template | COLLAB/READY | done | T09,T11 | report/main.tex |
| T13 | Slides | COLLAB | done | T09 | slides/presentation.pdf |
| T14 | README + package | READY | done | T12,T13 | work/upload/* |
| T15 | VERIFY rounds | VERIFY | in_progress (R1 done, R2 pending) | T14 | work/reviews/VERIFY_R*.md |
| T16 | CHECK rounds | CHECK | in_progress (R1 done, R2 pending) | T14 | work/reviews/CHECK_R*.md |
| T17 | Student guide | GUIDE | pending | T15,T16 | work/guide/ |

## Log
- 2026-12-01: P0/P1 completed. TeX Live installed via apt (pdflatex available); matplotlib via pip.
- Honesty note: the Master executes S1/S2/COLLAB/READY work itself; CHECK, VERIFY and GUIDE are delegated to fresh sub-agents (decisions D7).
- 2026-12-01 P2/P3: code written (dfs_cycle, kahn_cycle, generate, run_experiments, verify, labelling_study, make_plots). All 231 checks pass; every counter equals the FROZEN predictions; V=8 exhaustive labelling study (40320 labellings) confirms min 3 / max 7 and P(max)=1/4. CHECK_R0 independent derivation (fresh agent, not shown mine) agrees with D01–D03 on every number.
- 2026-12-01 P4/P5: report (main.tex; §1–8 = 8 pages, Letter 12pt), slides (8 frames), README, ZIP + PDF built by work/build_package.sh. VERIFY_R1 and CHECK_R1 launched as independent sub-agents.
- 2026-12-01 P6/P7 round 1: VERIFY_R1 = 80 PASS / 2 FAIL (99→132 wording; STATUS table stale) ; CHECK_R1 = 1 blocker (student-only Appendix attestation, cannot be closed by AI) / 6 major / 11 minor. Fixes applied: 132 counter values, timing wording (sign only; Table 2 dropped, numbers in timing_ns.csv), Kahn−DFS = R+(E−ex) decomposition, black-edge lemma, analysis evidence shipped in results/analysis/, honest authorship wording, 3/7 and iff-condition, Appendix A banner. Package rebuilt; §1–8 = 8 pp.
- 2026-12-01 round 2: VERIFY_R2 81 PASS / 1 FAIL (R-121 agent logs: now added) / 2 N-A; CHECK_R2 no new major; only blocker B1 remains = students must attest Appendix A/B (cannot be closed by AI). Minor fixes applied (line-3 comment, 18.9 wording, work/ strings, README). Guide being written (P8).
