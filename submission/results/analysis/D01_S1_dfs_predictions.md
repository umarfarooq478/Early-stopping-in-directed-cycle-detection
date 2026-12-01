# D01 — DFS predictions (owner S1-DFS, Abdul Rehman's lead)  — Ledger: R-040,R-046,R-047,R-048
**STATUS: FROZEN 2026-12-01T17:20Z (UTC) — written BEFORE any file under submission/code/ existed. Never edit; explain mismatches in a separate note (work/derivations/M*.md).**

Counter rules: edge_examinations = +1 per adjacency entry read (before looking at the colour). vertices_entered = first entries. peak_recursion_depth = max live dfs frames (root = 1). Roots ascending, neighbours ascending, stop everything at first grey target.

## 1. A1_W06 (V=6, E=8). adj: 0:[1,2,5] 1:[5] 2:[1,3] 3:[4] 4:[2] 5:[]
| # | action | read entry | target colour | edge type | frames | colours after |
|---|---|---|---|---|---|---|
| – | enter 0 | | | | 1 | 0=G |
| 1 | read 0→1 | 0→1 | white | tree | | |
| – | enter 1 | | | | 2 | 1=G |
| 2 | read 1→5 | 1→5 | white | tree | | |
| – | enter 5; no entries; 5 black; return | | | | 3 | 5=B |
| – | 1 has no more entries → black | | | | | 1=B |
| 3 | read 0→2 | 0→2 | white | tree | | |
| – | enter 2 | | | | 2 | 2=G |
| 4 | read 2→1 | 2→1 | **black** | cross — NOT a certificate | | |
| 5 | read 2→3 | 2→3 | white | tree | | |
| – | enter 3 | | | | 3 | 3=G |
| 6 | read 3→4 | 3→4 | white | tree | | |
| – | enter 4 | | | | 4 | 4=G |
| 7 | read 4→2 | 4→2 | **grey** | back edge → CERTIFICATE, stop all | | |
Entry 0→5 is never read.
**Prediction W06/dfs:** cycle=1, edge_examinations=**7** (of E=8), vertices_entered=**6**, peak_recursion_depth=**4**, state_init_entries=6.
Colours at stop: 0 G, 1 B, 2 G, 3 G, 4 G, 5 B. Edge types: tree 0→1,1→5,0→2,2→3,3→4; cross(black) 2→1; back(grey) 4→2.

## 2. Family closed forms (V = number of vertices)
**Acyclic chain (A1_ACY_V)**, E=2V−3. adj[i]=[i+1,i+2]. Root 0 recurses along i→i+1 to V−1; every entry is read exactly once (no grey target exists in a DAG), so DFS reads **all E**: V−1 tree edges and V−2 black edges (the i→i+2 reads after the subtree of i+1 finished). Outer-loop roots 1..V−1 are already black (colour test only).
 edge_examinations = 2V−3 ; vertices_entered = V ; peak_recursion_depth = V ; cycle=0.
 V=30: 57/30/30 ; V=90: 177/90/90 ; V=270: 537/270/270.
**One long cycle (A1_CYC_V)**, E=V. Root 0 descends 0→1→…→V−1 (V−1 white reads); vertex V−1 reads the entry to 0 which is grey → stop. 
 edge_examinations = V ; vertices_entered = V ; peak_recursion_depth = V ; cycle=1.
 V=30: 30/30/30 ; V=90: 90/90/90 ; V=270: 270/270/270.
**Late small cycle (A1_LATE_V)**, E=V−1. Root 0 walks the chain 0..V−4 (V−4 reads, V−3 vertices, depth V−3) without a certificate and all become black; roots 1..V−4 are black. Root V−3 reads V−3→V−2 (white), V−2→V−1 (white), V−1→V−3 (grey) → stop: 3 reads.
 edge_examinations = (V−4)+3 = V−1 = E (no saving: the cycle is *late*) ; vertices_entered = V ; peak_recursion_depth = V−3 ; cycle=1.
 V=30: 29/30/27 ; V=90: 89/90/87 ; V=270: 269/270/267.
State initialisation (colour array) = V entries in every case: 30, 90, 270.

## 3. Challenge A1_CHAL_LATE_090_RELAB (V=90, E=89)
Edges after relabelling: 0→1, 1→2, 2→0 and chain 3→4,…,88→89. Root 0: 0→1 (white), 1→2 (white), 2→0 (grey) → stop.
 **Prediction:** dfs edge_examinations = **3**, vertices_entered = **3**, peak_recursion_depth = **3**, cycle=1, state_init_entries = 90 (still V).
 Compared with A1_LATE_090 (89 reads): reads drop 89 → 3, i.e. by 86, purely from labelling; E, V unchanged; the Boolean is unchanged because relabelling is a graph isomorphism and cycle existence is isomorphism-invariant.
