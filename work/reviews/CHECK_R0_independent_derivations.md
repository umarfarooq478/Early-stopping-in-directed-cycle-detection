# CHECK R0 - independent hand derivations (G15 / A1)

Sources used: GRAPH_SPEC.md and the A1 brief only. Nothing was executed except trivial arithmetic.
Notation: ex = edge_examinations (DFS); ent = vertices_entered; dep = peak_recursion_depth.
Kahn: B = indegree_build_edge_reads (= E), R = removal_edge_reads, T = B+R, rem = vertices_removed, pq = peak_queue_length.

## 1. A1_W06 (V=6, E=8)
Edges: 0->1, 0->2, 0->5, 1->5, 2->1, 2->3, 3->4, 4->2.
Adjacency (ascending): 0:[1,2,5]  1:[5]  2:[1,3]  3:[4]  4:[2]  5:[].
Cycle: 2->3->4->2. Acyclic branch: 0->1->5, 0->5.

### DFS trace (roots ascending; stop at first grey target)
| step | action | frame stack after (depth) | colours after (W/G/B) | ex | ent | dep so far |
|---|---|---|---|---|---|---|
| 1 | root 0 entered, 0 -> grey | [0] (1) | 0:G | 0 | 1 | 1 |
| 2 | read 0->1 (1 white) -> enter 1 | [0,1] (2) | 0,1:G | 1 | 2 | 2 |
| 3 | read 1->5 (5 white) -> enter 5 | [0,1,5] (3) | 0,1,5:G | 2 | 3 | 3 |
| 4 | 5 has no out-edges; 5 -> black, return | [0,1] | 5:B | 2 | 3 | 3 |
| 5 | 1 has no more entries; 1 -> black, return | [0] | 1:B | 2 | 3 | 3 |
| 6 | read 0->2 (2 white) -> enter 2 | [0,2] (2) | 0,2:G | 3 | 4 | 3 |
| 7 | read 2->1 (1 BLACK): no certificate | [0,2] | | 4 | 4 | 3 |
| 8 | read 2->3 (3 white) -> enter 3 | [0,2,3] (3) | 0,2,3:G | 5 | 5 | 3 |
| 9 | read 3->4 (4 white) -> enter 4 | [0,2,3,4] (4) | 0,2,3,4:G | 6 | 6 | 4 |
| 10 | read 4->2 (2 GREY) -> CERTIFICATE, stop everything | | | 7 | 6 | 4 |

DFS: cycle=true, ex=7, ent=6, dep=4. Unread: only 0->5. (7 < E=8.)

### Kahn trace
Indegrees: 0:0, 1:2 (from 0,2), 2:2 (from 0,4), 3:1, 4:1, 5:2 (from 0,1). Build reads B=8.
| step | action | indeg [0..5] | queue | removal reads | removed | pq |
|---|---|---|---|---|---|---|
| 0 | after build; seed zero-indeg ascending: enqueue 0 | [0,2,2,1,1,2] | [0] | 0 | 0 | 1 |
| 1 | dequeue 0 (outdeg 3): read 0->1 (1->1), 0->2 (2->1), 0->5 (5->1); none reaches 0 | [-,1,1,1,1,1] | [] | 3 | 1 | 1 |
| 2 | queue empty, stop | | [] | 3 | 1 | 1 |

Kahn: B=8, R=3, T=11, rem=1 (<6 so cycle=true), pq=1. Comparison: DFS 7 < E 8 < Kahn 11.

## 2. Closed forms

### Family 1 acyclic (E=2V-3)
Each vertex i<=V-3 has adjacency [i+1,i+2]; V-2 has [V-1]; V-1 has [].
DFS from root 0 descends 0->1->...->V-1 (i+1 is white), and on return i->i+2 is already black (counts as an examination, not a cert). Every vertex reads all its out-edges once, later roots are black and read nothing.
- DFS: cycle=false, ex=2V-3 (=E), ent=V, dep=V.
- Kahn: indeg(0)=0, indeg(1)=1, indeg(i>=2)=2. Removing i frees exactly i+1 each time so the queue never exceeds 1. B=2V-3, R=2V-3 (all vertices removed, sum outdeg = E), T=4V-6, rem=V, pq=1, cycle=false.

### Family 2 long cycle (E=V)
- DFS: path 0->1->...->V-1 then V-1->0 is grey at the V-th examination. cycle=true, ex=V, ent=V, dep=V.
- Kahn: all indegrees 1, no zero-indegree seed, nothing enqueued. B=V, R=0, T=V, rem=0, pq=0, cycle=true.

### Family 3 late cycle (E=V-1; path 0..V-4 has V-3 vertices and V-4 edges; cycle V-3,V-2,V-1)
DFS: root 0 walks the path (V-4 reads, 0 reads at sink V-4; ent V-3; depth V-3). Roots 1..V-4 are black. Root V-3 enters (3 frames), reads (V-3,V-2),(V-2,V-1),(V-1,V-3 grey) = 3 reads. Peak depth = max(V-3,3)=V-3 for V>=6.
- DFS: cycle=true, ex=V-1 (=E, every edge read), ent=V, dep=V-3.
- Kahn: indeg(0)=0, all others 1. Seed [0], path peeled one by one, pq=1. Cycle vertices never reach 0. B=V-1, R=V-4 (sum outdeg of the V-3 path vertices), T=2V-5, rem=V-3, pq=1, cycle=true.

### Numeric table
| family | V | DFS cycle | ex | ent | dep | Kahn cycle | B | R | T | rem | pq |
|---|---|---|---|---|---|---|---|---|---|---|---|
| acyclic | 30 | false | 57 | 30 | 30 | false | 57 | 57 | 114 | 30 | 1 |
| acyclic | 90 | false | 177 | 90 | 90 | false | 177 | 177 | 354 | 90 | 1 |
| acyclic | 270 | false | 537 | 270 | 270 | false | 537 | 537 | 1074 | 270 | 1 |
| long cycle | 30 | true | 30 | 30 | 30 | true | 30 | 0 | 30 | 0 | 0 |
| long cycle | 90 | true | 90 | 90 | 90 | true | 90 | 0 | 90 | 0 | 0 |
| long cycle | 270 | true | 270 | 270 | 270 | true | 270 | 0 | 270 | 0 | 0 |
| late cycle | 30 | true | 29 | 30 | 27 | true | 29 | 26 | 55 | 27 | 1 |
| late cycle | 90 | true | 89 | 90 | 87 | true | 89 | 86 | 175 | 87 | 1 |
| late cycle | 270 | true | 269 | 270 | 267 | true | 269 | 266 | 535 | 267 | 1 |

## 3. Challenge (V=90, cycle relabelled to 0,1,2; chain vertex i -> i+3)
Edges: 0->1, 1->2, 2->0 (from V-3->V-2, V-2->V-1, V-1->V-3), and 3->4,...,88->89 (chain; V-4=86 edges). E=89 unchanged.
- DFS: root 0 enters 0,1,2 then 2->0 is grey on the 3rd read. cycle=true, ex=3, ent=3, dep=3. (Was 89/90/87.) Chain never touched.
- Kahn: identical counters to the unrelabelled case (label-independent): cycle=true, B=89, R=86, T=175, rem=87, pq=1 (sole seed is vertex 3, chain peeled 3..89).
- Why the answer is unchanged: cycle existence is invariant under vertex renaming; Kahn's reads depend only on degree structure, DFS's on which component the ascending root order meets first.

## 4. Late cycle: min and max DFS edge reads over all labellings
Structure: directed path P of m=V-3 vertices (m-1=V-4 edges, source head h, sink t) plus a disjoint directed 3-cycle C. Every vertex has out-degree <=1, so adjacency order is irrelevant; only the root order (labels) matters.

Facts: (a) each vertex entered reads each out-edge exactly once, so reads = number of entered non-sink vertices. (b) The first time a cycle vertex is chosen as a root (or the cycle is entered, only possible as root since components are disjoint), exactly 3 reads happen (two forward, third closes on the grey root) and DFS stops, whatever the entry point on C. Let c = smallest cycle label. Roots with labels <c are path vertices. The set S of entered path vertices before that is the union of suffixes from those roots, i.e. the suffix of P starting at the earliest (closest to h) path vertex with label < c; if none, S is empty.
Reads = |S| - [t in S] + 3 = (|S|-1)+3 if S nonempty (suffix closed, so t in S), or 3 if S empty. So reads = 3 + max(|S|-1, 0).
- MIN = 3 for every V. Attained iff no non-sink path vertex has a label smaller than the smallest cycle label (S empty or S={t}). Canonical attaining labelling: 3-cycle gets 0,1,2 (the challenge). Also cycle {0,..} with sink t=any smaller label e.g. t=0, cycle includes 1.
- MAX = V-1 = E (all edges read, an upper bound since no edge is read twice). Attained iff the path head h has a label smaller than the smallest cycle label (then S = whole path, V-4 reads, +3). Canonical: the given labelling (path 0..V-4, cycle V-3..V-1), or any with h=0.
- Reads take every value 3..V-1 in between (suffix length s gives s+2 for s>=... all values reachable by choosing which path position is the first with label<c).
Values: V=30: min 3 / max 29; V=90: 3 / 89; V=270: 3 / 269.
Kahn is labelling independent here: B=V-1, R=V-4, T=2V-5, pq=1 for every labelling (seed is only h, order irrelevant).

## 5. When are DFS edge reads <= Kahn's?
- DFS never reads an edge twice (each vertex entered once reads each out-edge once), so DFS ex <= E for every graph, every labelling.
- Kahn always does the full indegree pass: T = E + R >= E, with R = sum of outdegrees of removed vertices >= 0. So DFS ex <= E <= Kahn T ALWAYS (in this edge-read metric), for all inputs and labellings; not only when the cycle is found early.
- Equality iff DFS reads all E edges AND R=0 (Kahn removes nothing with out-edges, i.e. no zero-indegree vertex has out-edges). Example: long cycle (ex=E=V=T). Acyclic with E>0: ex=E, T=2E (strict). Late cycle standard labelling: V-1 vs 2V-5 (strict for V>4).
- "Early stopping reduces work" is a different, finer statement: DFS reads strictly fewer than E exactly when the first grey edge is hit before all edges are read (e.g. W06: 7<8; challenge: 3 vs 89). Against its own bound E, DFS saves nothing on acyclic inputs or when the certificate is the last edge read (long cycle, late cycle with head label < cycle labels).
- Caveat: this compares edge reads only. Both methods need Theta(V) state init (colours / indegree array + queue); DFS's early stop does not remove its V colour initialisations or Kahn's V indegree zeroing, and DFS recursion depth can be Theta(V). Bounds: both O(V+E) time worst case, O(V) space.

## 6. Unsure / notes
- peak_queue_length: I counted the seeded vertex as an enqueue (so family 1 and 3 give 1, long cycle 0). If the implementation measures only after neighbour enqueues, family values would still be 1 (vertex i+1 enqueued after dequeuing i), so no difference expected.
- peak depth for late cycle assumes V>=6 (V-3 >= 3).
- dep counts frames (root=1) as the task stated; W06 dep=4.
- Reading DFS "stop at first grey" in outer loop: after cert no later roots processed (assumed; only matters if certificate occurs before all roots).
- Did not examine any prior derivations as instructed.
