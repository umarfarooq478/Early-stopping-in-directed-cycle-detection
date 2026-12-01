# Master plan — A1 G15 (created 2026-12-01)
Question: When does early-stopping DFS reduce cycle-detection work compared with indegree elimination, after preprocessing is included?
Working claim (to be tested, not assumed): DFS edge reads ≤ E ≤ Kahn indegree-build reads ≤ Kahn total, so DFS never reads more entries than Kahn; it reads strictly fewer than Kahn's total on every family; but it is *strictly below E* only when the first cycle certificate is found before all edges are read, which depends on root/neighbour order (labelling), not on V. State initialisation Θ(V) is paid by both; worst-case both Θ(V+E).

Pipeline: P0 setup → P1 predict (FROZEN derivations D01–D04) → P2 implement → P3 experiment → P4 write → P5 package → P6 VERIFY → P7 CHECK (independent re-derivation) → P8 GUIDE → P9 handover.
Order of work: derivations are written and frozen (timestamp + sha256 recorded in STATUS) BEFORE code/ is created.
