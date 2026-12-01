# D02 — Kahn predictions (owner S2-KAHN, Umar Farooq's lead)  — Ledger: R-040,R-046,R-047,R-048
**STATUS: FROZEN 2026-12-01T17:24Z (UTC) — written BEFORE any file under submission/code/ existed. Never edit.**

Counter rules: indegree_build_edge_reads = E (pass 1, one per outgoing entry). removal_edge_reads = Σ outdeg over dequeued vertices. total = sum. peak_queue_length = max FIFO length observed after any enqueue (0 if nothing ever enqueued). Neighbour enqueued exactly when its indegree reaches 0. cycle = removed < V.

## 1. A1_W06 (adj 0:[1,2,5] 1:[5] 2:[1,3] 3:[4] 4:[2] 5:[])
Pass 1 reads 8 entries → indegree: 0:0, 1:2 (from 0,2), 2:2 (from 0,4), 3:1 (from 2), 4:1 (from 3), 5:2 (from 0,1). Sum=8=E ✓.
Queue seeded ascending with zero-indegree vertices: [0]; peak_queue_length=1.
| step | dequeue | entries read | decrements | enqueued | queue after |
|---|---|---|---|---|---|
| 1 | 0 | 0→1,0→2,0→5 (3 reads) | in(1)=1, in(2)=1, in(5)=1 | none (none hit 0) | [] |
Queue empty → stop. removed=1 < 6 → **cycle=1**. Vertices 1,5 are blocked by the edge 2→1 coming from the cycle vertex 2; 2,3,4 form the cycle (each waits on another).
**Prediction W06/kahn:** indegree_build_edge_reads=**8**, removal_edge_reads=**3**, total_edge_reads=**11**, vertices_removed=**1**, peak_queue_length=**1**, cycle=1, state_init_entries=6.
(DFS 7 vs Kahn 11 on edge reads; DFS also never read 0→5.)

## 2. Family closed forms
**ACY_V**, E=2V−3. indegree: 0→0, 1→1, i≥2→2. Queue [0]; removing i makes i+1 or i+2 reach 0 one at a time (0 frees 1; 1 frees 2; i frees i+1 …); at most one vertex waits in the queue.
 build=2V−3 ; removal=2V−3 (every vertex removed, all entries read) ; total=4V−6 ; removed=V ; peak_queue=1 ; cycle=0.
 V=30: 57/57/114 ; V=90: 177/177/354 ; V=270: 537/537/1074.
**CYC_V**, E=V. Every indegree is 1, no zero-indegree vertex, queue never filled.
 build=V ; removal=0 ; total=V ; removed=0 ; peak_queue=0 ; cycle=1.
 V=30: 30/0/30 ; V=90: 90/0/90 ; V=270: 270/0/270.
**LATE_V**, E=V−1. indegree 0 only for vertex 0; chain vertices 1..V−4 have 1; cycle vertices have 1 each. Queue [0]; removal peels the chain one vertex per step; V−4 removals read one entry each, the last chain vertex V−4 has no entries; cycle vertices never reach 0.
 build=V−1 ; removal=V−4 ; total=2V−5 ; removed=V−3 ; peak_queue=1 ; cycle=1.
 V=30: 29/26/55, removed 27 ; V=90: 89/86/175, removed 87 ; V=270: 269/266/535, removed 267.
State initialisation (indegree array) = V entries in every case.

## 3. Challenge A1_CHAL_LATE_090_RELAB
Relabelled graph: cycle 0,1,2 (each indegree 1), chain 3→4→…→89 with vertex 3 the only source. Queue [3]. Removal peels 3..89.
 **Prediction:** build=89, removal=86, total=**175**, removed=87, peak_queue=1, cycle=1 — **identical to A1_LATE_090**.
 Reason: Kahn's counts depend only on E and on Σ outdeg over the removable set (= vertices with no cycle among their ancestors), both invariant under relabelling; only the initial queue content changes (vertex 3 instead of vertex 0). Relabelling cannot change Kahn's edge reads, so the DFS/Kahn gap changes from 89 vs 175 to 3 vs 175.
