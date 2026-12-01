# Decisions (binding for all agents)  — created 2026-12-01 before any code

## D1 Fixed naming (R-026,R-029,R-062)
- Core cases: A1_ACY_030|090|270, A1_CYC_030|090|270, A1_LATE_030|090|270
- Worked example: A1_W06  (roles: worked example only; it is NOT the challenge)
- Challenge: A1_CHAL_LATE_090_RELAB (separate input; relabelled A1_LATE_090)
- Methods: `dfs`, `kahn`
- Families: acyclic_chain, one_long_cycle, late_small_cycle, worked_example, challenge_relabelled
- Metrics (name → unit): cycle→bool; edge_examinations→edges; vertices_entered→vertices; peak_recursion_depth→frames;
  indegree_build_edge_reads→edges; removal_edge_reads→edges; total_edge_reads→edges; vertices_removed→vertices;
  peak_queue_length→vertices; state_init_entries→entries; time_ns→ns (repeat 1..5 and `median`).
- Seeds and deterministic repeats are blank.

## D2 Counter placement (R-007..R-012)
- DFS: `edge_examinations` += 1 immediately on reading each adj[u][k] entry, BEFORE inspecting colour. `vertices_entered` += 1 when a vertex turns grey.
  `peak_recursion_depth` = max number of simultaneously active dfs_visit frames (root frame = 1). Outer loop `for root in range(V)` tests colour only (no edge read). Early exit returns up through all frames and the outer loop.
- DFS `state_init_entries` = V (colour array). Kahn `state_init_entries` = V (indegree array). Kahn also has an additional FIFO but it is empty at start (not counted).
- Kahn: `indegree_build_edge_reads` = E (each outgoing entry scanned once, pass 1). `removal_edge_reads` += 1 per outgoing entry of a dequeued vertex.
  `peak_queue_length` = max len(queue) observed right after any enqueue (including the initial seeding); 0 if never enqueued.
  FIFO = collections.deque (stdlib). A neighbour is enqueued at the moment its indegree decrements to 0.
- cycle: DFS = found grey edge; Kahn = removed < V.

## D3 Measurement boundary (R-063,R-064)
- Excluded from counters AND timing: JSON load, validation, build_directed, verification, result writing, trace construction.
- Timed region = one call of the algorithm function with trace=None (includes colour/indegree array allocation and fill).
- Counters are obtained from the same function (stats dict is part of it; trace=None in measured runs). Counter increments are inside the loops, so timed runs include counter overhead — disclosed in report/README. Timing: 5 fresh complete runs per method × case using time.perf_counter_ns; five values + median saved. Timing is reported as a SECONDARY observation: tiny inputs, interpreted runtime, machine noise; no universal timing claims.
- sys.setrecursionlimit(max(10000, 4*V+100)) set in dfs_cycle.py at import with constant 10000 (largest V=270 needs ≤ ~275 frames).

## D4 Six-vertex worked example A1_W06 (COLLAB design; R-025)
Edges (sorted): 0→1, 0→2, 0→5, 1→5, 2→1, 2→3, 3→4, 4→2.  V=6, E=8.
- Acyclic branch: 0→1, 0→5, 1→5 (transitive triangle {0,1,5}; 5 is a sink).
- Directed cycle: 2→3→4→2. The cycle is entered via 0→2 and also has an exit edge 2→1 into the acyclic branch.
Rationale (designed to exercise every rule):
 (a) DFS from root 0 first fully explores and finishes the acyclic branch (1, then 5), so
 (b) the later edge 2→1 hits a BLACK vertex and is correctly NOT a certificate (black ≠ cycle),
 (c) DFS stops at the grey edge 4→2 and never reads the remaining entry 0→5 (a visible early-stop saving: 7 of 8 entries),
 (d) Kahn dequeues only vertex 0, then stalls with empty queue: vertices 1, 5 (downstream of the cycle through 2→1) and 2,3,4 never reach indegree 0, so removed=1<6 — shows that Kahn's “removed<V” is about the cycle blocking everything reachable from it, and that Kahn cannot stop early (it must pay the full E-read indegree pass first).
Both traces are therefore non-trivial. FROZEN predictions: work/derivations/D01_*.md and D02_*.md.

## D5 Tooling
- Python 3.13 here (README states ≥3.10). Algorithms: stdlib only. matplotlib ONLY in code/make_plots.py (listed dependency; pinned version recorded in README).
- Slides: Beamer unavailable? → pdflatex now installed (texlive); slides built with Beamer from slides source stored in code/slides_src/ ... (see decisions D6).
- Report compiled with pdflatex (TeX Live from apt, Ubuntu noble).
- Bibliography: hand-written `thebibliography` inside main.tex (template default), no BibTeX step needed; report/refs.bib also shipped for completeness only if used (decided: NOT used; single-file bibliography).

## D6 Slides route
Beamer (`slides/presentation.tex` kept under `code/slides_src/presentation.tex` so slides/ holds only presentation.pdf per SR; README gives the compile command). Numbers on slides are read from results via script-generated macro file `code/slides_src/numbers.tex` (written by make_plots.py) to avoid hand-copied numbers.

## D7 Roles actually used in this build
The Master executed S1/S2/COLLAB/READY work directly in one session (tight coupling, tiny code base) and delegated the independent adversarial roles (CHECK, VERIFY) and the long-form GUIDE to fresh sub-agents. work/agents/*/LOG.md says which. This must be reflected truthfully in Appendix B: all code/text was produced by Claude (GenAI) and the students must personally re-verify.

## D8 Late-cycle labelling analysis conventions (R-044)
"Labelling" = any bijection of IDs onto the fixed structure (chain of V-3 vertices p_0→…→p_{V-4}, disjoint 3-cycle). Roots ascending by ID, neighbours ascending by ID (one out-neighbour each, so neighbour order is moot).
