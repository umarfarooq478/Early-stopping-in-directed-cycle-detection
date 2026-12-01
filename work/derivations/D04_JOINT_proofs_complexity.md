# D04 — Proofs and complexity (S1: grey-edge rule + DFS costs; S2: Kahn criterion + Kahn costs) — Ledger: R-041,R-042,R-043,R-045,R-051
**STATUS: FROZEN 2026-12-01T17:35Z (UTC) — before code. Never edit.**

## A. Grey-edge rule (S1)  [CLRS ch.22 Thm 22.12 / Lemma 22.11 style; Sedgewick & Wayne §4.2]
Invariant I: at any moment the grey vertices are exactly the active recursion frames; they form a path g_1→g_2→…→g_k of tree edges (g_{i+1} was entered while scanning g_i's entries).
*Soundness (grey target ⇒ cycle).* Reading u→v with v grey: u is the top frame g_k, v=g_j, j≤k (j=k would be a self-loop, excluded). Path g_j→…→g_k=u plus u→v is a directed cycle. So a report is never false: **acyclic ⇒ no grey edge ⇒ DFS never reports**.
*Completeness (cycle ⇒ report).* Let C = x=c_0→c_1→…→c_{k−1}→x be a cycle; x the first vertex of C that becomes grey; all others are white then. Claim: before x turns black, every c_i is entered or a certificate was already given. Induction: if c_i is a descendant of x on the stack (grey) and c_{i+1} is read: white → entered (descendant); grey → certificate; black → it turned black after x was entered, so it is nested inside x's interval (descendant, finished). Hence c_{k−1} is reached while x is grey; its entry c_{k−1}→x targets a grey vertex → certificate. So a cyclic graph always yields a report, and the outer loop stopping after it is safe.
*Black is not a certificate.* A black target v is finished: every vertex reachable from v is finished too. If v reached the current vertex u (which is unfinished) then u would be reachable-from-v and finished earlier — contradiction; so no path v⇒u exists and u→v closes no cycle on the DFS stack. Concretely W06: 2→1 hits black 1 and reach(1)={1,5}∌2; in ACY_V the V−2 entries i→i+2 are all black targets and the graph is acyclic.
*Termination.* Each vertex turns grey at most once (only from white) and each entry is read at most once ⇒ ≤ V frames, ≤ E reads.

## B. Kahn's stopping criterion (S2)  [Kahn 1962 CACM 5(11); CLRS §22.4 exercise-style; Sedgewick & Wayne §4.2]
Counter in(v) = number of in-edges from not-yet-removed vertices. Invariant J: v is dequeued only when in(v)=0 ⇒ every predecessor already removed. Each decrement happens once per removed edge; in(v) hits 0 at most once, so each vertex is enqueued ≤ 1×.
*Cycle ⇒ removed<V:* let C be a cycle and c its first vertex to be removed; its predecessor on C is unremoved, so in(c)≥1: contradiction ⇒ no cycle vertex is ever removed.
*Acyclic ⇒ removed=V:* at termination the queue is empty and the unremoved set S; every v∈S has in(v)≥1 (else it would have been enqueued), i.e. a predecessor in S. Walking predecessors inside the finite set S must repeat a vertex ⇒ cycle in G. So if G is a DAG, S=∅.
Hence cycle ⇔ removed<V (the exact decision rule).
*Termination:* ≤ V enqueues, each dequeue reads its out-entries once ⇒ loop ends after ≤ V iterations and ≤ E removal reads.

## C. Complexity (cost model: one adjacency-entry read or one array-cell read/write = 1 unit; Python overheads ignored)
DFS: setup Θ(V) (colour array); worst case Θ(V+E) time (acyclic graphs, or cycle last): each vertex entered once, each entry read once. Space Θ(V): colours + recursion stack up to V frames (path graphs). Best case with early stop: Θ(V) setup + (length of root→cycle path + 1) reads — here exactly V+3 for the relabelled late cycle. Worst-case bound is a bound on *all* inputs; early stopping is an input-dependent saving of the E term.
Kahn: setup Θ(V) (indegree array) + mandatory Θ(E) indegree pass + Θ(V + Σ_{removed} outdeg) removal. Θ(V+E) on EVERY input (no early exit: even when a cycle blocks all removal the pass has been paid). Space Θ(V): indegree array + queue ≤ V.
Inequality on edge reads (same adjacency): DFS ≤ E ≤ Kahn build ≤ Kahn total; equality DFS=Kahn total iff DFS reads all E entries and Kahn removes no vertex with an outgoing entry (e.g. CYC_V). So Kahn can never read fewer entries than DFS; early stopping decides *how far below E* DFS goes, and labelling/order decides early stopping.
