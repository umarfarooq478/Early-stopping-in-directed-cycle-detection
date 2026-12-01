# S1 (Abdul Rehman's role) reviews Kahn code and outputs — 2026-12-01
**Honesty note:** this review was drafted by the Master/AI in S1's role. Abdul Rehman must redo it personally (TODO-STUDENT-CONFIRM) — see Appendix A.
Reviewed: `code/kahn_cycle.py`, `results/outputs/*_kahn.json`, `results/traces/A1_W06_kahn_trace.*`, supplied `code/graph_io.py` (`build_directed`, `verify_topological`).
| item | evidence | verdict |
|---|---|---|
| Pass 1 counts one read per outgoing entry | `indegree_build_edge_reads` += 1 inside inner loop; equals E for all 11 cases (checks.csv `counter_identities`) | PASS |
| FIFO seeded ascending | `for v in range(n): if indeg[v]==0: queue.append(v)` | PASS |
| Enqueue exactly at indegree→0 | `indeg[v] -= 1; if indeg[v]==0: append` — a vertex's indegree can reach 0 only once | PASS |
| removal reads | +1 per entry of a dequeued vertex; equals Σ outdeg(removed) (checked independently) | PASS |
| cycle = removed < V | last lines; confirmed vs independent reachability on 11 cases | PASS |
| peak_queue_length rule | measured after each enqueue incl. seeding (decisions D2); CYC → 0 | PASS (definition documented) |
| W06 trace vs frozen D02 | build 8, removal 3, total 11, removed 1, peak 1 | PASS |
| Supplied code | `build_directed` rejects self-loops/duplicates/out-of-range, sorts neighbours; `verify_topological` checks permutation + all edges forward. No cycle code supplied. Neither alters counters. | PASS |
Observation: Kahn has no early exit — the E-sized pass runs even when no vertex is removable (CYC). Not a bug; it is the point of the comparison.
