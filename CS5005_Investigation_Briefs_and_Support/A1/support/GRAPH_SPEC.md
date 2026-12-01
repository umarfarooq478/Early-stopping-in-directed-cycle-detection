# Category A exact experimental specification

Read the PDF for your assigned ID and this specification together. All rules below
for that ID are mandatory. Do only your assigned investigation. The nine core
cases, small worked example and challenge are separate requirements; a brief may
explicitly allow its small example to double as its challenge. Do not substitute
different algorithms, input families or core sizes. The stated sizes are small;
report any execution problem to the instructor instead of silently changing them.

## Shared conventions and files

V is vertex count and E is edge count, not a label maximum or matrix dimension.
IDs are integers 0..V-1. Edges are unweighted and have no self-loops or duplicates.
Opposite directed edges are allowed. A3 uses undirected insertions and no deletions.
The fixed recipes below are deterministic; leave seed blank in the manifest.

A1, A2 and A4 input JSON has this structure (schema, not a completed dataset):
`{"directed": true, "n": 3, "edges": [[0,1],[1,2]]}`.
`n` stores V; the edge list stores each directed edge once. Use build_directed(n,edges)
from graph_io.py to prepare ascending adjacency lists. Construct/validate input once
outside measurements. Fixed root and neighbour orders apply to every algorithm.

A3 JSON is illustrated by `{"n": 3, "events": [["add",0,1],["query",0,2]]}`.
The file order is the actual event order. Store each undirected edge only once as
an addition; queries may repeat or have equal endpoints. Call validate_stream once
outside measurements. An addition between vertices already connected by a path is
legal when that edge has not appeared earlier.

Give every core case, small example and additional challenge a unique case_id.
Save actual input JSONs, not only generators. Include generator code as well.
Use the common manifest/measurement CSV schemas. Store method outputs in JSON under
results/outputs/ and link them by case ID in your README. Save manual predictions
in the report and state logs for small examples/challenges as readable CSV/JSON.

Include setup specific to the algorithm (state arrays, indegrees, heap, DSU arrays,
the baseline graph in A3, or a transpose) in any timed run. Exclude file loading,
input validation, input adjacency preparation for A1/A2/A4, independent checking,
normalization and writing results. Instrumentation runs may be separate from timing.
If reporting runtime, take five complete fresh runs per method/case and report all
five durations plus their median. Use the same language/runtime for the comparison.

## A1 recipes and counters

Use V=30,90,270 in each of these three families (nine inputs):
1. Acyclic: (i,i+1) for 0<=i<V-1 and (i,i+2) for 0<=i<V-2.
2. Long cycle: (i,(i+1) mod V) for 0<=i<V.
3. Late cycle: chain (i,i+1) for 0<=i<V-4, plus
   (V-3,V-2),(V-2,V-1),(V-1,V-3). The two components are disconnected.

For the V=90 challenge, relabel the late-cycle vertices V-3,V-2,V-1 as 0,1,2;
relabel each original chain vertex i as i+3. Apply this mapping to every edge.

DFS has white/unseen, grey/active and black/completed states. Each read of one
outgoing adjacency entry during DFS counts as one edge examination, even if its
destination was already visited. Stop all recursion/outer-root work on the first
grey-edge certificate. Count first entries into vertices and the maximum simultaneous
DFS call depth. State setup is included in theoretical/time analysis, not edge counts.

Kahn counts one indegree-build edge read per outgoing entry scanned to build all
indegrees, and one removal edge read per outgoing entry of a removed vertex. Count
these separately and report their sum. A vertex enters the FIFO queue only when
its indegree first becomes zero. Count removed vertices and peak queue length.
Record the common cycle Boolean from both methods. For the small example, save a
DFS colour/edge trace and a Kahn queue/indegree trace, not only final Booleans.

## A2 recipes and counters

Use V=30,60,90 in each family (nine DAGs):
1. One chain: (i,i+1) for 0<=i<V-1.
2. Two chains: one on consecutive IDs 0..V/2-1, the other on V/2..V-1;
   add consecutive-ID edges inside each chain only.
3. Three layers: let k=V/3 and layer j contain IDs j*k..(j+1)*k-1.
   Add every edge from layer 0 to layer 1 and every edge from layer 1 to layer 2.

FIFO appends initial zero-indegree IDs in ascending order, then appends new available
vertices as ascending outgoing neighbours are processed. The min-heap policy always
removes the smallest currently available ID. Push initial IDs one at a time in
ascending order. Do not use heapify. Both policies start from fresh indegrees.

Immediately before each removal record the available count. The supplied uniqueness
criterion applies only after the graph is known to be a DAG: every recorded count
must equal one. Any count above one proves non-uniqueness; agreement between the two
chosen orders is insufficient. A failed full removal is invalid input for this study.

Use CountedMinHeap from counted_heap.py: h.push(id), h.pop(), len(h), h.stats.
It counts pushes, pops, maximum size and every heap-key less-than comparison.
Count deque pushes/pops too. Use the A1 Kahn edge-read convention. Save both full
orders and their frontier-count sequences. Verify every order with verify_topological.
The challenge requires two distinct valid orders even though the two policies agree;
construct a small witness, without exhaustive enumeration.

## A3 recipes and counters

Use V=32,64,128 in each family (nine streams). Add every edge listed below first,
in its stated order, then issue the stated V queries.
1. Chain: add(i,i+1), i=0..V-2 in ascending order; query(0,V-1) V times.
2. Balanced: for widths w=1,2,4,...,V/2 in increasing order, and bases
   b=0,2w,4w,...,V-2w in increasing order, add(b,b+w).
   Then query(V-1,0) V times. These added edges form a tree.
3. Disconnected: add ascending consecutive edges in 0..V/2-1, followed by
   ascending consecutive edges in V/2..V-1. Then query(0,V-1) V times.

The worked example uses the balanced recipe at V=8, followed by exactly two queries
(7,0). The separate challenge has V=32, adds (0,1),(0,2),...,(0,31) in that order,
then issues exactly 32 copies of query(0,1).

DSU starts with parent[v]=v and size[v]=1. Each query uses two finds; each addition
uses two finds and links different roots by size, choosing the smaller root ID on
a size tie. Update size only for the retained root. A redundant union does not link
roots, but its finds may compress paths. Full path compression first finds the root,
then changes visited parent entries to that root; do not change component sizes.

Count a root-finding traversal each time the first pass moves x to parent[x]. Count
a compression entry changed only when its old parent differs from the final root.
Count successful root merges separately; they occur on additions, not queries.
Do not count parent initialization as traversal/compression. Save per-query counters
and totals over ALL events, including find work during additions. Keep merge-event
records or equivalent event-level measurements supporting the totals.

run_bfs_stream(n,events) in bfs_connectivity_baseline.py returns
(answers,total_stats,per_query_rows). Adjacencies preserve insertion order. A query
stops as soon as the destination is first discovered and does not enqueue it; u=v
returns true immediately with zero BFS scans/dequeues. Every neighbour entry examined
counts, including one to an already visited vertex. Each undirected addition writes
two adjacency entries. Per-query rows contain the zero-based event_index and answer.
Queue peak is a maximum, not a sum. Understand the supplied baseline and explain its
cost; your required implementation is DSU. Verify every DSU query answer against BFS.

## A4 recipes and counters

Use V=30,90,270 in each family (nine graphs):
1. One cycle: (i,(i+1) mod V) for 0<=i<V.
2. Component chain: for each g=0..V/3-1, add the 3-cycle
   (3g,3g+1),(3g+1,3g+2),(3g+2,3g). For g<V/3-1, also add (3g+2,3g+3).
3. Acyclic: (i,i+1) for 0<=i<V-1 and (i,i+2) for 0<=i<V-2.

Tarjan uses separate discovery index, low-link, active-stack and on-stack state.
For an unvisited child, recurse and then use its low-link. For an already discovered
neighbour still on the active stack, use that neighbour's discovery index, not its
low-link. A neighbour already removed from the active stack causes no such update.
When low[v]=index[v], pop up to and including v and emit that group. Visit all roots.

kosaraju(adj) in kosaraju_baseline.py returns (groups,stats). Its first pass is on
the original graph; the second is on the transpose in reverse finishing order.
Transpose construction is counted/timed and uses one stored entry per original edge.
The supplied implementation preserves the specified ascending neighbour order.

Count every Tarjan outgoing-entry examination once. The baseline separately counts
first-pass and second-pass examinations and transpose writes. Measure peak recursive
call depth for each pass, peak Tarjan active-stack size, and transpose vertices/edges.
Save actual groups and final discovery/low-link arrays for Tarjan. Use partition_labels
to compare component membership and verify_scc for an independent mutual-reachability
check. Both run outside algorithm measurement. Numeric component names need not match.

The small six-vertex worked example is also the challenge: it must include an edge
to a component already completed under ascending DFS root/neighbour order. Save a
trace recording discovery, low-link updates, stack pushes/pops and emitted groups.

## Required reasoning and scope

For your ID, include every analytical task named in the PDF, a hand-derived numerical
prediction, the recorded challenge and a conclusion bounded by the evidence. Explain
your actual representation/counters and distinguish bounds from measured observations.
No GUI, database, multithreading, professional test suite or extra algorithm is required.
Individual contributions and material AI/external assistance follow the common guide.
