---
title: "CS5005 A1 (Group G15) - Student Guide: Early stopping in directed cycle detection"
subtitle: "A book for Abdul Rehman (S1) and Umar Farooq (S2): everything you need to explain every line of the report and survive the viva"
---

# How to read this book

This guide is written for exactly two people:

* **Abdul Rehman (26I-7828), Student 1** - lead on **DFS** (early-stopping depth-first search), the **grey-edge rule**, and the **min/max relabelling** analysis.
* **Umar Farooq (26I-7832), Student 2** - lead on **Kahn** (indegree elimination), its **stopping criterion**, and the **independent checks**.

Both of you are examined on the **whole** investigation, individually, and the individual questioning carries **60 %** of the project mark. So the goal of this book is not "get a report"; the report already exists. The goal is that after reading it you can explain every line of the report, every number in every table, every function in the code, and answer follow-up "what if ..." questions, **without any AI help**.

Ownership callouts you will see throughout:

> 🔹 Lead: Abdul Rehman (S1) — DFS, grey-edge rule, min/max relabelling

> 🔸 Lead: Umar Farooq (S2) — Kahn, stopping criterion, independent checks

> 🤝 Joint — inputs, experiments, interpretation, conclusion

"Lead" means: if the examiner asks about that topic and looks at you, you answer first and best. It does **not** mean the other person may skip it; the other person must still be able to explain it (Section 1.3).

## Table of contents

| Ch. | Title | Mainly serves |
|---|---|---|
| 1 | Orientation: deliverables, marking, how to use this guide | both |
| 2 | Foundations from scratch: graphs, digraphs, cycles, DAGs | both |
| 3 | DFS in depth | Abdul lead |
| 4 | Kahn in depth | Umar lead |
| 5 | The question unpacked: kinds of work, preprocessing, fairness | both |
| 6 | Our model and design choices | both |
| 7 | The A1_W06 worked example, step by step | both (Abdul DFS, Umar Kahn) |
| 8 | Families, closed forms, min/max labelling, the challenge | both (Abdul labelling) |
| 9 | Every result table and figure: predicted vs measured | both |
| 10 | Conclusion and limitations | both |
| 11 | Code walkthrough, file by file | both (Abdul DFS side, Umar Kahn + verifier side) |
| 12 | The submission package explained | both |
| 13 | Viva preparation: 105 questions with model answers, common traps, the 5-minute talk script | both |
| 14 | Glossary and one-page cheat sheet | both |

## Source key (where every number comes from)

Every number in this guide comes from a file in the repository. I tag them in square brackets so you can check:

| Tag | File |
|---|---|
| [report] | `submission/report/main.tex` (section numbers refer to the report: 1 Summary, 2 Problem model, 3 Worked example, 4 Correctness, 5 Complexity, 6 Experimental design, 7 Results, 8 Conclusion, Appendices A and B) |
| [README] | `submission/README.md` |
| [meas] | `submission/results/measurements.csv` |
| [checks] | `submission/results/checks.csv` |
| [out] | `submission/results/outputs/<case>_<method>.json` |
| [trace] | `submission/results/traces/...` |
| [pvm] | `submission/results/plot_data/prediction_vs_measured.csv` |
| [timing] | `submission/results/plot_data/timing_ns.csv` |
| [lab] | `submission/results/labelling_study_v08_summary.json` and `plot_data/labelling_study_v08.csv` |
| [D01]..[D04], [M00], [R0] | `submission/results/analysis/` (frozen derivations, erratum, independent re-derivation) |
| [CHECK_R1], [VERIFY_R1] | `work/reviews/` (the two audits and their caveats) |
| [decisions] | `work/decisions.md` |
| [slides] | `submission/code/slides_src/presentation.tex` |
| [SR] | `CS5005_Investigation_Briefs_and_Support/A1/SUBMISSION_REQUIREMENTS.md` (course submission rules) |
| [GRAPH_SPEC] | `CS5005_Investigation_Briefs_and_Support/A1/support/GRAPH_SPEC.md` (course A1 recipes and counter rules) |

Where I show a number that is **not** in the package (for example a tiny illustration at V=5), I mark it **(illustration, recomputed with the project code; not a saved case)** so you never mistake it for a reported result.

---

# Chapter 1 - Orientation

## 1.1 What the project is, in one paragraph

Course CS5005 (Advanced Analysis of Algorithms, Fall 2026), investigation **A1**, group **G15**. The assigned question is:

> **When does early-stopping DFS reduce cycle-detection work compared with indegree elimination, after preprocessing is included?**

We compare two ways of deciding whether a directed graph contains a cycle: **early-stopping DFS** (walk the graph depth-first and stop the instant a "grey" vertex is re-entered) and **Kahn elimination** (compute all indegrees, repeatedly delete vertices with indegree 0, and declare a cycle if some vertices can never be deleted). We run both on 11 saved inputs, count exactly how many adjacency entries each reads, compare against numbers we derived **before** writing code, and explain the pattern. [report §1]

## 1.2 The deliverables

| Deliverable | Exact name | Content |
|---|---|---|
| Report | `CS5005_G15_A1_Report.pdf` | Sections 1-8 within **6-8 pages** (identity block, tables, figures included), then references, Appendix A (individual contributions) and Appendix B (GenAI and external assistance), which do **not** count in the page limit. [SR] In the last verified build (round 2) Sections 1-8 occupy pages 1-8 (Section 8 ends on page 8 with about four blank lines of slack), references start on page 9, Appendix A is on pages 10-11 and Appendix B on page 12 [VERIFY_R2]. |
| ZIP | `CS5005_G15_A1_Submission.zip` | Root opens directly to `report/ code/ data/ results/ slides/ README.md` (no enclosing folder). |
| Slides | `slides/presentation.pdf` (inside the ZIP) | 8 frames; source `code/slides_src/presentation.tex`. |
| Talk | in class | **5 minutes presentation + 5 minutes Q&A** for a two-student group. Every member presents and answers individually. |

Upload goes through **Google Classroom** (the Classroom page decides the deadline, upload fields and which member uploads the shared files). [SR]

## 1.3 The marking and what it means for you

| Component | Weight | Who | Consequence |
|---|---|---|---|
| Shared report | 20 % | the group | One report; both get the same mark for it. |
| Individual presentation | 20 % | each of you | You each present part of the 5 minutes (Chapter 13.10 has a split and a script). |
| Individual questioning | **60 %** | each of you | You are asked **separately**, about **anything** in the investigation. |

[SR: "The project weights remain 20% shared report, 20% individual presentation and 60% individual questioning." and "Every member presents and answers individually and must understand the complete investigation."]

Three practical consequences:

1. **Three times more marks hang on questioning than on the report.** A perfect report with weak answers is a weak result.
2. **"That is Umar's part" is not an acceptable answer** (and vice versa). The roles in Appendix A decide who *leads*; they do not limit what you are asked.
3. **The examiner may ask for a hand trace on the spot.** Chapter 7 gives you the complete A1_W06 trace for both methods so you can reproduce it on a whiteboard.

## 1.4 The whole answer in sixty seconds

Memorise this; every other chapter explains a sentence of it.

1. On **identical adjacency lists**, DFS reads **at most E** adjacency entries (each at most once). Kahn reads **at least E** (pass 1 reads all E to build indegrees, then pass 2 reads every entry of every removed vertex). So **DFS <= E <= Kahn**, always. [report §1, §5]
2. DFS reads **fewer than E** only if it meets a **grey edge** before it has read all entries. *When* that happens depends on the **root order and neighbour order** (i.e. the vertex labelling) and where the cycle sits in the graph - **not** on V alone. [report §1]
3. Kahn's indegree pass is **mandatory preprocessing** and cannot stop early; DFS's only unavoidable setup is the V-cell colour array, which Kahn also pays (its indegree array). [report §8, §5]
4. The measured gap decomposes exactly: **Kahn_total - DFS_reads = R + (E - ex)**, where R = Kahn's removal reads and ex = DFS's reads. R is saved by *not preprocessing and removing*; **E - ex** is saved only by *early stopping*. [report §1]
5. Our evidence: 11 deterministic inputs; all **132** counter values equal predictions that were **frozen before any code** existed; 231 independent checks all pass. Timing (one machine, CPython, five runs) is only a **secondary** observation. [report §1, §7.1]
6. The famous example: the **same graph** (V=90, E=89) costs DFS **89** reads under one labelling and **3** under another, while Kahn pays **175** both times. [report §7.2]

## 1.5 Numbers you must know cold

| Item | Value | Source |
|---|---|---|
| Cases / methods / outputs | 11 cases x 2 methods = 22 output files | [README] |
| Predicted-vs-measured values | **132** (= 22 cycle bits + 22 state_init + 88 other counters), all match | [pvm], [VERIFY_R1] |
| Checks | **231**, all `true` | [checks] |
| measurements.csv rows | 264 = 132 counters + 132 time rows (22 pairs x [5 repeats + median]) | [VERIFY_R1] |
| Sizes | V = 30, 90, 270 for each of 3 families | [report §6] |
| Worked example | A1_W06: V=6, E=8; DFS 7 reads, Kahn 8+3 = 11 | [report §3], [meas] |
| Challenge | A1_CHAL_LATE_090_RELAB: DFS 3 reads, Kahn 175 (original labelling: DFS 89, Kahn 175) | [report §7.2] |
| Exhaustive labelling study | V=8, 8! = 40320 labellings; DFS reads take every value 3..7; reads = 7 for 1/4, reads = 3 for 17280/40320 = 3/7; Kahn total = 11 for all | [lab] |
| Environment | CPython 3.13.18, Linux x86_64, `perf_counter_ns`, 5 timed repeats + median | [out], environment.json |

## 1.6 How to use the guide (three passes)

* **Pass 1 - understand.** Read Chapters 2-6 in order, doing every "check yourself" box *before* looking at the answer. Do not skim the proofs; the viva asks "why".
* **Pass 2 - reproduce.** Do Chapter 7 with pen and paper. Then run the commands in Chapter 11. Then do the "what if" exercises in Chapter 13.
* **Pass 3 - perform.** Read Chapter 13 aloud, in pairs: one asks, the other answers without looking. Rehearse the five-minute talk with a timer.

At the end of each chapter you will find **What each of you must be able to say**. If you cannot say those bullets in your own words, re-read the chapter.

## 1.7 Honesty about how this package was built

> 🤝 Joint — inputs, experiments, interpretation, conclusion

The package was produced **with a GenAI assistant** doing the first drafts of **all** the code, derivations, the six-vertex example, the report text and the slides ([decisions] D7; report Appendix B). Two separate reviewer agents then audited it ([CHECK_R1], [VERIFY_R1]). The report is honest about this, and the graders expect you to be honest about it too.

What that means for you:

* **You may only claim what you personally did.** The draft Appendix A/B entries are marked as drafts "not yet attested" with `% TODO-STUDENT-CONFIRM` comments. You must replace them with truthful first-person statements (Section 1.8 and Chapter 12.7).
* The audits list the remaining weak points so you can answer them before they are asked. The most important ones, in plain words:
  * **Time medians support only a sign**: "DFS median below Kahn in 6 of 6 acyclic/late cases, by 1.01-1.32x, with overlapping repeat ranges at V=270; reversed on the long cycle." Nothing more. (Chapter 9.7)
  * "Early stopping saves work whenever a cycle exists" is **false as stated**; the saving depends on where the cycle sits in DFS order. (Chapters 8, 10)
  * The six-vertex example and predictions were drafted by the assistant. You must hand-trace them yourselves (Chapter 7) before you say you "derived" anything.
  * The cross-review files `S1_reviews_kahn.md` and `S2_reviews_dfs.md` were drafted by the assistant in your roles. **Each of you must redo your review personally.**
  * The headers of D01-D04 show freeze times 17:20-17:35 Z that are wrong; the authoritative freeze record is the SHA-256 list taken at **17:18:32 Z**, explained in the erratum [M00]. If asked: "the SHA-256 list is the freeze record and the erratum explains the typed header times."

## 1.8 Box: actions only you two can do

> **ONLY THE STUDENTS CAN DO THESE (no AI can do them for you)**
>
> 1. **Attest Appendix A and Appendix B.** In `report/main.tex` replace every `% TODO-STUDENT-CONFIRM` item and the visible sentences "to be stated by the student" / "Student 1 to complete ..." / "Student to state personally ..." with what **you personally** did: what you traced, re-ran, corrected, rejected. Make Abdul's and Umar's entries **distinct**. Delete the draft banner and the TODO comments afterwards.
> 2. **Personally hand-trace A1_W06**: Abdul the DFS trace, Umar the Kahn trace (Chapter 7), and then **swap** and check each other.
> 3. **Personally re-run**: `python3 code/reproduce_result.py A1_W06`, `python3 code/reproduce_result.py A1_CHAL_LATE_090_RELAB`, `python3 code/verify.py` (Chapter 11.12), from a **fresh extraction** of the ZIP.
> 4. **Redo your cross-review** of the other person's method (brief: "personally reviews another method").
> 5. **Rehearse the 5-minute talk** with a timer and the slides (Chapter 13.10).
> 6. **Compile the report on Overleaf if you want to** (optional; page count has zero slack, so make edits in the appendices only, and re-check "Sections 1-8 = 8 pages").
> 7. **Upload via Google Classroom** (`CS5005_G15_A1_Report.pdf` and `CS5005_G15_A1_Submission.zip`), following the Classroom page's fields and who-uploads rule.
> 8. **Decide what to do about the timing sentences**: if you re-run `run_experiments.py`, all `time_ns` values and the timing text/the 18.9 ratio change; the counts do not. Either do not re-run, or re-read and update the sentences.

## 1.9 Map: report section -> chapters of this guide

| Report section | What it says | Chapters |
|---|---|---|
| 1 Summary and question | question, claim, conditions, main finding | 1.4, 5, 10 |
| 2 Problem model and methods | symbols, counters, DFS/Kahn rules | 2, 3, 4, 6 |
| 3 Worked example and prediction | A1_W06 table and frozen predictions | 7 |
| 4 Correctness and limitations | grey-edge rule, Kahn criterion | 3.5-3.7, 4.5-4.7 |
| 5 Complexity analysis | cost table, labelling extremes, V initialisations | 3.9, 4.9, 5, 8.6-8.9 |
| 6 Experimental design | families, measurement table, controls | 6, 8, 11 |
| 7 Results and discussion | Table 1, Fig. 1, timing, challenge, limitations | 9, 10 |
| 8 Conclusion | answer | 10 |
| Appendix A / B | contributions and AI assistance | 1.7, 12.7 |

**What each of you must be able to say**
**Abdul Rehman (S1):**

* State the question and the one-minute answer (1.4) without notes, and say which parts of it are your lead (DFS, grey-edge rule, relabelling).
* Say the marking split (20/20/60) and why you cannot say "that part is Umar's".
* Say honestly which parts of the package an AI drafted and which of those you personally hand-traced or re-ran (once you have done so).

**Umar Farooq (S2):**

* State the same one-minute answer, and say which parts are your lead (Kahn, stopping criterion, independent checks).
* Name the deliverables and the ZIP layout (Chapter 12) and the exact filenames.
* Recite the "numbers you must know" (1.5), especially 132, 231 and 11 x 2 = 22.

---

# Chapter 2 - Foundations from scratch

> 🤝 Joint — inputs, experiments, interpretation, conclusion

Everything later assumes this vocabulary. If you already know it, still read 2.6-2.9 (cycles, DAGs, topological order) because the proofs lean on them.

## 2.1 A graph is dots and connections

A **graph** is a set of **vertices** (dots, also "nodes") and a set of **edges** (connections between two dots). In our project vertices are numbered `0, 1, ..., V-1`, where **V** is the number of vertices. **E** is the number of edges. (Careful: in this course V is a *count*, never "the largest label" and never a matrix dimension [GRAPH_SPEC].)

## 2.2 Directed graphs (digraphs)

In a **directed** graph each edge has a direction: `u -> v` means "from u to v". The edge `u -> v` is **not** the same as `v -> u`. Our files say this explicitly: `{"directed": true, "n": V, "edges": [[u,v], ...]}`.

```
   u ----------> v          (an edge from u to v)
   u  is the TAIL (source end);  v is the HEAD (target end)
   v is an OUT-NEIGHBOUR of u;   u is an IN-NEIGHBOUR of v
```

Rules in this project [GRAPH_SPEC, report §2]:

* IDs are integers `0..V-1`.
* **No self-loops** (`u -> u`) and **no duplicate** directed edges. The supplied helper `build_directed` raises `ValueError('invalid endpoint or self-loop')` or `ValueError('duplicate directed edge')` otherwise.
* **Opposite edges are allowed**: `u -> v` and `v -> u` may both exist (that is a 2-cycle).

## 2.3 Out-degree, in-degree, sources, sinks

* **Out-degree** of v: how many edges leave v. **In-degree** ("indegree"): how many edges enter v.
* Sum of all out-degrees = sum of all in-degrees = E (every edge leaves exactly one vertex and enters exactly one). Check it on A1_W06 below: out-degrees 3,1,2,1,1,0 sum to 8; indegrees 0,2,2,1,1,2 sum to 8. [D02: "Sum=8=E"]
* A **source** has indegree 0 (nothing enters it). A **sink** has out-degree 0 (nothing leaves it).

Our example A1_W06 (V=6, E=8) [report §3]:

```
Edges:  0->1, 0->2, 0->5, 1->5, 2->1, 2->3, 3->4, 4->2

        +--------------- acyclic branch ---------------+
        |      0 ------------> 1                      |
        |      |               |                      |
        |      |  (0->5)       | (1->5)               |
        |      +-------> 5 <---+                      |
        +-------------------------------------------- +
               |                  ^
          0->2 |                  | 2->1  (exit edge from the cycle into the branch)
               v                  |
        +---------- cycle: 2 -> 3 -> 4 -> 2 ----------+
        |      2 ------> 3                           |
        |      ^         |                            |
        |      |         v                            |
        |      +-------- 4                            |
        +---------------------------------------------+
```

Vertex 0 is the only **source** (indegree 0). Vertex 5 is the only **sink** (out-degree 0). Vertices 2, 3, 4 form the cycle.

## 2.4 Representing a digraph: adjacency lists

Three common representations:

| Representation | Idea | Memory | "list my out-neighbours" cost |
|---|---|---|---|
| Edge list | a list of pairs | Theta(E) | must scan all E pairs |
| Adjacency matrix | V x V table of 0/1 | Theta(V^2) | scan a row of length V |
| **Adjacency list** | for each vertex, the list of its out-neighbours | Theta(V + E) | exactly out-degree(v) entries |

We use **adjacency lists**, built once by the supplied `build_directed(n, edges)` with each list **sorted ascending** [graph_io.py]. For A1_W06 the adjacency is:

```
adj[0] = [1, 2, 5]
adj[1] = [5]
adj[2] = [1, 3]
adj[3] = [4]
adj[4] = [2]
adj[5] = []
```

Total number of entries = 3+1+2+1+1+0 = **8 = E**. This is why we can say "read one adjacency entry" and count it: **each of the E edges appears as exactly one entry** in exactly one list. (A fact the whole analysis rests on.)

**Why sorted?** So that "neighbours in ascending order" is a well-defined, shared rule for both algorithms. The adjacency object is built **once, outside measurement**, and the *same object* is passed to both methods [report §2, §6].

## 2.5 Walks, paths, cycles

* A **path** from a to b is a sequence of edges `a -> x1 -> x2 -> ... -> b`. "b is **reachable** from a" if such a path exists (length >= 0).
* A **directed cycle** is a path of length >= 1 that starts and ends at the same vertex. In a **simple** cycle no vertex repeats except the start/end. Our graphs have no self-loops, so the shortest possible cycle has length 2 (`u -> v -> u`).
* A graph is **acyclic** if it has no directed cycle. A **DAG** is a **D**irected **A**cyclic **G**raph.

The three cycle situations in this project:

```
long cycle (CYC):   0 -> 1 -> 2 -> ... -> V-1 -> 0       (the cycle covers EVERY vertex)
late small cycle:   0 -> 1 -> ... -> V-4   and   (V-3) -> (V-2) -> (V-1) -> (V-3)
                    (a chain of V-3 vertices + a disjoint 3-cycle at the HIGH IDs)
worked example:     cycle 2 -> 3 -> 4 -> 2 with an exit 2 -> 1 into an acyclic branch
```

## 2.6 Topological order and the key equivalence

A **topological order** of a digraph is a listing of all vertices such that **for every edge `u -> v`, u appears before v**. Example for the acyclic family at V=5 *(illustration, recomputed with the project code; not a saved case)*: edges `0->1,1->2,2->3,3->4,0->2,1->3,2->4`; order `0,1,2,3,4` works.

**Theorem (the heart of everything).** A directed graph has a topological order **if and only if** it is acyclic.

* *If it has a cycle, no order exists:* along the cycle `c0 -> c1 -> ... -> c0` every edge goes "forward" in the order, so position(c0) < position(c1) < ... < position(c0), a contradiction.
* *If it is acyclic, an order exists:* that is what Kahn's algorithm constructs (Chapter 4.6) - or listing vertices in reverse DFS finishing order.

So "does the graph have a cycle?" and "can all vertices be removed one by one, always removing one with nothing pointing at it?" are the **same question**. Kahn's method asks it the second way; DFS asks it the first way.

## 2.7 Real uses (so you can answer "why does this matter?")

| Where | Vertices = | Edge u -> v means | A cycle means |
|---|---|---|---|
| Build systems (make, Gradle) | files / targets | "v needs u built first" | circular dependency: build impossible |
| Course prerequisites | courses | "u is a prerequisite of v" | a course chain that can never start |
| Package managers | packages | "v depends on u" | circular dependency |
| Spreadsheet formulas | cells | "v's formula uses u" | circular reference error |
| Operating systems | processes / resources | "u waits for v" | **deadlock** |
| Task scheduling / project planning | tasks | "u must finish before v" | impossible schedule |

In all of these the practical question is **"is there a cycle, and can I stop as soon as I know?"** - exactly our investigation. Early stopping matters when the check runs often or on big inputs and a cycle is likely (a build that is broken should fail fast).

## 2.8 Asymptotic vocabulary used by the report

* **Theta(f)**: grows like f up to constants (tight bound). **O(f)**: at most like f. **Omega(f)**: at least.
* **Worst case**: the most work over *all* inputs of a given size. **Best case**: the least. **Input-dependent**: depends on more than the size (here: on labelling and structure).
* **Cost model** [report §5]: *one adjacency-entry read or one array-cell write = 1 unit.* This is a model, not a stopwatch.
* **Space**: extra memory. DFS: Theta(V) colours + up to V stack frames. Kahn: Theta(V) indegrees + queue up to V.

The report's key sentence: *"Early stopping is an input-dependent saving of the E term, not a better worst-case bound."* [report §5] We unpack it in Chapter 5.

## 2.9 Check yourself (answers right below)

1. In A1_W06, which vertices lie on a cycle? Which vertex is the only source? The only sink?
2. Why must `sum of indegrees == E`?
3. Why is "`u -> v` and `v -> u`" a legal input but "`u -> u`" not?
4. Name two real systems where a cycle is an error.

**Answers.** (1) 2, 3, 4 lie on the cycle; source = 0 (indegree 0), sink = 5 (out-degree 0). (2) Every edge enters exactly one vertex, so adding up "how many enter v" over all v counts every edge once. (3) The input spec allows opposite edges (a 2-cycle) and forbids self-loops and duplicates; `build_directed` enforces it. (4) Any two from the table in 2.7.

**What each of you must be able to say**
**Abdul Rehman (S1):**

* Define V, E, digraph, adjacency list, cycle, DAG, grey/white/black *informally* ("unseen / on the current path / finished"), and say why each edge corresponds to exactly one adjacency entry.
* Explain why a cycle and a topological order are mutually exclusive (position strictly increases along every edge).
* Draw A1_W06 and point out the cycle 2->3->4->2, the acyclic branch {0,1,5} and the exit edge 2->1.

**Umar Farooq (S2):**

* Define indegree, source, sink, topological order, and state "cycle iff no topological order".
* State the adjacency lists of A1_W06 and the indegrees `[0,2,2,1,1,2]` and why they sum to E = 8.
* Say what the cost model is ("one adjacency-entry read or array-cell write = 1 unit") and why it is a model, not a measurement.


---

# Chapter 3 - DFS in depth

> 🔹 Lead: Abdul Rehman (S1) — DFS, grey-edge rule, min/max relabelling

Abdul leads this chapter, but Umar must be able to redo every proof in it, and Abdul must be able to do the same for Chapter 4.

## 3.1 Recursion and the call stack, from scratch

A **function call** gets its own private workspace called a **frame** (it remembers its local variables and where to continue). When a function calls another, the new frame is put **on top** of the old one; when the inner call returns, its frame is removed and the old one resumes. The pile of frames is the **call stack**.

```
def walk(n):                 call walk(3)  ->  stack:  [walk(3)]
    if n == 0: return        walk(3) calls walk(2) ->  [walk(3), walk(2)]
    walk(n - 1)              walk(2) calls walk(1) ->  [walk(3), walk(2), walk(1)]
                             ...
                             walk(0) returns -> frames are popped one by one
```

The number of frames alive at one moment is the **recursion depth**. In our counters, `peak_recursion_depth` = the maximum number of simultaneously live `visit` frames with the **root frame counted as 1** [report §2]. Python refuses to go deeper than its recursion limit (CPython's default is on the order of a thousand frames - general knowledge, not in the package), so our code sets `sys.setrecursionlimit(10000)`; the largest input (V=270) needs about 275 frames [report §2, README].

## 3.2 The idea of depth-first search

DFS explores a graph by **always going as deep as possible**: from the current vertex, take an unexplored out-edge to a new vertex and continue from there; when a vertex has no more unexplored out-edges, **backtrack** to the vertex that called it.

Think of exploring a maze with a ball of string: you keep walking forward; at a dead end you follow the string back to the last junction that still has an untried corridor.

Skeleton (plain DFS, no early stopping):

```
for root in 0..V-1 (ascending):
    if root is unseen:  visit(root)

visit(u):
    mark u "being explored"
    for v in adj[u] (ascending):          # each iteration = ONE adjacency entry read
        if v is unseen:  visit(v)
    mark u "finished"
```

The outer `for root` loop is essential: a digraph may have parts not reachable from vertex 0 (in LATE, the 3-cycle is a **separate component**; in A1_W06 and ACY every vertex is reachable from 0 but the loop is still there). Without the outer loop we would miss cycles in other components.

## 3.3 Three colours

Each vertex has one of three states [dfs_cycle.py: `WHITE, GREY, BLACK = 0, 1, 2`]:

| Colour | Meaning | When |
|---|---|---|
| **white** | unseen | initially |
| **grey** | "active": visit(v) has started and **has not finished**; v is on the call stack | set on entry |
| **black** | finished: visit(v) is complete, all its out-entries were scanned | set after the loop over adj[v] |

**Invariant I** ([D04] A): at any moment the **grey vertices are exactly the active frames**, and they form a path `g1 -> g2 -> ... -> gk` of tree edges (g_{i+1} was entered while scanning g_i's entries). The path from the root to the vertex currently being scanned *is* the grey set. This one sentence is the key to soundness.

## 3.4 What can a scanned entry point to? Edge types

While scanning vertex `u`'s entry `u -> v`, the colour of `v` classifies the edge:

| v is... | Edge type | Meaning | Certificate? |
|---|---|---|---|
| **white** | **tree edge** | first discovery of v; we recurse into v | no |
| **grey** | **back edge** | v is an ancestor on the active path (or u itself) | **YES - a cycle** |
| **black** and v was discovered after u | **forward edge** | v is a finished descendant of u | no |
| **black** and v was finished earlier in another branch | **cross edge** | v is in a finished, unrelated part | no |

Our trace labels both forward and cross as `forward/cross (not a certificate)` [dfs_cycle.py, trace]. In A1_W06 [D01 §1]:

| Edge | Colour of target when read | Type |
|---|---|---|
| 0->1, 1->5, 0->2, 2->3, 3->4 | white | tree |
| 2->1 | **black** (1 finished before 2 was entered) | cross, **not** a certificate |
| 4->2 | **grey** (2 is on the active path 0,2,3,4) | **back edge = certificate** |
| 0->5 | **never read** (we stopped first) | would have been a forward edge |

```mermaid
flowchart TD
    A["read entry u -> v   (edge_examinations += 1)"] --> B{"colour of v?"}
    B -- white --> C["tree edge: enter v, recurse"]
    B -- grey --> D["back edge = CERTIFICATE: record [u,v], return True through all frames, stop root loop"]
    B -- black --> E["forward/cross edge: no certificate, continue with next entry"]
```

> **Why three colours and not just "visited"?** With a single "visited" flag you cannot distinguish "ancestor on the path" (cycle!) from "finished somewhere else" (harmless). Treating every visited target as a cycle would report a false cycle on every DAG whose DFS reads a black target: in the acyclic family that is **V-2** black reads per input [report §4], so a "visited = cycle" rule would be wrong on **all three** acyclic cases.

## 3.5 The theorem: a cycle exists if and only if DFS meets a grey target

> 🔹 This is the "grey-edge rule" that Abdul must justify (brief: "justify the grey-edge rule").

**Claim.** Reading an entry `u -> v` with `v` grey happens **iff** the graph (reachable part explored so far) contains a directed cycle; more precisely:
(a) **Soundness:** a grey target implies a cycle exists. So on an acyclic graph DFS never reports.
(b) **Completeness:** if a cycle exists, DFS eventually reads some entry with a grey target (so it reports).
(c) **Black is not a certificate:** a black target does not by itself imply a cycle.

### (a) Soundness - "grey target => cycle"

When we read `u -> v` with `v` grey, `u` is the top frame `gk` of the stack and `v = gj` for some `j <= k`. (`j = k` would mean `u = v`, a self-loop, which is excluded by the input rules - see Chapter 13, Q84.) The grey path is `gj -> ... -> gk = u` by invariant I. Adding the edge `u -> v = gj` closes `gj -> ... -> gk -> gj`: a directed cycle. So a report is never false. [report §4; D04 A]

```
stack (grey path):   g1 -> g2 -> ... -> gj -> ... -> gk=u
                                          ^              |
                                          +--- u -> gj --+     (the entry just read)
```

In A1_W06: the grey path is `0 -> 2 -> 3 -> 4`; the entry `4 -> 2` points at the grey vertex 2, closing the cycle `2 -> 3 -> 4 -> 2`.

### (b) Completeness - "cycle => report"

Let `C = x = c0 -> c1 -> ... -> c_{k-1} -> x` be any cycle and let **x be the first vertex of C to turn grey**. At that moment all other vertices of C are **white**, so the path `x -> c1 -> ... -> c_{k-1}` is a **white path** from x. Intuition: every vertex reachable from x by a white path will be explored **while x is still active** (a grey ancestor cannot finish before everything reachable through white vertices below it has been visited or a certificate was found). So `c_{k-1}` is reached while `x` is grey. When `c_{k-1}` scans its entry `c_{k-1} -> x`, the target is **grey** - certificate. [CLRS, the DFS chapter: white-path theorem and "acyclic iff no back edge" (the report cites Lemma 22.11 / Theorem 22.12; see the edition caution in Chapter 13, Q105); report §4]

The report's step-by-step version (do not use a theorem by name if you cannot reproduce it): follow the cycle from x. Each successor read along C by a descendant of x is **white** (it gets entered: a descendant), **grey** (certificate: done) or **black**; a black one must have turned black **after x was entered** (because at x's entry all other cycle vertices were white), hence is a **finished descendant of x**, and the argument continues from it. By induction the predecessor of x on C is reached while x is grey, and its entry to x targets a grey vertex.

Hence on a cyclic graph DFS **always** reports, and stopping the outer loop after the first report is safe.

### (c) Black is not a certificate - the missing lemma (fixed after the audit)

The audit [CHECK_R1, M5] noted that "a black vertex is finished, so no path leads from it to the unfinished u" does not follow from "finished" alone. The real lemma:

> **Lemma.** Until the first certificate is reported, **every vertex reachable from a finished (black) vertex v is itself black.**
> *Proof.* When v finishes it has scanned all its entries. Each target was white (then entered and finished before v finished, so black), black, or grey. A grey target would have been a certificate - excluded by assumption. So all out-neighbours of v are black when v turns black; by induction over finishing order, everything reachable from v is black. ∎

Consequence: if `u -> v` has `v` black, then `v` cannot reach `u` (u is grey, not black), so `u -> v` lies on **no** cycle through the current path. In A1_W06: `reach(1) = {1, 5}`, which does not contain 2, so the entry `2 -> 1` is correctly ignored. [report §4]

## 3.6 Early stopping in the code - three places

Here is the real code (`submission/code/dfs_cycle.py`), reduced to its logic:

```python
def dfs_has_cycle(adj, trace=None):
    n = len(adj)
    color = [WHITE] * n                      # state initialisation: n entries
    stats = {...,"edge_examinations": 0, "vertices_entered": 0,
             "peak_recursion_depth": 0, "state_init_entries": n, "certificate_edge": None}

    def visit(u, depth):
        color[u] = GREY
        stats["vertices_entered"] += 1
        if depth > stats["peak_recursion_depth"]: stats["peak_recursion_depth"] = depth
        for v in adj[u]:
            stats["edge_examinations"] += 1  # ONE adjacency entry read, counted FIRST
            c = color[v]
            if c == GREY:                    # back edge: certificate, stop everything
                stats["certificate_edge"] = [u, v]
                return True
            if c == WHITE:
                if visit(v, depth + 1):      # (1) propagate "found" up through all frames
                    return True
            else:                            # black: not a certificate
                pass
        color[u] = BLACK
        return False

    for root in range(n):                    # outer loop: colour test only, no edge read
        if color[root] == WHITE:
            if visit(root, 1):
                return True, stats           # (2) stop the root loop as well
    return False, stats
```

The three "stop" mechanisms:

1. `return True` inside the grey branch ends the current frame immediately.
2. `if visit(v, depth + 1): return True` passes the `True` upward, so **every** active frame returns without scanning its remaining entries (in A1_W06 the remaining entry `0 -> 5` of frame 0 is never read).
3. The outer loop `return True, stats` stops the **root loop**, so later roots are never examined. Without (3) the algorithm would still return `True` but would continue exploring other roots: wrong for an *early-stopping* method (the brief says stop **all** work, "incl. the root loop" [report §2]).

**Counter placement - why "before the colour test".** `stats["edge_examinations"] += 1` happens **before** `c = color[v]`. So (i) black targets are counted, (ii) the certificate entry itself is counted. This is the rule "each read of one outgoing adjacency entry counts as one edge examination, even if its destination was already visited" [GRAPH_SPEC A1]. If it were counted only for white targets, the acyclic family would read V-1 instead of 2V-3 (e.g. 269 instead of 537 at V=270), and the comparison would be unfair to Kahn, which counts every entry.

**What is *not* counted as an edge read:** the outer loop's `color[root] == WHITE` test (a colour read, no adjacency entry), and the `[WHITE] * n` initialisation (reported separately as `state_init_entries = V`) [report §2].

## 3.7 Termination and the bounds `entered <= V`, `reads <= E`

Each vertex turns grey at most once (only from white), so `vertices_entered <= V` and recursion depth `<= V`. Each adjacency entry belongs to one vertex's list, and a vertex's list is scanned at most once (its frame runs once), so `edge_examinations <= E`. [report §4 "Termination"; D04 A]

Checked on every input: `edge_examinations <= E` and `entered <= V`, `depth <= entered` are in the `counter_identities` check of [checks].

## 3.8 Costs of DFS

| Quantity | Value | Where |
|---|---|---|
| State init | Theta(V) (colour array) | report §5 |
| Reads, worst case | Theta(V + E) (acyclic input, or the cycle found last) | report §5 |
| Reads, early stop | Theta(V) + reads **before the first grey edge** | report §5 |
| Space | Theta(V) colours + up to V frames | report §5 |

Depth values from the saved results [meas]: ACY_030/090/270 -> 30/90/270 (the chain 0->1->...->V-1 is one long recursion), CYC -> V, LATE -> **V-3** (27/87/267: the chain has V-3 vertices; the 3-cycle's frames are shallower), A1_W06 -> 4, CHAL -> 3.

> **Why V-3 and not V for LATE?** The chain `0 -> ... -> V-4` has V-3 vertices and DFS descends all of it before finishing back out; the 3-cycle is entered *afterwards* from root V-3 (depth only 3). Peak = max(V-3, 3) = V-3.

## 3.9 What decides *when* DFS stops?

DFS stops at the **first grey edge in its own scanning order**. That order is fixed by the roots (ascending ID) and neighbours (ascending ID). So **relabelling the vertices changes the order, hence the number of reads**, even though the graph (as an abstract structure) is the same. That is the whole point of the challenge case (Chapter 8) and of Abdul's min/max analysis.

```
Same graph, two labellings of the same V=90 structure (chain of 87 vertices + 3-cycle):
  original (cycle has the HIGH IDs 87,88,89):  root 0 walks the whole chain first -> 89 reads
  relabelled (cycle has the LOW IDs 0,1,2)   :  root 0 is ON the cycle            ->  3 reads
```

## 3.10 Iterative DFS and the recursion limit (an honest limitation)

Our DFS is **recursive** (brief requirement). An **iterative** DFS uses an explicit stack of pairs `(vertex, index of next entry)`:

```
stack = [(root, 0)]; colour root grey
while stack:
    u, i = stack[-1]
    if i == len(adj[u]): colour u black; pop; continue
    stack[-1] = (u, i+1)
    v = adj[u][i]; count one read
    if v grey: report cycle
    if v white: colour v grey; push (v, 0)
```

This reads entries in the same order as the recursive one and has identical counts; its "depth" is the stack size. The report says explicitly that **iterative DFS was not tested** ("no iterative DFS, no other language" [report §4 Not established]). The risk you must know: a *naive* iterative DFS that pushes **all** neighbours of u at once (like a graph-search "stack-BFS") reads all of u's entries at discovery and does **not** keep the grey path, so it would count differently and cannot use the grey rule directly.

## 3.11 Common mistakes with DFS (traps the examiner likes)

1. **"Visited again means cycle."** Wrong: only a **grey** target is a certificate. (ACY has V-2 black reads and no cycle.)
2. **Counting only first discoveries as reads.** Wrong under the rules: every entry read counts.
3. **Forgetting the outer loop** (misses components) or **forgetting to stop it** after the first certificate.
4. **Saying DFS "is faster".** In the worst case both are Theta(V+E); DFS wins only through *input-dependent early stopping*.
5. **Claiming the depth is always V.** In LATE it is V-3; in the challenge it is 3.
6. **Thinking the cycle's length decides the reads.** The reads depend on the **order in which the cycle is met**, not on its length (3 reads in the challenge, V reads in the long cycle - because in CYC DFS cannot meet the certificate before reading all V entries: the first grey target is the very last entry).

## 3.12 Check yourself

1. In which order are the entries read in A1_W06 and which one is the certificate? (Chapter 7.)
2. Why is the grey set a path?
3. Why does `edge_examinations` increase for a black target?
4. What would happen to the counts if the outer loop did not stop after the certificate? (Answer: the return value is still `True`, but it keeps examining later roots; on the challenge it would read more than 3 entries; counts would no longer measure *early stopping*.)

Answers: (1) `0->1, 1->5, 0->2, 2->1 (black), 2->3, 3->4, 4->2 (grey, certificate)`: 7 reads; `0->5` unread. (2) Frames are entered by tree edges from the previous frame; the active frames are the call stack. (3) Because the rule counts the *read* of the entry, before looking at the colour. (4) see above.

**What each of you must be able to say**
**Abdul Rehman (S1):**

* Define white/grey/black and invariant "grey vertices = active frames = a tree path".
* Prove soundness (grey target closes `g_j ... g_k -> g_j`), completeness (first vertex x of the cycle to turn grey; white-path or the report's induction), and the black lemma (all vertices reachable from a finished vertex are black before the first certificate).
* Walk through `dfs_has_cycle` line by line: where the counter is incremented, the three stop mechanisms, why `peak_recursion_depth` counts the root as 1, and why `state_init_entries = V` is *not* in the edge reads.
* State the costs (Theta(V) setup + reads before first grey edge; Theta(V+E) worst case; Theta(V) space) and say honestly that iterative DFS was not tested.

**Umar Farooq (S2):**

* Explain, in your own words, why a black target is *not* a certificate, using A1_W06's `2->1` and the fact that `reach(1) = {1,5}`.
* Explain why DFS reads at most E entries and enters at most V vertices.
* Explain why relabelling changes DFS's reads but not Kahn's (preview of Chapter 8).
* Name three common mistakes (visited = cycle; counting only white targets; not stopping the outer loop).


---

# Chapter 4 - Kahn in depth

> 🔸 Lead: Umar Farooq (S2) — Kahn, stopping criterion, independent checks

Umar leads this chapter; Abdul must be able to redo the proofs and the traces.

## 4.1 The idea: peel off vertices that nothing points at

Imagine tasks with prerequisites. A task with **no unmet prerequisite** (indegree 0) can be done now. Do it, cross it off, and every task that was waiting for it has one fewer unmet prerequisite. Repeat. If you can cross off **every** task, there was no circular waiting. If you get stuck with tasks left over, each leftover task is waiting for another leftover task: **circular dependency = a cycle**.

That is **Kahn's algorithm** (A. B. Kahn, *Topological sorting of large networks*, CACM 5(11), 1962 [report refs]). The order in which you cross tasks off is a **topological order**.

## 4.2 The algorithm exactly as implemented

From `submission/code/kahn_cycle.py` [report §2]:

1. **Pass 1 - indegree build.** For every vertex u (ascending) and every entry `v` in `adj[u]`: `indeg[v] += 1`, and count **one** `indegree_build_edge_reads`. Always reads **all E** entries.
2. **Seeding.** For v = 0..V-1 ascending: if `indeg[v] == 0`, append v to the FIFO queue.
3. **Pass 2 - removal.** While the queue is non-empty: dequeue u, count `vertices_removed += 1`; for every entry v in `adj[u]` count **one** `removal_edge_reads`, decrement `indeg[v]`; **if `indeg[v]` just became 0, enqueue v** (exactly then, never earlier or later).
4. **Decision.** `cycle = (vertices_removed < V)`.

```mermaid
flowchart TD
    P1["Pass 1: for every entry u -> v: build_read += 1, indeg[v] += 1   (always E reads)"] --> S["seed FIFO with indeg == 0, ascending"]
    S --> Q{"queue empty?"}
    Q -- no --> D["dequeue u, removed += 1"]
    D --> R["for each entry u -> v: removal_read += 1, indeg[v] -= 1"]
    R --> Z{"indeg[v] == 0 ?"}
    Z -- yes --> N["enqueue v"] --> Q
    Z -- no --> Q
    Q -- yes --> F{"removed < V ?"}
    F -- yes --> Y["cycle = 1"]
    F -- no --> X["cycle = 0"]
```

State and counters [report §2]: `indegree_build_edge_reads` (= E), `removal_edge_reads`, `total_edge_reads` (their sum), `vertices_removed`, `peak_queue_length` (maximum queue length measured **after any enqueue**, including the seeding; **0** if nothing was ever enqueued), `state_init_entries = V` (the indegree array).

```python
indeg = [0] * n                               # state init: n entries
for u in range(n):                            # pass 1
    for v in adj[u]:
        stats["indegree_build_edge_reads"] += 1
        indeg[v] += 1
queue = deque()
for v in range(n):                            # ascending seeding
    if indeg[v] == 0:
        queue.append(v); update peak
while queue:                                  # pass 2
    u = queue.popleft(); stats["vertices_removed"] += 1
    for v in adj[u]:
        stats["removal_edge_reads"] += 1
        indeg[v] -= 1
        if indeg[v] == 0:                     # enqueue exactly when it hits 0
            queue.append(v); update peak
has_cycle = stats["vertices_removed"] < n
```

## 4.3 Why a FIFO queue, and does the choice matter?

FIFO (first in, first out; `collections.deque`) is the course rule ("FIFO queue seeded with zero-indegree vertices ascending" [GRAPH_SPEC]). A stack (LIFO) or a priority queue would also produce a valid topological order and **the same cycle decision**, the same `removed` **set** and the same read counts: the removed set is exactly the vertices that have **no cycle among their ancestors** (D02: Kahn's counts "depend only on E and on Σ outdeg over the removable set ... invariant under relabelling"). What *can* change is the **removal order** and the **peak queue length**. See Chapter 13 (what-if: stack instead of queue).

## 4.4 Why Kahn has no early exit

To know that a vertex v has indegree 0 you must have read **every** entry in the whole graph, because any entry in any list might point at v. So the **first removal cannot happen before all E entries have been read** - the pass-1 cost E is **mandatory preprocessing**, and it is paid *even when the graph turns out to be hopeless*. In the long cycle CYC_V, pass 1 reads V entries, finds that every indegree is 1, enqueues nothing, and stops: total = V reads, 0 removals [meas].

DFS, by contrast, can report after reading only the entries along the path to the first grey edge.

## 4.5 Correctness: the stopping criterion `cycle <=> removed < V`

> 🔸 Umar must be able to prove this on a whiteboard (brief: "justify its stopping criterion").

**Notation.** `in(v)` = number of in-edges of v coming from **not-yet-removed** vertices.

**Invariant J.** A vertex is dequeued only when `in(v) = 0`, i.e. **all its predecessors have already been removed**. Each decrement happens once per removed edge, so `in(v)` reaches 0 at most once, so **each vertex is enqueued at most once**. (A seed has no in-edges to decrement, so it cannot be enqueued twice either.) [D04 B; report §4]

**(a) Cycle => removed < V.** Let C be a cycle and let c be the **first vertex of C to be removed**. Its predecessor on C is *not yet removed* (it is also on C and c is the first), so `in(c) >= 1` at c's removal time - contradicting invariant J (c is only dequeued when `in(c)=0`). Hence **no vertex of any cycle is ever removed**, so `removed < V`.

**(b) removed < V => cycle.** Suppose the loop ends (queue empty) with a non-empty unremoved set `S`. Every `v in S` has `in(v) >= 1` (otherwise it would have been enqueued), i.e. **a predecessor inside S**. Start anywhere in S and keep stepping to a predecessor inside S; S is finite, so some vertex repeats; the repeated stretch is a **directed cycle** in the graph. So if the graph is a DAG, `S = empty` and `removed = V`.

Combine: **cycle <=> removed < V** (exactly). [report §4]

**Termination.** At most V enqueues (each vertex once); each dequeue reads its out-entries once, so at most V dequeues and at most E removal reads.

```
Why vertices DOWNSTREAM of a cycle are stuck too (A1_W06):
        0 -> 1 -> 5          0 is removed.  1 still has the in-edge 2->1 from the cycle vertex 2
        |    ^                (indegree 2 -> 1), and 5 still has 1->5   (indegree 2 -> 1).
        v    |                So 1 and 5 can never reach 0 although they are NOT on the cycle.
        2 -> 3 -> 4 -> 2      Final: removed = 1 < 6  => cycle.
```

So `V - removed` is **not** the size of the cycle: it is the number of vertices that have a cycle among their ancestors (themselves included), i.e. the cycle **plus everything reachable from it**. In W06 that is 5 vertices: 1,2,3,4,5 (removed = 1, V - removed = 6 - 1 = 5). In LATE: V - (V-3) = 3 (the cycle only; nothing is downstream of it). In CYC: V - 0 = V.

## 4.6 Kahn also *constructs* a topological order

The removal order is a topological order of the vertices removed. When the graph is acyclic it is a full topological order, and the independent checker confirms this with the supplied `verify_topological` ("kahn removal_order passes graph_io.verify_topological" [checks]). It also confirms the invariant: "every in-neighbour of a removed vertex was removed earlier" (`removal_order_respects_predecessors`, 11/11 true).

## 4.7 Counting reads: two passes

| Pass | Reads | Always? |
|---|---|---|
| 1 (build) | **E** | yes, on every input |
| 2 (removal) | **R = sum of out-degrees of the removed vertices** | depends on which vertices are removable |
| total | **E + R** | |

[report §1, D02]. This gives the first half of the main inequality: **Kahn total >= E**, with equality exactly when R = 0 (nothing with an out-entry is ever removed, e.g. the long cycle: R = 0).

Examples from [meas]:

| Case | E | R | total = E + R | removed |
|---|---|---|---|---|
| A1_ACY_270 | 537 | 537 | 1074 | 270 (all) |
| A1_CYC_270 | 270 | 0 | 270 | 0 |
| A1_LATE_270 | 269 | 266 | 535 | 267 (= V-3) |
| A1_W06 | 8 | 3 | 11 | 1 |
| A1_CHAL_LATE_090_RELAB | 89 | 86 | 175 | 87 |

## 4.8 A full small trace *(illustration, recomputed with the project code; not a saved case)*

The acyclic family at V=5: `adj[0]=[1,2]`, `adj[1]=[2,3]`, `adj[2]=[3,4]`, `adj[3]=[4]`, `adj[4]=[]` (E = 2V-3 = 7).

Pass 1 reads 7 entries: indegrees `[0,1,2,2,2]`. Seed: queue `[0]` (peak 1).

| Step | Dequeue | Entry read (removal reads so far) | indegree change | Enqueue | Queue after |
|---|---|---|---|---|---|
| 1 | 0 | 0->1 (1), 0->2 (2) | in(1): 1->0, in(2): 2->1 | 1 | [1] |
| 2 | 1 | 1->2 (3), 1->3 (4) | in(2): 1->0, in(3): 2->1 | 2 | [2] |
| 3 | 2 | 2->3 (5), 2->4 (6) | in(3): 1->0, in(4): 2->1 | 3 | [3] |
| 4 | 3 | 3->4 (7) | in(4): 1->0 | 4 | [4] |
| 5 | 4 | (no entries) | | | [] |

Result: build 7, removal 7, **total 14** = 4V-6, removed 5 = V, **no cycle**, peak queue 1. The same input under DFS reads 7 entries (4 white tree reads + 3 black reads) and enters 5 vertices with depth 5: DFS 7 vs Kahn 14.

## 4.9 Costs of Kahn

| Quantity | Value | Where |
|---|---|---|
| State init | Theta(V) (indegree array) | report §5 |
| Pass 1 | Theta(E), mandatory | report §5 |
| Pass 2 | Theta(V + R) | report §5 |
| Total | **Theta(V + E) on every input** (no early exit) | report §5 |
| Space | Theta(V) indegrees + queue up to V | report §5 |

Peak queue length in the saved results [meas]: ACY 1, LATE 1, CHAL 1, W06 1, CYC **0** (never anything to enqueue).

## 4.10 Why Kahn's counts do not depend on the labelling

Pass 1 reads E entries whatever the IDs are. The removed set is determined by the graph structure (vertices with no cycle among their ancestors); R is the sum of their out-degrees. Relabelling vertices is a renaming, so none of these change; only the *initial queue contents* change (in the challenge the sole seed is vertex 3, in LATE_090 it is vertex 0). That is why the challenge leaves Kahn at **89 + 86 = 175** [D02 §3; meas].

## 4.11 Common mistakes with Kahn

1. **Forgetting pass 1 in the read count.** The question says "after preprocessing is included": pass 1 *is* the preprocessing.
2. **Thinking `removed < V` means the cycle has V - removed vertices.** It counts everything blocked by the cycle (in W06: 5 vertices, though the cycle has 3).
3. **Enqueueing a vertex when its indegree is "small" or on every decrement.** Only when it **becomes 0**.
4. **Claiming Kahn "can also stop early".** It cannot stop before the E-sized pass is complete.
5. **Mixing up `vertices_removed = 0` on CYC with an error.** It is exactly right: no source exists.

## 4.12 Check yourself

1. Compute Kahn's indegrees and trace for A1_W06 (Chapter 7 answers).
2. Why is `peak_queue_length` 0 on the long cycle?
3. Prove: DAG => removed = V.
4. What does Kahn's total equal on any DAG with E edges? (Answer: 2E, because R = sum of all out-degrees = E. [report §5; CHECK_R1: "a theorem since R = E for any DAG"].)

**What each of you must be able to say**
**Abdul Rehman (S1):**

* Explain pass 1 / pass 2, and why pass 1 always reads exactly E entries.
* Reproduce the stopping criterion proof in both directions, and say why vertices downstream of a cycle are never removed.
* Explain why Kahn's total is `E + R >= E`, and why R depends only on which vertices have no cycle among their ancestors.

**Umar Farooq (S2):**

* Write the algorithm from memory with the exact counter placement (build read per entry; removal read per entry; enqueue exactly at indegree 0; `peak_queue_length` after any enqueue incl. seeding; 0 if none).
* Do the full proof of `cycle <=> removed < V` including termination and the "each vertex enqueued at most once" argument.
* Explain why Kahn cannot stop early, and state the costs (Theta(V+E) on every input; Theta(V) space), plus the 2E on every DAG fact.
* Explain how `removal_order` is used by the independent checker (topological order check, predecessor check).


---

# Chapter 5 - The question unpacked

> 🤝 Joint — inputs, experiments, interpretation, conclusion

## 5.1 Parse the question word by word

> *When does early-stopping DFS reduce cycle-detection work compared with indegree elimination, after preprocessing is included?*

* **"When"** - the answer is a *condition*, not "always" or "never". Our conditions: the DFS root/neighbour order meets a grey edge before all entries are read.
* **"reduce ... work"** - work must be defined. We define **primary work = adjacency-entry reads** (exact, machine-independent) and keep time as a secondary, noisy observation.
* **"compared with indegree elimination"** - the baseline is Kahn, not "DFS without early stopping".
* **"after preprocessing is included"** - Kahn's **pass 1** (building all indegrees) is preprocessing. It must be charged to Kahn. DFS has no preprocessing except its V-cell colour array - which Kahn's indegree array matches.

## 5.2 Kinds of work: what is counted, what is not

| Kind | Counted as | Where | Why |
|---|---|---|---|
| **Adjacency-entry reads** | `edge_examinations` (DFS); `indegree_build_edge_reads`, `removal_edge_reads`, `total_edge_reads` (Kahn) | `measurements.csv`, "edges" | Exact, same unit for both methods, independent of the machine. **Primary.** |
| **State initialisation** | `state_init_entries` = V for both | `measurements.csv`, "entries" | Not an edge read, but it is real work: in the *cost model* and in the timed region. |
| **Time** | `time_ns` (5 repeats + median) | "ns" | Secondary, noisy, machine-dependent. |
| Vertices entered / removed | `vertices_entered`, `vertices_removed` | "vertices" | Shows *how much of the graph* each method touched. |
| Depth / queue | `peak_recursion_depth` (frames), `peak_queue_length` (vertices) | | Space proxies. |
| Verification | `checks.csv` | | **Not** work: runs outside counters and timing. |

[report §2, §6; README]

## 5.3 The central inequality: DFS <= E <= Kahn

For **any** graph, **any** labelling, with **identical** adjacency lists:

* DFS reads each entry at most once: `ex <= E`. (Section 3.7.)
* Kahn reads **all E** in pass 1, then **R >= 0** more: `total = E + R >= E`.

Therefore **`DFS reads <= E <= Kahn build <= Kahn total`**. This is a *theorem* about edge reads, not a measurement; the experiment also checks it case by case (`dfs_reads_le_E_le_kahn_total`, 22/22 true in [checks]). [report §1, §5; D04 C]

Equality **DFS = Kahn total** happens **iff** DFS reads all E entries **and** R = 0 (Kahn removes no vertex that has an outgoing entry). Example: the long cycle (V = E = 270: both read 270). [report §5]

## 5.4 The decomposition: where does the gap come from?

Since `Kahn_total = E + R`:

> **Kahn_total - DFS_ex = R + (E - ex)**   [report §1]

* **R** (Kahn's removal reads) is the saving obtained by **not preprocessing and not removing** at all. DFS gets it for free whether or not it stops early.
* **E - ex** (the entries DFS never read) is the saving obtained **only by early stopping**.

Check it on every saved case (values from [meas]; identity verified by [CHECK_R1]):

| Case | E | DFS ex | Kahn R | Kahn total | gap = total - ex | R + (E - ex) | Early-stop part E - ex |
|---|---|---|---|---|---|---|---|
| ACY_030 | 57 | 57 | 57 | 114 | 57 | 57 | 0 |
| ACY_090 | 177 | 177 | 177 | 354 | 177 | 177 | 0 |
| ACY_270 | 537 | 537 | 537 | 1074 | 537 | 537 | 0 |
| CYC_030 | 30 | 30 | 0 | 30 | 0 | 0 | 0 |
| CYC_090 | 90 | 90 | 0 | 90 | 0 | 0 | 0 |
| CYC_270 | 270 | 270 | 0 | 270 | 0 | 0 | 0 |
| LATE_030 | 29 | 29 | 26 | 55 | 26 | 26 | 0 |
| LATE_090 | 89 | 89 | 86 | 175 | 86 | 86 | 0 |
| LATE_270 | 269 | 269 | 266 | 535 | 266 | 266 | 0 |
| **W06** | 8 | 7 | 3 | 11 | 4 | 3 + 1 | **1** |
| **CHAL** | 89 | 3 | 86 | 175 | 172 | 86 + 86 | **86** |

(Gap, R+(E-ex) and the last column are my arithmetic on the saved counters; the counters themselves are in [meas] and Table 1 of the report.)

How to say it in one breath: *"DFS never loses on reads. On all nine core cases the early-stopping term E - ex is zero - the gap is just R. Only in the worked example (1) and the challenge (86) does early stopping contribute."*

> **Trap.** A common, wrong summary is "early stopping makes DFS faster than Kahn". Against *Kahn* DFS is already strictly ahead on the acyclic family (E vs 2E) and on the late-cycle family (V-1 vs 2V-5) because of R, with **no early stopping at all** (E - ex = 0 there); it ties only on the long cycle (R = 0 and E - ex = 0). The *only* place early stopping itself pays is the E - ex term (W06: 1; challenge: 86). [CHECK_R1 M3]

## 5.5 Why "after preprocessing is included" changes the answer

Suppose a reader (wrongly) treated Kahn's indegrees as *given* for free and charged Kahn **only** its removal reads R. Then, using [meas] at V = 90:

| Case (V=90) | DFS reads | Kahn **removal only** (R) | Winner if preprocessing were free |
|---|---|---|---|
| A1_ACY_090 | 177 | 177 | tie |
| A1_CYC_090 | 90 | 0 | **Kahn** |
| A1_LATE_090 | 89 | 86 | **Kahn** |
| A1_CHAL_LATE_090_RELAB | 3 | 86 | DFS |

So on the long cycle and the late cycle, Kahn would *win* if its first pass were ignored, and DFS would win only on the challenge. Charging the pass (the mandatory E reads) flips this to: DFS wins or ties everywhere. That is exactly why the investigation insists on "preprocessing included": **the answer depends on whether Kahn's pass 1 is counted.** [report §1, §5, Conclusion]

## 5.6 Early stopping versus worst case

The report is careful to separate two statements:

1. **Worst case:** both are Theta(V + E) time and Theta(V) space. DFS's worst case happens on acyclic input or when the cycle is found last. Early stopping does **not** improve the worst-case bound.
2. **Input-dependent saving:** on some inputs DFS reads far fewer than E entries.

"Early stopping is an input-dependent saving of the E term, not a better worst-case bound." [report §5] This is why the report refuses to say "DFS is better"; it says "DFS never reads more, and reads far less only if the cycle is reached early".

## 5.7 State initialisation: why 3 reads still cost V

DFS allocates and fills its colour array of V cells **before** its first read, so even the 3-read challenge costs `V + 3 = 93` units in the cost model ("one entry read or array-cell write = 1 unit"), against Kahn's `V + 89 + 86 = 265` [report §5; D03]. Early stopping cuts the Theta(E) read term only; the Theta(V) setup remains. DFS can never be O(1).

**Honesty on the model:** this is *a cost model, not a measurement*. The measured time ratio on the challenge is **18.9** (median Kahn 20040 ns vs DFS 1059 ns [timing]), far above the model's 265/93 = 2.85, because in CPython `[0] * n` is one C-level call while each adjacency read costs interpreter time; and at ~1 microsecond fixed per-call costs (closure creation, the stats dict) matter [report §7.2; CHECK_R1 m2]. So: *model says 2.85x, clock says 18.9x*; explain, don't hide.

## 5.8 Fairness checklist (what makes the comparison fair)

| Fairness rule | How it is implemented | Where |
|---|---|---|
| Same adjacency for both | `build_directed` once; the same `adj` object passed to both | `run_experiments.py` |
| Same orders | roots ascending; neighbours ascending (sorted by `build_directed`); Kahn seeded ascending | code |
| Same counting unit | one adjacency entry read = 1 in both | [README] |
| Setup in cost, reported separately | `state_init_entries = V` for both | [meas] |
| Same language / runtime / machine | CPython 3.13.18, Linux x86_64 | environment.json |
| No outside help | no library cycle or topological routine in either algorithm; stdlib only | [CREDITS.md] |
| Verification outside measurement | `verify.py` and `graph_io.verify_topological` run outside counters and timing | |
| Time includes setup, excludes I/O | timed region = one algorithm call | `run_experiments.py` |
| Counters are inside the loops | their overhead is in the timed region; disclosed | [report §6, §7] |

## 5.9 Check yourself

1. Why is the identity `Kahn_total - DFS_ex = R + (E - ex)` always true? (Because `Kahn_total = E + R` by definition.)
2. In the challenge, how much of the 172-read gap is due to early stopping? (86.)
3. On every acyclic input, what is the DFS : Kahn ratio of reads? (1 : 2, a theorem: R = E for any DAG.)
4. If an examiner says "Kahn's indegrees are just setup, why count them?" - answer in two sentences. (They are E adjacency reads that cannot be avoided; counting only R would hand Kahn a win on CYC and LATE; the question says "after preprocessing is included".)

**What each of you must be able to say**
**Abdul Rehman (S1):**

* Prove `DFS <= E <= Kahn` and state exactly when equality holds.
* Explain the decomposition `R + (E - ex)` and fill in the table for the challenge (86 + 86 = 172) and W06 (3 + 1 = 4).
* Explain "early stopping is an input-dependent saving of the E term, not a better worst-case bound".

**Umar Farooq (S2):**

* Explain why pass 1 is mandatory preprocessing and why Kahn cannot stop early; give the table of what would happen if pass 1 were not counted (Section 5.5).
* Explain the V + 3 = 93 vs V + 89 + 86 = 265 comparison *and* why the measured time ratio (18.9) differs from it.
* List the fairness rules (5.8) and the measurement boundary.

---

# Chapter 6 - Our model and design choices

> 🤝 Joint — inputs, experiments, interpretation, conclusion

Each rule exists for a reason. For every rule the examiner may ask "why?" and "what would happen if you changed it?"

## 6.1 Table of rules

| # | Rule | Why it exists | What breaks if changed |
|---|---|---|---|
| 1 | Input = JSON `{"directed":true,"n":V,"edges":[[u,v],...]}`, each edge once; IDs `0..V-1` | Portable, readable; the course spec fixes it | Different formats -> not reproducible by graders |
| 2 | No self-loops, no duplicates, opposite edges allowed | Spec; `build_directed` enforces it | A self-loop is a trivial 1-cycle; the soundness proof assumes `j < k` |
| 3 | `build_directed` builds **sorted** adjacency **once, outside measurement** | Same adjacency for both methods; preparation is not part of either algorithm | Different orders per method would make the comparison unfair |
| 4 | DFS roots ascending; neighbours ascending | Deterministic, spec rule; makes labelling meaningful | Another order changes DFS reads (Chapter 8) |
| 5 | Kahn queue FIFO, seeded ascending | Spec rule | Another policy changes order and peak queue, not counts |
| 6 | DFS: counter **before** the colour test | "Each read of one outgoing adjacency entry counts, even if the destination was visited" | Counting only white targets would give V-1 on ACY instead of 2V-3 |
| 7 | DFS stops **all** work (outer loop too) at the first grey edge | The point of *early stopping* | Else the 3-read challenge would be larger |
| 8 | Black is not a certificate | Otherwise false cycles on DAGs | ACY has V-2 black reads |
| 9 | Kahn: pass 1 counted as `indegree_build_edge_reads` = E; removal counted per entry; reported separately and as a sum | Spec; "after preprocessing included" | Dropping pass 1 flips CYC and LATE (Section 5.5) |
| 10 | `cycle` for Kahn = `removed < V` | Stopping criterion (Chapter 4.5) | -- |
| 11 | State setup (`[WHITE]*n`, `[0]*n`) is **not** in edge reads but **is** in the cost model and the timed region | Spec | Ignoring it would suggest DFS can be O(1) |
| 12 | `peak_recursion_depth` counts the root frame as 1; `peak_queue_length` measured after every enqueue incl. seeding, 0 if never enqueued | Unambiguous definitions | Without "after any enqueue, 0 if none" the peak on CYC would be ambiguous; with it, CYC shows 0 |
| 13 | Counts from a `trace=None` run; traces from a separate `trace=[]` run whose counters must equal the first | Tracing must not alter counts | Otherwise traced counts might differ; guarded by an assertion and a check |
| 14 | Timing: 5 fresh calls per method/case + median; secondary | Optional in the brief; noisy | Don't claim more than the sign |
| 15 | Verification **independent** of both algorithms (reachability BFS) | Catches shared bugs | A checker reusing DFS or Kahn would verify nothing |
| 16 | Predictions **frozen** (SHA-256) before any code | Prove they are predictions, not fitted | Otherwise "prediction" is just copying output |
| 17 | `sys.setrecursionlimit(10000)` | V=270 needs ~275 frames | Default limit would risk RecursionError on deep chains |

## 6.2 The counter dictionary (what each name means)

From [README] and [report §2]:

| Metric | Method | Unit | Definition |
|---|---|---|---|
| `cycle` | both | bool (1/0) | 1 iff a directed cycle was found (DFS: grey edge; Kahn: removed < V) |
| `edge_examinations` | dfs | edges | +1 for every adjacency entry read, even if the target is visited; counted **before** the colour test |
| `vertices_entered` | dfs | vertices | first entries (white -> grey) |
| `peak_recursion_depth` | dfs | frames | max simultaneously live `visit` frames (root = 1) |
| `indegree_build_edge_reads` | kahn | edges | one per outgoing entry scanned in pass 1 (= E) |
| `removal_edge_reads` | kahn | edges | one per outgoing entry of each dequeued vertex |
| `total_edge_reads` | kahn | edges | build + removal |
| `vertices_removed` | kahn | vertices | dequeued vertices |
| `peak_queue_length` | kahn | vertices | max FIFO length after any enqueue (0 if none) |
| `state_init_entries` | both | entries | cells of the colour / indegree array (= V); not part of edge counts |
| `time_ns` | both | ns | `perf_counter_ns` around **one** algorithm call; includes state init and counter overhead; excludes file I/O, validation, `build_directed`, verification, writing; repeats `1..5` and `median` |

Why 12 predicted values per case: DFS has 5 (cycle, edge_examinations, vertices_entered, peak_recursion_depth, state_init_entries), Kahn has 7 (cycle, build, removal, total, removed, peak_queue, state_init) = **12 per case x 11 cases = 132** [`predictions.py` `DFS_METRICS`, `KAHN_METRICS`].

## 6.3 The measurement boundary

```
   OUTSIDE measurement                 INSIDE the timed call                 OUTSIDE again
 +----------------------+        +--------------------------+        +------------------------+
 | read the JSON        |        | allocate+fill colour /   |        | verification (verify.py)|
 | validate             |  --->  |   indegree array         |  --->  | writing results         |
 | build_directed(adj)  |        | the algorithm + counters |        | plots                   |
 +----------------------+        +--------------------------+        +------------------------+
```

[decisions D3; run_experiments.py]. For each (case, method), `run_experiments.py` makes **three kinds of run**: (1) a counter run (`trace=None`), (2) an instrumented run (`trace=[]`, must give identical counters - asserted), (3) five timed runs.

## 6.4 Case IDs and their roles [decisions D1]

| Role | IDs | Family label |
|---|---|---|
| Core (9) | A1_ACY_030/090/270, A1_CYC_030/090/270, A1_LATE_030/090/270 | acyclic_chain / one_long_cycle / late_small_cycle |
| Worked example | A1_W06 (**not** the challenge) | worked_example |
| Challenge | A1_CHAL_LATE_090_RELAB (separate input) | challenge_relabelled |

The brief says the worked example and challenge are separate requirements [SR]; the report states "worked example only" for W06 and "separate challenge" for the relabelled input.

## 6.5 Frozen predictions

* D01 (DFS predictions, S1), D02 (Kahn predictions, S2), D03 (min/max labelling, S1), D04 (proofs and complexity) were written **before any file under `submission/code/` existed**.
* Their SHA-256 hashes are in `results/analysis/derivations_sha256.txt`, computed at **2026-12-01T17:18:32Z**, when `submission/code/` was still empty. The headers of D01-D04 claim 17:20-17:35Z; those typed times are wrong and the erratum [M00] says so; the SHA-256 list is the authoritative record. [M00, VERIFY_R1]
* A separate agent instance, told not to read D01-D04, re-derived all numbers independently [R0]; it agreed on every number.
* `predictions.py` re-encodes the frozen numbers as closed forms; `verify.py` and `make_plots.py` compare measured counters with it.

## 6.6 What is *not* in the model

No random graphs, no weights, no undirected graphs, no iterative DFS, no other languages, no larger V than 270 [report §4, §7.3]. These are limitations (Chapter 10).

**What each of you must be able to say**
**Abdul Rehman (S1):**

* Explain why counters are incremented before the colour test, why the outer loop stops, why black is ignored, and what each would change in the numbers.
* Explain the frozen-prediction procedure (SHA-256 at 17:18:32Z, the erratum for the header times).
* Explain why V=270 needs about 275 frames and the `setrecursionlimit` choice.

**Umar Farooq (S2):**

* Recite the counter dictionary (6.2) and the 5 + 7 = 12 values per case, 132 in total.
* Explain the measurement boundary and the three kinds of run per case/method.
* Explain why `verify.py` is independent (it imports neither algorithm file) and why that matters.


---

# Chapter 7 - The A1_W06 worked example, step by step

> 🔹 Lead: Abdul Rehman (S1) — DFS, grey-edge rule, min/max relabelling (DFS trace)

> 🔸 Lead: Umar Farooq (S2) — Kahn, stopping criterion, independent checks (Kahn trace)

This is the chapter to be able to reproduce on a whiteboard. Everything below matches `results/traces/A1_W06_dfs_trace.csv`, `A1_W06_kahn_trace.csv` and the frozen predictions D01/D02.

## 7.1 The input and why it was designed this way

`data/A1_W06.json`: V = 6, E = 8, edges `0->1, 0->2, 0->5, 1->5, 2->1, 2->3, 3->4, 4->2`.

```
 acyclic branch {0,1,5}:    0 -> 1,  0 -> 5,  1 -> 5      (5 is a sink)
 cycle:                      2 -> 3 -> 4 -> 2
 link from branch to cycle:  0 -> 2          exit from cycle to branch:  2 -> 1
```

Design rationale [decisions D4]: (a) DFS from root 0 first fully explores and **finishes** the acyclic branch (1, then 5), so (b) the later edge `2 -> 1` hits a **black** vertex and is correctly **not** a certificate; (c) DFS stops at the grey edge `4 -> 2` and never reads the remaining entry `0 -> 5` (a visible early-stop saving: 7 of 8 entries); (d) Kahn dequeues only vertex 0 and stalls: vertices 1 and 5 (downstream of the cycle through `2 -> 1`) and 2, 3, 4 never reach indegree 0, so `removed = 1 < 6`. So both traces are non-trivial and exercise every rule. (The brief requires a six-vertex example with a directed cycle **and** an acyclic branch.)

Adjacency (ascending): `0:[1,2,5]  1:[5]  2:[1,3]  3:[4]  4:[2]  5:[]`.

## 7.2 DFS trace (Abdul)

Notation: colours are written as a six-letter string, one letter per vertex 0..5 (W white, G grey, B black). "Stack" = the grey path (active frames). `ex` = running count of adjacency entries read.

| # | Event | Entry read | Target colour -> type | ex | Stack after | Colours after (v0..v5) |
|---|---|---|---|---|---|---|
| 1 | enter 0 (depth 1) | | | 0 | [0] | G W W W W W |
| 2 | read `0->1` | 0->1 | white -> tree | 1 | [0] | G W W W W W |
| 3 | enter 1 (depth 2) | | | 1 | [0,1] | G G W W W W |
| 4 | read `1->5` | 1->5 | white -> tree | 2 | [0,1] | G G W W W W |
| 5 | enter 5 (depth 3) | | | 2 | [0,1,5] | G G W W W G |
| 6 | finish 5 (no entries) | | | 2 | [0,1] | G G W W W B |
| 7 | finish 1 (no more entries) | | | 2 | [0] | G B W W W B |
| 8 | read `0->2` | 0->2 | white -> tree | 3 | [0] | G B W W W B |
| 9 | enter 2 (depth 2) | | | 3 | [0,2] | G B G W W B |
| 10 | read `2->1` | 2->1 | **black** -> cross; **not** a certificate | 4 | [0,2] | G B G W W B |
| 11 | read `2->3` | 2->3 | white -> tree | 5 | [0,2] | G B G W W B |
| 12 | enter 3 (depth 3) | | | 5 | [0,2,3] | G B G G W B |
| 13 | read `3->4` | 3->4 | white -> tree | 6 | [0,2,3] | G B G G W B |
| 14 | enter 4 (depth 4) | | | 6 | [0,2,3,4] | G B G G G B |
| 15 | read `4->2` | 4->2 | **grey** -> back edge = **CERTIFICATE**, stop all | **7** | [0,2,3,4] | G B G G G B |

The saved trace file records exactly these events: `enter`, `edge`, `finish`, in this order, with colour strings `GWWWWW, ..., GBGGGB` and examination counters 1..7 on the edge events [trace].

**Result** [out `A1_W06_dfs.json`]: `cycle = 1`, `edge_examinations = 7`, `vertices_entered = 6`, `peak_recursion_depth = 4`, `state_init_entries = 6`, `certificate_edge = [4, 2]`, `entry_order = [0, 1, 5, 2, 3, 4]`.

```
Stack of frames at the moment of the certificate (grey path):

   depth 4 |  visit(4)  <- reads 4 -> 2 : target 2 is GREY
   depth 3 |  visit(3)
   depth 2 |  visit(2)  <---------------------------+  (2 is on the stack: back edge)
   depth 1 |  visit(0)  (its third entry 0 -> 5 will never be read)
```

What was **never read**: the entry `0 -> 5`. That is the whole early-stopping saving in this example: E - ex = 8 - 7 = 1.

Also note that **the unrelated vertex-5 branch was finished first**: vertex 5 is black from step 6 and stays black.

## 7.3 Kahn trace (Umar)

**Pass 1** (build): scan the 8 entries; indegree of v = number of entries pointing at v.

| v | in-neighbours | indegree |
|---|---|---|
| 0 | none | 0 |
| 1 | 0, 2 | 2 |
| 2 | 0, 4 | 2 |
| 3 | 2 | 1 |
| 4 | 3 | 1 |
| 5 | 0, 1 | 2 |

Indegrees `[0,2,2,1,1,2]`, **8 build reads** (sum = 8 = E) [trace `indegrees_built`].

**Seeding**: the only zero-indegree vertex is 0: queue `[0]`, `peak_queue_length = 1`.

**Pass 2** (removal):

| Step | Dequeue | Entry read (removal reads so far) | indegree before -> after | Enqueue? | Queue after |
|---|---|---|---|---|---|
| 1 | 0 (queue becomes []) | `0->1` (1) | in(1): 2 -> 1 | no | [] |
| | | `0->2` (2) | in(2): 2 -> 1 | no | [] |
| | | `0->5` (3) | in(5): 2 -> 1 | no | [] |
| 2 | queue empty: stop | | | | [] |

Final indegrees `[0,1,1,1,1,1]`; `vertices_removed = 1 < 6` so `cycle = 1` [trace `done`].

**Result** [out `A1_W06_kahn.json`]: `indegree_build_edge_reads = 8`, `removal_edge_reads = 3`, `total_edge_reads = 11`, `vertices_removed = 1`, `peak_queue_length = 1`, `state_init_entries = 6`, `removal_order = [0]`.

Why vertex 1 is stuck: its in-neighbours are 0 (removed) **and 2** (on the cycle, never removed). Vertex 5 waits for 1. Vertices 2, 3, 4 wait for each other.

## 7.4 Predicted (frozen) versus measured

| Counter | Frozen prediction [D01/D02] | Measured [meas] | Match |
|---|---|---|---|
| DFS `edge_examinations` | 7 | 7 | yes |
| DFS `vertices_entered` | 6 | 6 | yes |
| DFS `peak_recursion_depth` | 4 | 4 | yes |
| Kahn `indegree_build_edge_reads` | 8 | 8 | yes |
| Kahn `removal_edge_reads` | 3 | 3 | yes |
| Kahn `total_edge_reads` | 11 | 11 | yes |
| Kahn `vertices_removed` | 1 | 1 | yes |
| Kahn `peak_queue_length` | 1 | 1 | yes |
| `cycle` (both), `state_init_entries` = 6 (both) | 1; 6 | 1; 6 | yes |

An independent re-derivation, made by an agent instructed **not** to read D01-D04, gave the same step table [R0 §1].

## 7.5 The report's three-row version (report §3)

| Step | DFS (reads so far) | Kahn (reads so far) | Explanation |
|---|---|---|---|
| 1 | enter 0; `0->1` white (1), enter 1; `1->5` white (2), enter 5; 5, 1 black | indegrees `[0,2,2,1,1,2]` (8 build reads) | DFS walks the acyclic branch |
| 2 | `0->2` white (3), enter 2; `2->1` **black** (4): no certificate | queue `[0]`; dequeue 0: `0->1, 0->2, 0->5` (3 removal reads), indegrees 1,1,1 | black edge ignored; nothing freed |
| 3 | `2->3` (5), `3->4` (6), `4->2` **grey** (7): stop | queue empty; removed 1 < 6: cycle | early stop vs mandatory pass |

**Connection to the claim:** `7 < 8 = E < 11`: DFS lies below E because it stopped early, Kahn above E because of its second pass. DFS <= E <= Kahn *in miniature*. Gap = 11 - 7 = 4 = R + (E - ex) = 3 + 1.

## 7.6 The second traced case: the challenge (preview)

`A1_CHAL_LATE_090_RELAB` also has full traces. The DFS trace has just **3 edge events**: `0->1` (white), `1->2` (white), `2->0` (**grey**, certificate), colours growing `G W W ...`, `G G W ...`, `G G G W ...`. The Kahn trace starts with indegrees `[1,1,1,0,1,...,1]` (only vertex 3 has indegree 0), seeds `[3]`, and then dequeues 3, 4, ..., 89 one by one: 87 dequeues, 86 removal reads, final `removed = 87 < 90`. [trace]

## 7.7 How to read the saved trace files

| File | Columns / content |
|---|---|
| `A1_W06_dfs_trace.csv` | `event` (enter / edge / finish), `colours` (6-letter string), `depth`, `examinations`, `target` (white/grey/black), `type`, `u`, `v` |
| `A1_W06_kahn_trace.csv` | `event` (indegrees_built / enqueue / dequeue / decrement / done), `indegree`, `queue`, `reads`, `removal_reads`, `removed`, `u`, `v`, `indegree_before`, `indegree_after`, `why`, `cycle` |
| `*.json` versions | the same events in a list plus the edge list (`{"case_id","method","edges","events":[...]}`) |

## 7.8 Hand-tracing checklist (what to avoid)

1. Write the adjacency list sorted before starting. Entries are read **in list order**.
2. Increase `ex` when you **read** the entry, not when you enter the vertex.
3. Mark a vertex black **only after** its list is exhausted.
4. A read of a **black** target counts (step 10) but does not stop.
5. In Kahn, decrement happens **per removal read**; enqueue only at **exactly 0**.
6. Compute indegrees first (pass 1 costs 8 reads) - do not skip it in the count.

## 7.9 Exercises (do them with a pencil)

1. Redo the DFS trace if the edge `0->5` is replaced by `0->3`. *(Answer: adjacency `0:[1,2,3]`; DFS goes 0->1->5; then 0->2, 2->1 black, 2->3 white, 3->4, 4->2 grey: 7 reads again; `0->3` is the unread entry. Recomputed in a scratch session; not in the package.)*
2. Redo Kahn if you delete `2->1`. *(Answer, recomputed with the project code in a scratch session; not in the package: E = 7, build 7, removed 3 = vertices 0, 1, 5, removal reads 4, total 11; vertices 2, 3, 4 stay stuck. DFS on the same graph reads 6 entries. Verify by hand before trusting this.)*
3. Compute W06's `reach(1)` and `reach(2)`. *(reach(1) = {1,5}; reach(2) = {1,2,3,4,5}.)*
4. Without running code, predict DFS reads if the IDs are reversed (`v -> 5 - v`). *(Answer, recomputed with the project code in a scratch session and not in the package: 3 reads, 4 entered, depth 3, certificate `2 -> 1`, Kahn unchanged at 11. Verify by hand: root 0 is the old sink 5, then root 1 = old 4 reaches the cycle at once.)*

**What each of you must be able to say**
**Abdul Rehman (S1):**

* Reproduce the 15-event DFS table from memory: which entry is read when, the colour of every target, why `2->1` is not a certificate, why `0->5` is never read, why the depth is 4 and the entry order is 0,1,5,2,3,4.
* State the frozen prediction (7/6/4) and say it was derived before the code existed (SHA-256 at 17:18:32Z) - but only claim you "derived" it after you have hand-traced it yourself.
* Explain the design of W06 (a)-(d).

**Umar Farooq (S2):**

* Reproduce the Kahn trace: indegrees `[0,2,2,1,1,2]`, 8 build reads, queue `[0]`, 3 removal reads, stall, `removed = 1 < 6`.
* Explain why vertices 1 and 5 are stuck although they are not on the cycle.
* State the prediction 8/3/11/1/1 and the gap decomposition 11 - 7 = 3 + 1.


---

# Chapter 8 - The families, closed forms, min/max labelling and the challenge

> 🔹 Lead: Abdul Rehman (S1) — DFS, grey-edge rule, min/max relabelling

> 🤝 Joint — inputs, experiments, interpretation, conclusion (families, interpretation)

## 8.1 The three core families

All three come from the course recipe [GRAPH_SPEC A1]; sizes V = 30, 90, 270.

| Family | Recipe | E | Intuition |
|---|---|---|---|
| `acyclic_chain` (ACY) | `(i, i+1)` for `0 <= i < V-1` and `(i, i+2)` for `0 <= i < V-2` | **2V - 3** | A chain with "skip" edges; no cycle at all |
| `one_long_cycle` (CYC) | `(i, (i+1) mod V)` for `0 <= i < V` | **V** | One cycle through **every** vertex |
| `late_small_cycle` (LATE) | chain `(i, i+1)` for `0 <= i < V-4`, plus `(V-3,V-2), (V-2,V-1), (V-1,V-3)`; two disconnected components | **V - 1** | A long chain of V-3 vertices, and a 3-cycle at the **highest** IDs |

Illustrations at small size *(illustration, recomputed with the project code; not saved cases)*:

```
ACY V=5   :  0->1 1->2 2->3 3->4  and  0->2 1->3 2->4          E = 7  = 2*5-3
CYC V=5   :  0->1 1->2 2->3 3->4 4->0                           E = 5  = V
LATE V=8  :  0->1 1->2 2->3 3->4        and   5->6 6->7 7->5    E = 7  = V-1
             (path of V-3 = 5 vertices)       (disjoint 3-cycle at the high IDs)
```

## 8.2 DFS on each family (derivation)

**ACY.** Root 0 recurses 0 -> 1 -> ... -> V-1 (each `i -> i+1` read finds a white vertex: V-1 tree reads). When vertex i finishes its first entry, its second entry `i -> i+2` finds `i+2` already **black** (finished deeper): V-2 black reads. Roots 1..V-1 are already black (colour test only). No grey target can exist in a DAG. So `ex = (V-1) + (V-2) = 2V - 3 = E`, entered V, depth V, cycle 0. [D01 §2]

**CYC.** Root 0 descends `0 -> 1 -> ... -> V-1` (V-1 white reads); vertex V-1's only entry points at 0, which is **grey**: the V-th read is the certificate. `ex = V = E`, entered V, depth V. In CYC the first grey edge is the very last entry, so *no* labelling could stop earlier (each vertex has out-degree 1, any entry point walks the whole cycle). [D01 §2; CHECK_R1 m6]

**LATE.** Root 0 walks the chain `0 -> ... -> V-4` (V-4 white reads, V-3 vertices, depth V-3); vertex V-4 is a sink. No certificate in a path. Roots 1..V-4 are black. Root V-3 enters the 3-cycle: `V-3 -> V-2` (white), `V-2 -> V-1` (white), `V-1 -> V-3` (**grey**): 3 reads. Total `(V-4) + 3 = V-1 = E`: **no saving**, the cycle is "late". entered V, depth V-3. [D01 §2]

## 8.3 Kahn on each family (derivation)

**ACY.** Indegrees: vertex 0 has 0, vertex 1 has 1, every i >= 2 has 2. Queue `[0]`; removing i frees `i+1` (the vertex whose indegree drops to 0); at most one vertex waits in the queue (peak 1). All V vertices are removed; every entry is read in pass 2. build `2V-3`, removal `2V-3`, total `4V-6`, removed V, peak 1. [D02 §2]

**CYC.** Every indegree is 1, no zero-indegree vertex, the queue is never filled: build V, removal 0, total V, removed 0, peak 0. [D02 §2]

**LATE.** Only vertex 0 has indegree 0; chain vertices 1..V-4 have 1; cycle vertices have 1 each. Queue `[0]`; the chain is peeled one vertex per step; V-4 removal reads (the last chain vertex V-4 has no entries); the cycle vertices never reach 0. build `V-1`, removal `V-4`, total `2V-5`, removed `V-3`, peak 1. [D02 §2]

## 8.4 All nine core cases: closed form versus measured

Closed forms (V) and saved values [meas, Table 1]:

| Family | DFS reads | DFS entered | DFS depth | Kahn build | Kahn removal | Kahn total | Kahn removed | Kahn peak q |
|---|---|---|---|---|---|---|---|---|
| ACY | 2V-3 | V | V | 2V-3 | 2V-3 | 4V-6 | V | 1 |
| CYC | V | V | V | V | 0 | V | 0 | 0 |
| LATE | V-1 | V | V-3 | V-1 | V-4 | 2V-5 | V-3 | 1 |

| Case | E | DFS reads / entered / depth | Kahn build / removal / total / removed / peak q |
|---|---|---|---|
| ACY_030 | 57 | 57 / 30 / 30 | 57 / 57 / 114 / 30 / 1 |
| ACY_090 | 177 | 177 / 90 / 90 | 177 / 177 / 354 / 90 / 1 |
| ACY_270 | 537 | 537 / 270 / 270 | 537 / 537 / 1074 / 270 / 1 |
| CYC_030 | 30 | 30 / 30 / 30 | 30 / 0 / 30 / 0 / 0 |
| CYC_090 | 90 | 90 / 90 / 90 | 90 / 0 / 90 / 0 / 0 |
| CYC_270 | 270 | 270 / 270 / 270 | 270 / 0 / 270 / 0 / 0 |
| LATE_030 | 29 | 29 / 30 / 27 | 29 / 26 / 55 / 27 / 1 |
| LATE_090 | 89 | 89 / 90 / 87 | 89 / 86 / 175 / 87 / 1 |
| LATE_270 | 269 | 269 / 270 / 267 | 269 / 266 / 535 / 267 / 1 |

All 9 x 12 = 108 counters in these rows equal the closed forms (and all 132 including W06 and the challenge) [pvm].

## 8.5 Why the late cycle gives early stopping nothing (intuition)

Roots are tried in **ascending ID order**, and in the recipe labelling the chain has the **low** IDs `0..V-4` and the cycle the **high** IDs `V-3..V-1`. So DFS's first root is the chain's head, it reads the entire chain, and only then reaches the cycle. The cycle is "late in DFS order", so DFS has already read V-4 of its V-1 entries when the certificate arrives: reads = E. The *graph* is the same as in the challenge; the *labelling* is what is late.

Report wording: "For the recipe labelling a late cycle gives early stopping nothing at every V (derived; measured at 30, 90, 270)." [report §7.1]. Careful: that is a statement about **this labelling**, not about all late-cycle graphs.

## 8.6 The labelling analysis (Abdul's lead): minimum and maximum DFS reads

> 🔹 Brief: "Derive ... the minimum/maximum relabelling counts".

**Structure.** A directed path `P = p0 -> p1 -> ... -> p_{V-4}` on V-3 vertices (V-4 edges; `p_{V-4}` is the sink) plus a **disjoint** 3-cycle `c0 -> c1 -> c2 -> c0`. `E = V - 1`. A **labelling** is any assignment of the IDs `0..V-1` to these V structure vertices [decisions D8; D03]. Roots ascend by ID; every vertex has out-degree <= 1, so neighbour order does not matter.

Let **m** = the smallest ID on the cycle, and let **k\*** = the smallest path position `k` (closest to the head p0) whose ID is `< m`; if no path vertex has an ID `< m`, k\* does not exist.

**Facts** [D03]:

1. If DFS is entered at any **cycle** vertex it reads exactly **3** entries (white, white, grey) and stops. (The cycle is a separate component, so it can only be entered as a *root*.)
2. If DFS is entered at path position k it reads `V-4-k` entries and enters `V-3-k` vertices (no certificate is possible in a path).
3. Before the first cycle vertex is tried as a root, every ID `< m` has been processed; those IDs belong to path vertices; each one entered explores the **suffix** of the path from its position. The union of suffixes is the suffix starting at the smallest position k\*.

**Formula.**

> **reads = 3 + (V - 4 - k\*)**  if some path vertex has ID `< m`;  **reads = 3** otherwise.   (Exactly right: the suffix `p_{k*} ... p_{V-4}` has `V-4-k*` entries, then the cycle adds 3.)

**Maximum = V - 1 = E.** Attained **iff `ID(p0) < m`** (then k\* = 0): the path head is below every cycle ID, e.g. the recipe labelling (path 0..V-4, cycle V-3..V-1). An entry is read at most once, so E is also an upper bound. Order: root p0 first (walk of V-4 reads), then a cycle root (3 reads).

**Minimum = 3.** Lower bound: certifying a 3-cycle needs its three entries read. Attained **iff no non-sink path vertex has an ID below the smallest cycle ID** (k\* = V-4 or does not exist). In particular whenever **vertex 0 is on the cycle** - e.g. the challenge (cycle = 0,1,2, chain `i -> i+3`) - but that is only a *sufficient* condition: even a labelling where the **sink** has ID 0 gives 3 reads. Order: a cycle vertex is the first root, 3 reads, stop; the whole chain is never read.

**Every value 3 .. V-1 occurs** (choose k\*).

**Other counters at the extremes** [D03]: maximum: entered V, depth V-3. Minimum with the cycle at 0,1,2: entered 3, depth 3.

**Kahn is label-invariant here**: removed set = the path, so build `V-1`, removal `V-4`, total `2V-5` for every labelling. For V = 8: total 11 for all 40320 labellings, peak queue 1 [lab].

### Probability under a uniformly random labelling (extra derivation; checked against the V=8 study)

*This part is not in the report; it is a way to understand the study's fractions, and every number below matches the saved V=8 results.*

* **P(max)** = P(`p0` has the smallest ID among `{p0, c0, c1, c2}`) = **1/4**, for every V.
* **P(k\* = j)** (for `0 <= j <= V-5`) = 3 / ((j+3)(j+4)): `p_j` must be the smallest among the j+4 items `{p0..p_j, c0, c1, c2}` (1/(j+4)), and then the smallest among the remaining j+3 must be a cycle vertex (3/(j+3)).
* **P(reads = 3)** = 1 - sum of the above = **3/(V-1)**: equivalently, the smallest ID among the V-1 vertices `{non-sink path vertices} U {cycle}` lies on the cycle. At V = 8 this is **3/7**. (Note: "vertex 0 is on the cycle" has probability 3/V = 3/8 - smaller, because the sink labelled 0 also gives 3 reads.)

At V = 8 these give: `reads=7 (k*=0)`: 1/4; `6 (k*=1)`: 3/20; `5 (k*=2)`: 1/10; `4 (k*=3)`: 1/14; `3`: 3/7.

## 8.7 The exhaustive V = 8 study

`code/labelling_study.py` builds **all 8! = 40320** bijections of IDs onto the structure (path `p0..p4` + cycle `c0..c2`, E = 7) with `build_directed` and runs **both** methods. It is a *supporting enumeration*, not one of the 11 cases [report §6]. Saved results [lab]:

| DFS reads | Labellings | Fraction | Matches formula? |
|---|---|---|---|
| 3 | 17280 | 0.4286 = **3/7** | yes (`3/(V-1)`) |
| 4 | 2880 | 0.0714 = 1/14 | yes |
| 5 | 4032 | 0.1 = 1/10 | yes |
| 6 | 6048 | 0.15 = 3/20 | yes |
| 7 | 10080 | 0.25 = **1/4** | yes |
| total | 40320 | 1 | `formula_3_plus_(V-4-k*)_matches_every_labelling = true` |

Other summary lines [lab]: `dfs_min = 3`, `dfs_max = 7`, all values 3..E attained; `fraction_with_dfs_reads_equal_E = 0.25`; `fraction_path_head_below_all_cycle_ids = 0.25`; `fraction_vertex0_on_cycle = 0.375` (= 3/8); `kahn_total_edge_reads_values = {11: 40320}`; `kahn_peak_queue_values = {1: 40320}`.

> **Do not confuse 3/7 and 3/8.** Reads = 3 for **3/7** of the labellings; "vertex 0 on the cycle" happens for **3/8**. The report keeps both numbers and states 3/8 only as the vertex-0 fraction. (The audit flagged this: [CHECK_R1 m1].)

Example labellings that attain each value [lab `example_permutation_per_value`; `perm[s]` = ID of structure vertex s; s = 0..4 path p0..p4, s = 5..7 cycle c0..c2]:

| reads | perm | path IDs p0..p4 | cycle IDs c0,c1,c2 | m | k\* |
|---|---|---|---|---|---|
| 3 | [1,2,3,4,5,0,6,7] | 1,2,3,4,5 | 0,6,7 | 0 | none |
| 4 | [2,3,4,0,5,1,6,7] | 2,3,4,0,5 | 1,6,7 | 1 | 3 (ID 0) |
| 5 | [2,3,0,4,5,1,6,7] | 2,3,0,4,5 | 1,6,7 | 1 | 2 |
| 6 | [2,0,3,4,5,1,6,7] | 2,0,3,4,5 | 1,6,7 | 1 | 1 |
| 7 | [0,1,2,3,4,5,6,7] | 0,1,2,3,4 | 5,6,7 | 5 | 0 |

(Check one by hand: reads 5 - roots ascend: ID 0 is p2: DFS from p2 reads p2->p3, p3->p4 = 2 reads; IDs 1 is c0, a cycle vertex: 3 reads, stop. Total 5 = 3 + (8-4-2). m = 1; path IDs below 1: only ID 0 at position 2, so k\* = 2.)

## 8.8 The challenge: A1_CHAL_LATE_090_RELAB

**Construction.** Take `A1_LATE_090` and relabel the late-cycle vertices `87, 88, 89` as `0, 1, 2` and every chain vertex `i` as `i + 3`, **on every edge** [GRAPH_SPEC; `relabel_late` in `generate.py`: `m(x) = x - (V-3) if x >= V-3 else x + 3`]. Result: V = 90, E = 89 unchanged; edges `0->1, 1->2, 2->0` and the chain `3->4, ..., 88->89` (86 edges).

```
 original  LATE_090 :  chain 0 -> 1 -> ... -> 86     cycle 87 -> 88 -> 89 -> 87
 relabelled CHAL    :  cycle 0 -> 1 -> 2 -> 0        chain 3 -> 4 -> ... -> 89
                       (same graph up to renaming: an ISOMORPHISM)
```

**Prediction (frozen) [D01 §3, D02 §3; report §7.2]:**

| | Original LATE_090 | Relabelled CHAL | Why |
|---|---|---|---|
| DFS reads | **89** | **3** | root 0 is now on the cycle: 0->1, 1->2, 2->0 grey (certificate edge [2,0]) |
| DFS entered / depth | 90 / 87 | **3 / 3** | |
| Kahn build / removal / total | 89 / 86 / **175** | 89 / 86 / **175** | Kahn's counts depend only on E and on the removable set's degrees, invariant under renaming |
| Kahn removed / peak queue | 87 / 1 | 87 / 1 | sole seed is vertex 3 now (vertex 0 before) |
| `cycle` | true | true | relabelling is an isomorphism, cycle existence is invariant |

All of these are exactly what [meas] shows (DFS 89 -> 3, Kahn 175 -> 175). The gap changes from `175 - 89 = 86` (= R, early-stop part 0) to `175 - 3 = 172 = 86 + 86` (early-stop part 86).

**What the challenge shows.** The claim "*early stopping saves work whenever a cycle exists*" is **false as stated**: the saving depends on where the cycle sits in the DFS order. It survives only as: "*DFS reads <= E <= Kahn always; DFS reads far fewer only if the cycle is reached early*". [report §7.2]

**Timing on the challenge (secondary, saved run):** medians 1059 ns (DFS) vs 20040 ns (Kahn), ratio **18.9** [timing]. The unit-cost model predicts only `265 / 93 = 2.85`; the difference is explained in Section 5.7 (CPython array fill is one C call; fixed per-call costs at ~1 microsecond).

## 8.9 General inequalities summarised (to quote in the viva)

* `ex <= E` for every graph and labelling; `Kahn build = E`; `Kahn total = E + R`.
* `DFS <= E <= Kahn build <= Kahn total`; equality DFS = Kahn total iff DFS reads all E and R = 0.
* DAG: DFS = E, Kahn = 2E (R = E).
* Long cycle: both = V (tie).
* Late cycle (recipe labelling): DFS = V-1, Kahn = 2V-5.
* Late cycle (best labelling): DFS = 3, Kahn = 2V-5. (Worst labelling: DFS = V-1.)

## 8.10 Check yourself

1. Why does the challenge not change Kahn's total? (Renaming; removal reads = sum of out-degrees of the removable set; build = E.)
2. Give a labelling of the V = 8 structure with reads = 6. (E.g. the perm [2,0,3,4,5,1,6,7] in 8.7.)
3. What is the probability that a random labelling attains the maximum? (1/4.) The minimum? (3/(V-1); 3/7 at V = 8.)
4. Why can CYC never be made cheaper for DFS by relabelling? (Out-degree 1 everywhere: any entry point walks the full cycle; the first grey edge is the V-th read.)

**What each of you must be able to say**
**Abdul Rehman (S1):**

* Derive the formula `reads = 3 + (V-4-k*)` / `3`, the conditions for maximum (`ID(p0) < m`) and minimum (no non-sink path vertex below `m`), and that all values 3..V-1 occur.
* Explain the exhaustive V = 8 study (40320 labellings; 3/7, 1/4, values 3..7; Kahn constant at 11) and distinguish 3/7 from 3/8.
* Explain the challenge construction (`87,88,89 -> 0,1,2`, `i -> i+3`) and why Kahn's 175 is unchanged while DFS drops from 89 to 3.

**Umar Farooq (S2):**

* Derive each family's closed forms for Kahn (build/removal/total/removed/peak queue) and for DFS in ACY/CYC (and LATE), and read them off the 9-row table.
* Explain why the late cycle gives early stopping nothing for the recipe labelling and why the long cycle never can.
* Explain Kahn's label-invariance and the decomposition `Kahn_total - DFS = R + (E - ex)` on the challenge (86 + 86).


---

# Chapter 9 - Every result table and figure: predicted versus measured

> 🤝 Joint — inputs, experiments, interpretation, conclusion

## 9.1 What counts as "the evidence"

| Evidence | File | What it is |
|---|---|---|
| Exact counters | `results/measurements.csv` | 264 rows: 132 deterministic counter rows + 132 timing rows |
| Per-run records | `results/outputs/<case>_<method>.json` (22) | counters, units, timing, certificate edge / removal order |
| Hand-traces | `results/traces/` (8 files) | W06 and the challenge, both methods, JSON + CSV |
| Predictions vs measured | `results/plot_data/prediction_vs_measured.csv` | 132 rows, columns `case_id,method,metric,predicted,measured,match` |
| Checks | `results/checks.csv` | 231 rows, all `true` |
| Plot data | `results/plot_data/*.csv` | numbers behind each figure |
| Labelling study | `results/labelling_study_v08_summary.json`, `plot_data/labelling_study_v08.csv` | exhaustive V = 8 |
| Frozen derivations | `results/analysis/` | D01-D04, M00, R0, hash list |

## 9.2 Report Table 1 - counters per case (all 11 cases)

Columns in the report: D = early-stopping DFS, K = Kahn. "=pred" = equals the frozen prediction. (Source: `report/table_results.tex`, generated from [meas].)

| Case ID | V | E | cyc | D reads | D ent. | D depth | K build | K rem. | K total | K removed | K peak q | =pred |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A1_ACY_030 | 30 | 57 | 0 | 57 | 30 | 30 | 57 | 57 | 114 | 30 | 1 | yes |
| A1_ACY_090 | 90 | 177 | 0 | 177 | 90 | 90 | 177 | 177 | 354 | 90 | 1 | yes |
| A1_ACY_270 | 270 | 537 | 0 | 537 | 270 | 270 | 537 | 537 | 1074 | 270 | 1 | yes |
| A1_CYC_030 | 30 | 30 | 1 | 30 | 30 | 30 | 30 | 0 | 30 | 0 | 0 | yes |
| A1_CYC_090 | 90 | 90 | 1 | 90 | 90 | 90 | 90 | 0 | 90 | 0 | 0 | yes |
| A1_CYC_270 | 270 | 270 | 1 | 270 | 270 | 270 | 270 | 0 | 270 | 0 | 0 | yes |
| A1_LATE_030 | 30 | 29 | 1 | 29 | 30 | 27 | 29 | 26 | 55 | 27 | 1 | yes |
| A1_LATE_090 | 90 | 89 | 1 | 89 | 90 | 87 | 89 | 86 | 175 | 87 | 1 | yes |
| A1_LATE_270 | 270 | 269 | 1 | 269 | 270 | 267 | 269 | 266 | 535 | 267 | 1 | yes |
| A1_W06 | 6 | 8 | 1 | 7 | 6 | 4 | 8 | 3 | 11 | 1 | 1 | yes |
| A1_CHAL_LATE_090_RELAB | 90 | 89 | 1 | 3 | 3 | 3 | 89 | 86 | 175 | 87 | 1 | yes |

How to read each family's block (the "interpretation" paragraph of report §7.1):

* **(i) Acyclic.** No grey edge exists, so DFS reads **all E**; Kahn reads **2E**. Early stopping is irrelevant; the *missing second pass* halves the reads (R = E on any DAG).
* **(ii) Long cycle.** Both read V: DFS stops only at the last entry; Kahn's pass finds nothing to remove. **The tie.**
* **(iii) Late cycle.** Roots ascend, DFS crosses the chain first and reads all `E = V-1`; Kahn `2V-5`.
* **W06**: DFS 7 < E = 8 < Kahn 11 (Chapter 7). **CHAL**: DFS 3 vs Kahn 175.

## 9.3 Figure 1 - edge reads versus V (three panels)

`fig1_edge_reads.pdf`; data `results/plot_data/fig1_edge_reads_by_family.csv`. Three small plots (acyclic chain, one long cycle, late small cycle). Each shows three lines: **Kahn total** (red squares), **Kahn build only** (orange triangles), **DFS** (blue circles) against V = 30, 90, 270.

Values (from the CSV):

| Family | V | DFS | Kahn build | Kahn total |
|---|---|---|---|---|
| ACY | 30 / 90 / 270 | 57 / 177 / 537 | 57 / 177 / 537 | 114 / 354 / 1074 |
| CYC | 30 / 90 / 270 | 30 / 90 / 270 | 30 / 90 / 270 | 30 / 90 / 270 |
| LATE | 30 / 90 / 270 | 29 / 89 / 269 | 29 / 89 / 269 | 55 / 175 / 535 |

Notes the audit made: **(1)** the "Kahn build only" markers lie **exactly under** the DFS markers in the ACY and LATE panels (build = E = DFS there) and, in the CYC panel, all three lines coincide; be ready to explain why you can barely see them [CHECK_R1 m7]. **(2)** The slide quotes V = 270: acyclic DFS 537 vs Kahn 1074; cycle 270 vs 270; late cycle 269 vs 535 [slides numbers.tex].

## 9.4 Figure 2 - the challenge

`fig2_challenge.pdf`; data `fig2_challenge.csv`:

| Case | Labelling | DFS reads | Kahn total | State init (both) |
|---|---|---|---|---|
| A1_LATE_090 | original labelling | **89** | 175 | 90 |
| A1_CHAL_LATE_090_RELAB | cycle relabelled to 0,1,2 | **3** | 175 | 90 |

A dotted horizontal line marks V = 90 state entries (both methods). The picture's message: the red bars (Kahn) do not move; the blue bar (DFS) collapses from 89 to 3; and even 3 reads sit on top of a 90-cell setup.

## 9.5 Predicted versus measured (the 132 values)

`prediction_vs_measured.csv` has **132** rows: for each of the 11 cases, DFS has 5 predicted values and Kahn 7, i.e. 12 per case. Breakdown [VERIFY_R1 F1]: 22 `cycle` values + 22 `state_init_entries` + 88 "real" counters (3 DFS + 5 Kahn per case). **All 132 match** (`match = yes`; `make_plots.py` prints "mismatches: 0").

> **A past mistake you must not repeat.** An earlier draft said "99/99". The audit found that 99 appears nowhere in the data and replaced it by "all 132 counter values (cycle bits, counters and state sizes ...)" [VERIFY_R1 F1; CHECK_R1 M1]. Quote 132.

Why this counts as a *prediction* test: D01-D04 were written and hash-frozen **before** the code existed, and the independent re-derivation R0 (an agent not shown D01-D04) agreed. A "match" is therefore evidence that our *hand analysis* and *code* agree - two independent routes to the same numbers.

## 9.6 The 231 checks

Produced by `code/verify.py` (independent of both algorithms). 22 method-case outputs x 9 universal checks + 33 witness/relation checks = **231** [checks]:

| Check | Count | What it verifies |
|---|---|---|
| `cycle_matches_generator_structure` | 22 | Boolean equals the known truth from construction |
| `agrees_with_other_method` | 22 | DFS and Kahn give the same Boolean |
| `agrees_with_independent_reachability_decision` | 22 | Boolean equals the BFS-reachability answer ("some vertex reaches itself") |
| `input_is_manifest_input_and_E_consistent` | 22 | output V, E match the saved input and manifest |
| `counter_identities` | 22 | DFS: ex <= E, entered <= V, depth <= entered, init = V. Kahn: build = E, total = build + removal, removal = sum of out-degrees of removed, `removed < V` iff cycle, init = V |
| `instrumented_run_counters_equal_counter_run` | 22 | traced run equals counter run (see caveat below) |
| `counters_match_frozen_hand_prediction` | 22 | every counter equals the frozen prediction |
| `timing_has_5_repeats_and_median` | 22 | five repeats, median = third sorted, all > 0 |
| `dfs_reads_le_E_le_kahn_total` | 22 | the main inequality, per case |
| `removal_order_respects_predecessors` | 11 | Kahn invariant: every in-neighbour of a removed vertex was removed earlier |
| `witness_certificate_edge_closes_real_cycle` | 8 | DFS cyclic cases: the certificate edge is an input edge and a BFS path closes a real cycle |
| `witness_no_cycle_vertex_removed` | 8 | Kahn cyclic cases: no vertex of an independent cycle was removed |
| `witness_topological_order_exists` | 3 | DFS acyclic cases (ACY): an independent order passes `verify_topological` |
| `witness_removal_order_is_topological` | 3 | Kahn acyclic cases: its removal order passes `verify_topological` |

Total: 9 x 22 = 198, plus 11 + 8 + 8 + 3 + 3 = 33, equals **231**.

Honest caveat [CHECK_R1]: `instrumented_run_counters_equal_counter_run` only reads a flag that `run_experiments.py` wrote after an assertion (it is circular, harmless: the assertion itself is the real test).

## 9.7 Timing: what the data supports and what it does not

Source: `results/plot_data/timing_ns.csv` (five repeats and the median; Python 3.13.18, `perf_counter_ns`, one machine). Medians in ns and the ratio Kahn / DFS (my arithmetic on the CSV):

| Case | DFS median | Kahn median | Kahn / DFS | read ratio (Kahn total / DFS) |
|---|---|---|---|---|
| ACY_030 | 8719 | 10596 | 1.22 | 2.0 |
| ACY_090 | 22887 | 30097 | 1.32 | 2.0 |
| ACY_270 | 91452 | 92113 | 1.01 | 2.0 |
| CYC_030 | 5031 | 3762 | 0.75 | 1.0 |
| CYC_090 | 14644 | 7569 | 0.52 | 1.0 |
| CYC_270 | 60633 | 22261 | 0.37 | 1.0 |
| LATE_030 | 6235 | 6859 | 1.10 | 1.9 (55/29) |
| LATE_090 | 16365 | 20148 | 1.23 | 2.0 (175/89) |
| LATE_270 | 60627 | 63568 | 1.05 | 2.0 (535/269) |
| W06 | 1482 | 1666 | 1.12 | 1.6 (11/7) |
| CHAL | 1059 | 20040 | **18.9** | 58 (175/3) |

**What the report says (and you should say):** "DFS's median is below Kahn's in all six acyclic and late-cycle cases, but only by 1.01-1.32x (read ratio about 2) and repeat ranges overlap at V = 270, so only the sign is supported; on the long cycle Kahn is faster (0.37-0.75) at equal reads, plausibly from per-frame recursion cost in CPython. Reads and time are different quantities; nothing beyond this machine is claimed." [report §7.1]

Honesty details, all checkable in the CSV:

* **Overlapping ranges.** ACY_270: DFS repeats 77138-104095 ns vs Kahn 90155-96756; LATE_270: DFS 60366-68194 vs Kahn 61513-119310. (ACY_030 also overlaps: DFS 7493-10369, Kahn 10157-12878 - my own check of the CSV; the report only states V = 270.) Medians then differ by 0.7 % (ACY_270) and 4.9 % (LATE_270): not distinguishable.
* **Outliers and warm-up.** E.g. CYC_030 Kahn repeat 2 = 25351 ns against ~3200-4500; LATE_270 Kahn repeat 2 = 119310; W06 Kahn repeat 1 = 4705 vs ~1400-2000. The first repeat is often slower [report §6 "no warm-up"].
* **Time is not proportional to reads.** At read ratio ~2 the time ratio is 1.01-1.32. A read costs more than the loop overhead around it.
* **The hypothesis** (recursion overhead) is *plausible* but **untested**; DFS's timed path also executes extra `if trace is not None` tests per vertex and per entry, and Kahn's removal loop several; the instrumentation overhead is asymmetric [CHECK_R1 m3].
* **Re-running changes the numbers.** A fresh run by the verifier gave `LATE_090` and `LATE_270` ratios of 0.88 and 0.97 (DFS no faster) [VERIFY_R1, advisory A3], so even the sign is fragile. The counts do not change. The report text (18.9, "1.01-1.32") describes the **saved** run only. If you re-run `run_experiments.py`, re-read these sentences.
* **The challenge ratio 18.9** = 20040 / 1059 (saved medians; the report writes "median 20.0 microseconds vs 1.1 microseconds"). It is far above the unit-model 2.85 (Section 5.7).

> If asked "does DFS run faster in practice?", answer: *"On our saved run the DFS median is below Kahn's in the six acyclic and late-cycle cases, by 1% to 32%, with overlapping repeat ranges at V = 270, and Kahn is faster on the long cycle at equal reads. So we claim only the sign for those six cases; our main evidence is the exact read counts."*

## 9.8 What is established and what is not

| Statement | Status | Basis |
|---|---|---|
| `DFS reads <= E <= Kahn reads` on identical adjacency | **Theorem** (proved) + verified on 11 cases | Section 5.3; `dfs_reads_le_E_le_kahn_total` 22/22 |
| Counters equal the frozen predictions on 11 inputs | **Measured**, exact | 132/132 |
| Closed forms hold for all V in the three families | **Derived** for the recipe labelling; **measured** at V = 30, 90, 270 | D01, D02; Table 1 |
| Reads vary 3..V-1 over labellings of the late-cycle structure | **Derived**; exhaustively **checked** at V = 8 | D03; [lab] |
| "Early stopping saves work whenever a cycle exists" | **Refuted** as stated by the challenge | 89 -> 3 |
| Time medians: DFS below Kahn in 6/6 acyclic/late cases | **Observed** (sign only), fragile on re-run | timing_ns.csv; VERIFY_R1 A3 |
| "Recursion overhead explains Kahn's speed on CYC" | **Hypothesis**, not tested | CHECK_R1 m3 |
| Any statement about random graphs, other languages, iterative DFS, V > 270 | **Not established** | report §4, §7.3 |

## 9.9 Check yourself

1. Why does the DFS line in Figure 1's ACY panel coincide with "Kahn build only"? (Both equal E.)
2. How many of the 132 prediction values are 'cycle' bits? (22.)
3. Which check says DFS and Kahn agree? (`agrees_with_other_method`, 22 rows.)
4. What is the **only** thing you claim about time? (Sign in 6/6; ratios 1.01-1.32; reversed on CYC; 18.9 on CHAL; machine-specific.)

**What each of you must be able to say**
**Abdul Rehman (S1):**

* Read any row of Table 1 and tell the story (e.g. LATE_270: DFS 269 = E, entered 270, depth 267; Kahn 269 + 266 = 535, removed 267).
* Explain Figure 2 and the labelling-based reason for 89 -> 3.
* State precisely what the timing supports (sign only, overlaps at V = 270, fragile on re-run) and what it does not.

**Umar Farooq (S2):**

* List the checks (9 universal + the witnesses = 231) and explain which ones are *independent* of the algorithms and how (BFS reachability, `verify_topological`, certificate path).
* Explain 132 = 22 + 22 + 88, and why "99" was wrong.
* Explain the established / refuted / hypothesis split in 9.8.

---

# Chapter 10 - Conclusion and limitations

> 🤝 Joint — inputs, experiments, interpretation, conclusion

## 10.1 The report's conclusion, sentence by sentence

> "Early-stopping DFS never needs more adjacency reads than indegree elimination in these experiments (and provably not on identical adjacency), and it saves more than that only when the first grey edge arrives before the remaining entries are read: 89 versus 3 reads for one graph under two labellings, while Kahn pays 175 both times."

* "Provably not on identical adjacency": the inequality `DFS <= E <= Kahn` (Section 5.3).
* "saves more than that" = the early-stopping term `E - ex` (86 in the challenge).

> "Preprocessing matters because Kahn's E-sized indegree pass is mandatory and cannot stop early, whereas DFS's only unavoidable cost is Theta(V) state initialisation, which Kahn shares."

* Section 4.4 and 5.5.

> "For a late, absent or all-covering cycle DFS gains nothing over E reads (a tie on the long cycle, half of Kahn on acyclic input), and in Python time recursion overhead can make Kahn faster at equal reads."

* *Late*: LATE (recipe labelling); *absent*: acyclic; *all-covering*: CYC. "half of Kahn" = a theorem for every DAG. The recursion-overhead clause is a **hedge**, not a result ("plausibly").

> "Worst-case time and space are Theta(V+E) and Theta(V) for both."

* Section 5.6.

## 10.2 The direct answer to the question

> **When does early-stopping DFS reduce cycle-detection work compared with indegree elimination, after preprocessing is included?**
>
> (1) Against *Kahn* it **never** does worse on edge reads, and is strictly ahead (by at least R) whenever Kahn removes any vertex that has an outgoing edge - because Kahn pays a mandatory E-sized pass plus removal.
> (2) *Early stopping itself* - reading fewer than E entries - happens only when the first grey edge arrives early in DFS order: it depends on the labelling and on where the cycle sits (3 reads vs 89 on the same graph), not on V.
> (3) When the cycle is late, absent or covers everything, DFS gains nothing beyond not preprocessing; worst-case bounds are the same for both.

## 10.3 Limitations (state them yourselves before you are asked)

1. **Eleven deterministic inputs.** Three structured families at three sizes, a six-vertex example and one challenge. **Nothing is claimed about random graphs** (and the brief forbids claiming a random average from one instance).
2. **One implementation of each method:** recursive DFS, FIFO Kahn, ascending orders, Python 3.13.18. Not iterative DFS, not other queue disciplines, not other languages.
3. **Counts hold for these counting rules.** Different rules (e.g. counting colour reads) give different numbers.
4. **Timing is secondary:** one machine, five runs, counter and trace-test overhead inside the timed region, first repeat often slower, sign-only support; the text describes the saved run.
5. **Theorems are derived, not measured.** The experiments confirm the implementations on 11 inputs; they do not prove the theorems.
6. **Small sizes (V <= 270).** Large-V behaviour (deeper recursion, cache effects) not examined.
7. **Process limitation (honesty):** the code, derivations, example and text were drafted with a GenAI assistant and audited by other agent instances; independent human re-derivation by the students is for you to do and attest.

## 10.4 What a stronger study would add (possible "what next?" answers)

* Random digraphs with many seeds (independent instances; all seeds saved) to say something about averages.
* A sweep of V with the challenge labelling to *measure* the Theta(V) setup term.
* An iterative DFS and a stack/priority-queue Kahn to test robustness of the conclusions.
* Larger V, repeated warm-up runs, pinned CPU, `gc.disable()` for cleaner timing.
* Counting colour/indegree-array accesses as well as adjacency entries.

**What each of you must be able to say**
**Abdul Rehman (S1):**

* Give the direct answer in three sentences (10.2) and say which sentence is theorem, which is measurement.
* State the limitations (10.3) 1-5 without being asked, and say why "whenever a cycle exists" is refuted.

**Umar Farooq (S2):**

* Explain "preprocessing matters" with numbers (Kahn 175 vs DFS 3 on the same graph; build 89 + removal 86).
* State limitations 4-7 (timing, theorems vs measurement, small V, the honest AI-assistance caveat) and what you would do next.


---

# Chapter 11 - Code walkthrough, file by file

> 🔹 Lead: Abdul Rehman (S1) — DFS, grey-edge rule, min/max relabelling (`dfs_cycle.py`, `labelling_study.py`)

> 🔸 Lead: Umar Farooq (S2) — Kahn, stopping criterion, independent checks (`kahn_cycle.py`, `verify.py`, `predictions.py`)

> 🤝 Joint — inputs, experiments, interpretation, conclusion (`generate.py`, `run_experiments.py`, `make_plots.py`, `reproduce_result.py`)

## 11.1 Map of the code folder

| File | Role | Lead | Key functions |
|---|---|---|---|
| `graph_io.py` | **supplied, unmodified** course helper (credited in `CREDITS.md`) | - | `build_directed`, `verify_topological` (used); `validate_stream`, `partition_labels`, `verify_scc` (not used in A1) |
| `dfs_cycle.py` | method `dfs` | Abdul | `dfs_has_cycle` with nested `visit` |
| `kahn_cycle.py` | method `kahn` | Umar | `kahn_has_cycle` |
| `generate.py` | writes the 11 inputs, manifest, generation settings | joint | `acyclic`, `long_cycle`, `late_cycle`, `relabel_late`, `W06`, `cases`, `main` |
| `predictions.py` | frozen predictions as closed forms | Umar | `predicted(case_id, method)`, `UNITS`, `DFS_METRICS`, `KAHN_METRICS` |
| `run_experiments.py` | runs both methods on all cases, writes results | joint | `main`, `counters` |
| `verify.py` | **independent** checker, writes `checks.csv` | Umar | `main`, `find_cycle`, `bfs_path`, `reach_sizes`, `succ_lists` |
| `labelling_study.py` | exhaustive V = 8 study | Abdul | `main` |
| `make_plots.py` | figures, plot data, `table_results.tex`, `numbers.tex` | joint | (script) |
| `reproduce_result.py` | recompute one case and compare with `measurements.csv` | joint | (script) |
| `requirements.txt` | `matplotlib==3.11.2` (only `make_plots.py`) | | |
| `slides_src/presentation.tex`, `numbers.tex` | Beamer source; numbers written by `make_plots.py` | joint | |

Only the standard library is used by the algorithms, the generator, the runner and the checker. matplotlib is imported only in `make_plots.py` [README, report §2].

## 11.2 `graph_io.py` (supplied)

What `build_directed(n, edges)` does, line by line:

1. Checks `n` is a positive integer.
2. For every edge `[u, v]`: exactly two endpoints; both integers in `[0, n)`; `u != v` (**no self-loops**); not seen before (**no duplicates**). Violations raise `ValueError`.
3. Appends `v` to `adj[u]`.
4. **Sorts every neighbour list ascending.**
5. Returns the list of lists.

It runs **once per case, outside measurement** (`run_experiments.py`). `verify_topological(adj, order)` returns True iff `order` is a permutation of all vertices in which every edge goes forward; it is used **only by the checker**. The file is byte-identical to the supplied course file [VERIFY_R1]. No cycle-detection code was supplied or used.

## 11.3 `dfs_cycle.py` (Abdul)

* Module-level: `sys.setrecursionlimit(10000)`; `WHITE, GREY, BLACK = 0, 1, 2`.
* `dfs_has_cycle(adj, trace=None)` returns `(has_cycle, stats)`.
  * `stats` keys: `edge_examinations`, `vertices_entered`, `peak_recursion_depth`, `state_init_entries`, `certificate_edge`.
  * `snapshot()` returns the colour string like `"GBGGGB"` (used only when tracing).
  * `visit(u, depth)`: sets grey, `vertices_entered += 1`, updates the peak depth (`depth` is passed down, root = 1), loops over `adj[u]`: counter first, then colour test; grey -> record `certificate_edge = [u, v]` and return True; white -> recurse and propagate True; black -> (trace only); after the loop sets black and returns False.
  * Outer loop `for root in range(n)`: if white and `visit(root, 1)` returns True -> return `(True, stats)` immediately.
* `trace` is `None` in all measured runs; with a list, `visit` appends the event dicts (`enter`, `edge`, `finish`) that become the saved traces.

Things to be able to say: *"counter before colour test"*, *"the three early-exit points"*, *"depth passed as a parameter so the root is 1"*, *"the grey set is the call stack"*.

## 11.4 `kahn_cycle.py` (Umar)

`kahn_has_cycle(adj, trace=None)` returns `(has_cycle, stats)` with keys `indegree_build_edge_reads`, `removal_edge_reads`, `total_edge_reads`, `vertices_removed`, `peak_queue_length`, `state_init_entries`. Structure: indegree array `[0]*n`; pass 1 double loop (counter then `indeg[v] += 1`); ascending seeding with peak update; `while queue:` loop with `popleft`, per-entry counter, decrement, enqueue at 0; `total = build + removal`; `has_cycle = removed < n`; trace events `indegrees_built`, `enqueue`, `dequeue`, `decrement`, `done`.

## 11.5 `generate.py` (joint)

* `acyclic(V)`: `[[i,i+1] for i in range(V-1)] + [[i,i+2] for i in range(V-2)]`.
* `long_cycle(V)`: `[[i,(i+1)%V] for i in range(V)]`.
* `late_cycle(V)`: `[[i,i+1] for i in range(V-4)] + [[V-3,V-2],[V-2,V-1],[V-1,V-3]]`.
* `relabel_late(V)`: applies `m(x) = x-(V-3)` if `x >= V-3` else `x+3` to every edge of `late_cycle(V)` (so for V = 90: 87,88,89 -> 0,1,2; chain i -> i+3).
* `W06`: the eight edges of the worked example.
* `cases()` builds the list of 11 `(case_id, family, V, edges, expected_cycle, recipe, role)`; `main()` validates each input with `build_directed`, writes `data/<id>.json`, `data/manifest.csv` (header `case_id,family,size_or_setting,input_file,parameters,seed`, seed blank) and `data/generation_settings.json` (expected cycle truth, recipe, role). **Deterministic**: no randomness anywhere, hence blank seeds. It prints `wrote 11 inputs, data/manifest.csv, data/generation_settings.json`.

## 11.6 `predictions.py` (Umar)

`predicted(case_id, method)` returns the frozen prediction dictionary: constants for `A1_W06` and the challenge, and closed forms in V for the three families (regex `A1_(ACY|CYC|LATE)_(\d{3})`). E.g. for ACY: `E = 2V-3`, DFS `{edge_examinations: E, vertices_entered: V, peak_recursion_depth: V}`, Kahn `{build: E, removal: E, total: 2E, removed: V, peak: 1}`. This file encodes the numbers of D01/D02 as code; it is *not* produced by running the algorithms.

## 11.7 `run_experiments.py` (joint)

For each manifest row it loads the JSON, calls `build_directed` (outside measurement), then for each method:

1. **Counter run** `fn(adj)` -> counters, `cycle`.
2. **Instrumented run** `fn(adj, trace=[])` -> the trace; an `assert` requires identical counters and certificate edge.
3. **Timing**: five times `t0 = perf_counter_ns(); fn(adj); t1 = ...`; records repeats `1..5` and `median = sorted(times)[2]`.
4. Writes `results/outputs/<case>_<method>.json` and, for `TRACED = {A1_W06, A1_CHAL_LATE_090_RELAB}`, the JSON and CSV traces.

At the end it writes `results/measurements.csv` (header `case_id,method,metric,value,unit,repeat`) and `results/environment.json` (`python 3.13.18`, `CPython`, platform, `machine x86_64`, `timer time.perf_counter_ns`, `repeats 5`). Output: `wrote 264 measurement rows, 22 outputs`.

## 11.8 `verify.py` (Umar) - how verification works

**Independence.** `verify.py` imports **neither `dfs_cycle` nor `kahn_cycle`** - only `graph_io` (`build_directed`, `verify_topological`), `predictions`, and the standard library. It recomputes cycle decisions with a **different algorithm**: BFS reachability from every vertex ("a cycle exists iff some vertex reaches itself through at least one edge"). It runs outside counters and timing and exits with status 1 if any check fails.

Functions:

* `succ_lists(n, edges)` - plain successor lists from the raw edge list.
* `bfs_path(s, src, dst)` - shortest path of length >= 1 (for `src == dst` a cycle through `src`); returns `None` if none.
* `reach_sizes(s)` - size of the reachable set from every vertex (including itself).
* `find_cycle(n, s)` - first vertex with `bfs_path(s, v, v)` non-empty.
* `main()` - for each manifest case and each method it reads `results/outputs/<case>_<method>.json` (the algorithms' output) and records the checks of Section 9.6.

**How the witnesses work.**

* *DFS cyclic case:* take `certificate_edge = [u, v]`; verify `(u,v)` is an input edge **and** find a BFS path `v ~> u` on real edges. Then `v ~> u -> v` is a real cycle, so the certificate is not a false alarm.
* *Kahn cyclic case:* take an independent cycle found by `find_cycle`; verify **none** of its vertices appears in `removal_order`.
* *Acyclic case, DFS side:* sort vertices by **descending reachable-set size** (ties by ID) and check that this order passes `verify_topological`. Why valid: in a DAG, if `u -> v` then `reach(u)` contains `reach(v)` and also `u` itself, while `u` is not in `reach(v)` (otherwise there would be a cycle), so `|reach(u)| >= |reach(v)| + 1`. Hence for every edge the tail has a strictly larger reachable set than the head and comes first in the order: a topological order exists, so the graph is acyclic.
* *Acyclic case, Kahn side:* the removal order itself passes `verify_topological`.
* *Prediction check:* compares every counter in the output with `predicted(...)`.

Output: `231 checks, 0 failed` (exit code 0).

## 11.9 `labelling_study.py` (Abdul)

Builds all `itertools.permutations(range(8))` labellings of the V = 8 structure (STRUCT edges `(0,1),(1,2),(2,3),(3,4)` path, `(5,6),(6,7),(7,5)` cycle), runs both algorithms on each through `build_directed`, asserts both report a cycle, tallies DFS reads, Kahn totals and peaks, tests the formula `3 + (V-4-k*)` against the measurement on every labelling (`formula_ok`), counts the fraction with `perm[0] < m` (path head below all cycle IDs) and with vertex 0 on the cycle, and writes `results/plot_data/labelling_study_v08.csv` and `results/labelling_study_v08_summary.json`. Runtime: 40320 runs of two algorithms on V = 8 - fast.

## 11.10 `make_plots.py` (joint)

Reads `measurements.csv`; writes `report/figures/fig1_edge_reads.pdf`, `fig2_challenge.pdf`; `results/plot_data/fig1_edge_reads_by_family.csv`, `fig2_challenge.csv`, `prediction_vs_measured.csv`, `timing_ns.csv`; `code/slides_src/numbers.tex` (macros like `\WdfsEx = 7`, `\LATEkahn = 535`); and `report/table_results.tex` (Table 1). Prints `plots + plot data written; mismatches: 0`. **Re-running it rewrites the report's table and the slide numbers.**

## 11.11 `reproduce_result.py` (joint)

`python3 code/reproduce_result.py <case_id>` loads `data/<case_id>.json`, builds adjacency, runs both algorithms, and for every non-time metric saved in `measurements.csv` prints `OK` or `MISMATCH` with recomputed vs saved values; exit 1 on mismatch. For `A1_CHAL_LATE_090_RELAB` and `A1_W06` it prints 12 lines each, all `OK`. This is the **"reproduce one report result"** command required by the brief.

## 11.12 How to run everything (from the ZIP root)

```
python3 code/generate.py            # data/*.json, manifest.csv, generation_settings.json
python3 code/run_experiments.py     # results/outputs, results/traces, measurements.csv, environment.json
python3 code/verify.py              # results/checks.csv (exit 1 if any check fails)
python3 code/labelling_study.py     # V=8 exhaustive study
pip install -r code/requirements.txt
python3 code/make_plots.py          # figures, plot_data, table_results.tex, numbers.tex
(cd report && pdflatex -interaction=nonstopmode -halt-on-error main.tex && pdflatex ... main.tex)
(cd code/slides_src && pdflatex ... presentation.tex && cp presentation.pdf ../../slides/presentation.pdf)
python3 code/reproduce_result.py A1_CHAL_LATE_090_RELAB
```

[README]. Expected one-line outputs: `wrote 11 inputs ...`; `wrote 264 measurement rows, 22 outputs`; `231 checks, 0 failed`; `plots + plot data written; mismatches: 0`.

> **Safety rule for the students:** do the full re-run in a **fresh directory** (unzip the final ZIP somewhere else). `run_experiments.py` overwrites the saved timing rows, outputs and `checks.csv` details; the counts stay identical but the saved timing and the report's timing sentences (1.01-1.32x, 0.37-0.75, 18.9) describe the **saved** run only. A fresh run may change them [README, VERIFY_R1 A3].

## 11.13 Data flow in one picture

```
generate.py ---> data/*.json + manifest.csv + generation_settings.json
                      |
run_experiments.py ---+--> results/outputs/*.json  results/traces/*  results/measurements.csv
                                   |                                         |
verify.py (independent) <----------+                                         |
   |  (reads data/ and outputs/, imports neither algorithm)                  |
   v                                                                         v
results/checks.csv                                       make_plots.py ---> figures, plot_data/*, table_results.tex, numbers.tex
                                                                                |
labelling_study.py ---> results/plot_data/labelling_study_v08.csv + summary     v
                                                                  report/main.tex, slides/presentation.tex
```

## 11.14 Reading one output JSON (A1_W06, dfs)

```
{"case_id": "A1_W06", "method": "dfs", "input_file": "data/A1_W06.json", "V": 6, "E": 8,
 "cycle": true, "instrumented_run_matches_counter_run": true,
 "counters": {"cycle": 1, "edge_examinations": 7, "vertices_entered": 6,
              "peak_recursion_depth": 4, "state_init_entries": 6},
 "units": {...}, "time_ns": {"repeats": [2622,1626,1482,1436,1405], "median": 1482, "unit": "ns"},
 "certificate_edge": [4, 2], "entry_order": [0, 1, 5, 2, 3, 4]}
```

Kahn's file has `removal_order` instead of `certificate_edge`/`entry_order` (W06: `[0]`).

## 11.15 Code questions you may be asked

* *"Show me where the edge read is counted."* DFS: first line inside `for v in adj[u]`. Kahn: first line inside each inner loop, in both passes.
* *"What does `visit` return and why?"* True = certificate found (propagates up); False = finished without certificate.
* *"Where is the certificate edge stored?"* `stats["certificate_edge"] = [u, v]` in the grey branch.
* *"What stops the outer loop?"* The `return True, stats` after `visit(root, 1)` returns True.
* *"Why is `trace` a parameter?"* So the same function produces counters (trace None, no overhead from building events) and traces (trace list); the second run must give identical counters.
* *"How is the median computed?"* `sorted(times)[REPEATS // 2]`, i.e. the third of five.
* *"Why does `verify.py` not import the algorithm files?"* Independence.

**What each of you must be able to say**
**Abdul Rehman (S1):**

* Walk through `dfs_has_cycle` and `labelling_study.py` and say what each prints; explain `peak_recursion_depth` (depth argument) and the three early exits.
* Explain `generate.py` recipes and the relabel mapping, and run `reproduce_result.py A1_CHAL_LATE_090_RELAB` live, reading each OK line.
* Say how a fresh-extract re-run differs from the saved timing.

**Umar Farooq (S2):**

* Walk through `kahn_has_cycle` and `verify.py` (independence, BFS reachability, witnesses, the descending-reachable-set topological order) and the 231 count.
* Explain `predictions.py` (closed forms; where they come from) and `run_experiments.py` (three kinds of run; median).
* Explain the data flow (11.13) and which files are generated by which script.


---

# Chapter 12 - The submission package explained

> 🤝 Joint — inputs, experiments, interpretation, conclusion

## 12.1 What you upload

Two files, with the actual assigned IDs [SR, brief p.3]:

* `CS5005_G15_A1_Report.pdf`
* `CS5005_G15_A1_Submission.zip`

The instructor must receive the report, the code and the actual datasets together - "not only a repository URL or screenshots". Upload through **Google Classroom**; its page decides the deadline, upload fields and which member uploads the shared files.

## 12.2 ZIP layout (81 entries in the built ZIP)

```
CS5005_G15_A1_Submission.zip           (the ZIP opens directly to these - no enclosing folder)
├── README.md
├── report/
│   ├── main.tex
│   ├── table_results.tex              (Table 1, generated by make_plots.py)
│   └── figures/ fig1_edge_reads.pdf, fig2_challenge.pdf
├── code/
│   ├── graph_io.py   (supplied, unmodified)      ├── dfs_cycle.py      ├── kahn_cycle.py
│   ├── generate.py   ├── run_experiments.py      ├── verify.py         ├── predictions.py
│   ├── labelling_study.py   ├── make_plots.py    ├── reproduce_result.py
│   ├── requirements.txt   ├── CREDITS.md
│   └── slides_src/ presentation.tex, numbers.tex
├── data/
│   ├── manifest.csv, generation_settings.json
│   └── A1_ACY_030/090/270.json, A1_CYC_030/090/270.json, A1_LATE_030/090/270.json,
│       A1_W06.json, A1_CHAL_LATE_090_RELAB.json     (11 inputs)
├── results/
│   ├── measurements.csv, checks.csv, environment.json, labelling_study_v08_summary.json
│   ├── outputs/   (22 files:  <case_id>_<method>.json)
│   ├── traces/    (8 files:   A1_W06_* and A1_CHAL_LATE_090_RELAB_*  x  dfs/kahn  x  json/csv)
│   ├── plot_data/ (5 csv: fig1_edge_reads_by_family, fig2_challenge, prediction_vs_measured,
│   │               timing_ns, labelling_study_v08)
│   └── analysis/  (9 files: D01-D04, M00, CHECK_R0 independent derivation, S1/S2 reviews,
│                   derivations_sha256.txt)
└── slides/ presentation.pdf
```

Excluded on purpose: virtual environments, `__pycache__`, `.aux/.log/.out` and other LaTeX intermediates [SR]. Verified absent in the ZIP [VERIFY_R2].

## 12.3 The three CSV schemas (headers are byte-exact requirements)

**`data/manifest.csv`** - one row per saved input:

```
case_id,family,size_or_setting,input_file,parameters,seed
A1_W06,worked_example,V=6,data/A1_W06.json,V=6;E=8;role=worked example;settings=data/generation_settings.json,
```

`seed` is blank because every input is deterministic. Eleven rows.

**`results/measurements.csv`** - one row per numeric observation (264 rows):

```
case_id,method,metric,value,unit,repeat
A1_W06,dfs,edge_examinations,7,edges,
A1_W06,dfs,time_ns,2622,ns,1
...
A1_W06,dfs,time_ns,1482,ns,median
```

`repeat` is blank for deterministic counts; `1..5` and `median` for timing.

**`results/checks.csv`** - one row per check (231 rows):

```
case_id,method,check,passed,details
A1_ACY_030,dfs,agrees_with_other_method,true,dfs=False vs kahn=False
```

`passed` is `true` or `false`; `details` gives the witness or the discrepancy.

## 12.4 Output JSON and trace formats

* `results/outputs/<case_id>_<method>.json`: `case_id, method, input_file, V, E, cycle, instrumented_run_matches_counter_run, counters{...}, units{...}, time_ns{repeats[5], median, unit}`; dfs adds `certificate_edge` and `entry_order`; kahn adds `removal_order`.
* `results/traces/<case>_<method>_trace.json|csv`: DFS events `enter` (depth, colour string), `edge` (target colour, type, running examinations), `finish`; Kahn events `indegrees_built`, `enqueue`, `dequeue`, `decrement` (before/after), `done`. (Chapter 7.7.)

## 12.5 README mapping: report item -> cases -> inputs -> results -> command

| Report item | Case IDs | Inputs | Result files | Command |
|---|---|---|---|---|
| §3 worked-example table | A1_W06 | `data/A1_W06.json` | `results/traces/A1_W06_*`, `results/outputs/A1_W06_*.json` | `python3 code/run_experiments.py` |
| Table 1 (counters, 11 cases) | all 11 | `data/*.json` | `measurements.csv`, `prediction_vs_measured.csv`, `report/table_results.tex` | `run_experiments.py`, then `make_plots.py` |
| Fig. 1 (edge reads vs V) | ACY/CYC/LATE x 30,90,270 | `data/A1_{ACY,CYC,LATE}_*.json` | `fig1_edge_reads_by_family.csv`, `fig1_edge_reads.pdf` | `make_plots.py` |
| §7.1/§7.2 timing sentences (no table) | all 11 | same | `timing_ns.csv`, `time_ns` rows | `run_experiments.py`, `make_plots.py` |
| Fig. 2 + §7.2 challenge | A1_LATE_090, A1_CHAL_LATE_090_RELAB | the two JSONs | `fig2_challenge.csv`, `results/traces/A1_CHAL_*` | `make_plots.py`; `reproduce_result.py A1_CHAL_LATE_090_RELAB` |
| §5 labelling extremes / §7.2 V=8 study | (supporting enumeration, not one of the 11) | generated in memory | `labelling_study_v08_summary.json`, `labelling_study_v08.csv` | `python3 code/labelling_study.py` |
| §7.1 "231 checks true" | all 11 | | `results/checks.csv` | `python3 code/verify.py` |

## 12.6 Member -> role -> files -> functions (README and Appendix A must agree)

| Member | Assigned role | Files | Functions |
|---|---|---|---|
| Abdul Rehman (26I-7828, S1) | implement/instrument DFS; derive small-example edge counts and min/max relabelling counts; justify the grey-edge rule | `code/dfs_cycle.py`, `code/labelling_study.py`; analysis: report §3 (DFS), §4 (grey edge), §5 (DFS, labelling extremes) | `dfs_has_cycle` (+ nested `visit`), `labelling_study.main` |
| Umar Farooq (26I-7832, S2) | implement/instrument Kahn; derive two-pass counts; justify the stopping criterion; independently check all cycle decisions | `code/kahn_cycle.py`, `code/verify.py`, `code/predictions.py`; report §3 (Kahn), §4 (stopping), §5 (Kahn) | `kahn_has_cycle`, `verify.main`, `find_cycle`, `bfs_path`, `reach_sizes`, `predicted` |
| joint | inputs, experiments, interpretation, conclusion | `code/generate.py`, `run_experiments.py`, `make_plots.py`, `reproduce_result.py`, `report/main.tex`, `slides/` | `acyclic`, `long_cycle`, `late_cycle`, `relabel_late`, `W06`, `run_experiments.main`, ... |

The README says: "**Planned vs actual:** the roles above are the planned ones from the brief. In this build the first drafts of all code, derivations and text were produced with an AI assistant (see report Appendix B); each student's actual personal work, re-runs and corrections are for them to state in Appendix A."

## 12.7 Appendix A and Appendix B: what they are, and what you must do

**Appendix A - Individual contributions** (outside the page limit). For each student: name, roll, **assigned role**, **actual technical work and any difference from the plan**, **joint-work items I must be able to explain**, **code evidence** (ZIP-relative paths and function names), **analysis evidence** (report sections, traces), **result evidence** (case IDs, files, personal checks), and **what I personally verified or corrected**.

In the current draft the AI wrote placeholders and flagged them:

* A banner: *"Status: draft prepared by the AI assistant from the saved files; no statement below is yet attested by the student. Each student must verify, correct to what they personally did, and delete this note and the TODO comments before upload."*
* About a dozen `% TODO-STUDENT-CONFIRM` comments (13 lines in the current `main.tex`).
* Visible sentences: "Differences from the plan: to be stated by the student", "Student 1 to complete after personally hand-tracing A1_W06 and re-running the checks", "Student 2 to complete after personally hand-tracing Kahn on A1_W06 and re-running the checks".

**Appendix B - GenAI and external assistance** (table): member, tool/source, affected parts and assistance, **personal verification or adaptation**. The draft already states the truth about the AI's role (all code, the six-vertex example, the frozen derivations, the report text, the slides **and this study guide** were generated by the assistant from the course specification; a separate assistant instance re-derived the predictions); the *"personal verification"* cells say "Student to state personally what was traced, re-run, corrected or rejected" and are for **you** to fill.

### How to fill them honestly (a template, not a claim)

For **each** TODO, write only things that are true after you have done them:

* *What I personally traced:* "I hand-traced DFS (Abdul) / Kahn (Umar) on A1_W06 and matched every event (the 15 DFS events of Chapter 7.2; the Kahn events of 7.3) against `results/traces/A1_W06_*`" - **only after you did**.
* *What I personally re-ran:* the exact commands and what they printed (e.g. "`python3 code/reproduce_result.py A1_W06`: 12 lines, all OK").
* *What I corrected or rejected:* e.g. a sentence you changed, a number you re-derived and agreed or disagreed with. If nothing: say so.
* *What I did not do:* say so; it is better than a false claim, and the examiner can ask.
* Keep the two students' entries **distinct** (the audit flagged identical joint-work claims as not distinguishing contributions [CHECK_R1 B1]).

Also fill in the README's "Planned vs actual" line accordingly.

## 12.8 Pre-upload checklist (Section 1.8 expanded)

1. Unzip the final ZIP into a **fresh** directory.
2. Run the README commands there: generate, run_experiments, verify (expect `231 checks, 0 failed`), labelling_study, make_plots (expect `mismatches: 0`), compile the report **twice**, compile the slides.
3. Run `python3 code/reproduce_result.py A1_CHAL_LATE_090_RELAB` (expect all `OK`).
4. Confirm Sections 1-8 = 8 pages (the last audit: Section 8 ends on page 8 with about 4 blank lines of slack [VERIFY_R2]); make your edits in the appendices only.
5. Delete the banner, the "to complete" sentences and all `% TODO-STUDENT-CONFIRM` comments; read the compiled PDF.
6. Each of you reads the final report and the supporting files.
7. Names on the files exactly `CS5005_G15_A1_Report.pdf` and `CS5005_G15_A1_Submission.zip`.
8. Upload on Google Classroom as the Classroom page instructs.

## 12.9 Known minor residuals (decide consciously; none changes a number)

These were left open by the last audit round [CHECK_R2]:

* Heading "Manually derived quantitative prediction" (report §3) while the text says "derived analytically, AI-assisted": make sure *you* can say what you did by hand.
* README "Cases" table says A1_W06 is "own design", `generate.py` says "hand-designed": the design was AI-assisted (Appendix B).
* "five fresh runs per method and case" - "fresh" means fresh state arrays per call within one process; GC is not disabled; repeat 1 is often slower.
* Fig. 1 caption does not say the "Kahn build only" markers lie under the DFS markers on ACY and LATE; Fig. 2's dotted "V = 90 state entries" label overlaps a Kahn bar.
* Slides: 8 frames in 5 minutes with time stamps on only two frames; frames 2-4 are dense; the slides do not show the `R + (E - ex)` identity or the full black-vertex lemma (the report does).
* Process: `work/decisions.md` D7 mentions agent logs that were only added later; `work/` is not in the ZIP.

**What each of you must be able to say**
**Abdul Rehman (S1):**

* List the ZIP's top-level folders and say where to find the DFS counters, the DFS trace for A1_W06, the labelling study results and the D01/D03 derivations.
* Say exactly what you did and did not do personally on Appendix A (once true), and what the draft says about the AI.
* Explain "planned vs actual".

**Umar Farooq (S2):**

* State the three CSV headers by heart and what each row is, and where each report table/figure is produced (12.5).
* Explain the checks file and the README commands; run the fresh-extract procedure.
* Say what Appendix B declares and what you personally verified.


---

# Chapter 13 - Viva preparation

> 🤝 Joint — inputs, experiments, interpretation, conclusion

How to use this chapter: cover the answer, say yours aloud, then compare. Answers are *model* answers: the facts are exact; the wording is yours. Each question is tagged with who should lead (**A** = Abdul, **U** = Umar, **J** = either) but **both of you must be able to answer all of them**.

If you do not know something: say what you do know, say how you would derive the rest, and never invent a number. "I would check `measurements.csv`" is a good answer; a made-up figure is not.

## 13.1 Group A - Orientation and definitions

**Q1 (J). What question does your investigation answer?**
When does early-stopping DFS reduce cycle-detection work compared with indegree elimination (Kahn), after Kahn's preprocessing is included?

**Q2 (J). Give the whole answer in one breath.**
On identical adjacency lists DFS reads at most E entries and Kahn at least E, so DFS never reads more; DFS reads fewer than E only when a grey edge appears before all entries are read, which depends on the labelling and where the cycle sits, not on V; Kahn's indegree pass is mandatory; worst case is Theta(V+E) for both.

**Q3 (J). What is a directed cycle and a DAG?**
A directed cycle is a path of length at least 1 from a vertex back to itself. A DAG is a directed graph with no directed cycle; equivalently one that has a topological order.

**Q4 (J). What is an adjacency list and why does it give "E entries"?**
For each vertex, the list of its out-neighbours, sorted ascending by `build_directed`. Each directed edge appears as exactly one entry in the list of its tail, so the lists have E entries in total.

**Q5 (J). What are V and E here?**
V = number of vertices (IDs 0..V-1), E = number of distinct directed edges; no self-loops or duplicates. Our core sizes are V = 30, 90, 270.

**Q6 (J). What is "work" in your study?**
Primary work = adjacency-entry reads (exact counts). State initialisation (V cells) is reported separately and is in the cost model. Time is secondary and noisy.

**Q7 (J). What is "preprocessing" for each method?**
For Kahn: the indegree array plus the mandatory pass that reads all E entries. For DFS: only the V-cell colour array, which matches Kahn's indegree array.

**Q8 (J). What exactly is your claim and what are its conditions?**
On identical adjacency lists, `DFS <= E <= Kahn`; strictly fewer than E only when a grey edge comes before all entries are read. Conditions: digraphs without self-loops, ascending root and neighbour orders, FIFO queue, cost = adjacency reads plus state entries, 11 saved inputs [report §1].

## 13.2 Group B - DFS

**Q9 (A). Explain white, grey, black.**
White = unseen; grey = `visit` started and not finished (on the call stack); black = finished. Grey vertices are exactly the active frames and form a path of tree edges.

**Q10 (A). Why does a grey target prove a cycle?**
The target v is on the active path `g_j -> ... -> g_k = u`; the entry `u -> v` closes `g_j -> ... -> g_k -> g_j`. In A1_W06 the grey path is 0,2,3,4 and `4 -> 2` closes 2,3,4.

**Q11 (A). Why does a cycle always produce a grey target?**
Let x be the first vertex of a cycle C to turn grey; all others are white, so a white path from x runs around C. Those vertices become descendants of x while x is grey; the predecessor of x on C scans its entry to x, which is grey. (Or the report's induction: a black successor must be a finished descendant, and the argument continues.)

**Q12 (A). Why is a black target not a certificate?**
Until the first certificate every vertex reachable from a finished vertex is black (when v finished, each target was white-and-finished, black, or grey - grey would have been a certificate). So a black v cannot reach the grey, unfinished u, and `u -> v` is on no cycle. Example: `reach(1) = {1,5}` does not contain 2.

**Q13 (A). Name the edge types and which is the certificate.**
Tree (white target), back (grey target; the certificate), forward (black descendant), cross (black elsewhere). Our trace labels forward and cross together as "forward/cross (not a certificate)".

**Q14 (A). What does "early stopping" mean in your code?**
Three things: `return True` in the grey branch; `if visit(v, depth+1): return True` in the recursion so every active frame returns without scanning more entries; and the outer root loop returns at once so later roots are never examined.

**Q15 (A). Where is `edge_examinations` incremented and why there?**
First line inside `for v in adj[u]`, before the colour test. The rule counts every adjacency entry read, even if the target is visited; so black targets and the certificate entry itself are counted.

**Q16 (A). What would break if the outer loop did not stop?**
The Boolean would still be True but DFS would go on examining other roots, so reads would no longer measure early stopping; on the challenge it would read more than 3.

**Q17 (A). Why is `edge_examinations <= E`?**
Each entry belongs to one vertex's list, each vertex is entered once, and a vertex's list is scanned once.

**Q18 (A). What are the depths for ACY_270 and LATE_270 and why?**
ACY_270: 270 (one chain of 270 nested frames). LATE_270: 267 = V-3 (the chain has V-3 vertices; the 3-cycle is entered later at depth only 3).

**Q19 (A). Why does DFS read exactly V entries on CYC?**
Each vertex has one entry; DFS descends V-1 white reads and the V-th read is `V-1 -> 0`, which is grey. The first grey edge is the last entry.

**Q20 (A). In A1_W06, which entry is never read and why?**
`0 -> 5`: DFS stops at `4 -> 2` (read 7) before returning to vertex 0 to scan its third entry.

**Q21 (A). DFS worst-case time and space?**
Time Theta(V+E) (acyclic input, or cycle found last); space Theta(V): colours plus up to V frames.

**Q22 (A). Why does DFS read all E entries on every DAG?**
No grey target can exist, so it never stops early; every vertex is eventually entered (outer loop) and every list scanned once: ex = E.

**Q23 (A). Does your DFS find the *shortest* cycle?**
No. It finds *a* cycle: the first grey edge in its scanning order. Our code records the certificate edge `[u, v]`; the cycle is the stack path from v to u plus that edge (the independent checker finds its own witness cycle by BFS).

**Q24 (J). Why an outer loop over roots?**
Parts of the graph may be unreachable from vertex 0 (e.g. the 3-cycle in LATE is a separate component); without the loop we would miss it.

**Q25 (A). What is the certificate edge in the challenge?**
`[2, 0]`: root 0, then 1, 2, and `2 -> 0` is grey [out `A1_CHAL_LATE_090_RELAB_dfs.json`].

## 13.3 Group C - Kahn

**Q26 (U). Describe Kahn's algorithm as implemented.**
Pass 1: for every entry `indeg[v] += 1` (E reads). Seed a FIFO queue with the zero-indegree vertices ascending. Pass 2: dequeue u, for each entry of u read it, decrement the target, and enqueue the target exactly when its indegree becomes 0. `cycle = removed < V`.

**Q27 (U). Prove `cycle <=> removed < V`.**
(=>) The first removed vertex c of a cycle would still have its cycle predecessor unremoved, so `in(c) >= 1`, contradicting that vertices are dequeued only at `in = 0`; so no cycle vertex is removed. (<=) If the queue empties with a non-empty unremoved set S, each v in S has `in(v) >= 1`, hence a predecessor in S; walking predecessors in finite S repeats a vertex, giving a cycle.

**Q28 (U). Why is each vertex enqueued at most once?**
Its indegree only decreases, one per removed in-edge, so it can become 0 only once; seeds have indegree 0 from the start and receive no decrements.

**Q29 (U). Why can Kahn not stop early?**
A vertex's indegree is known only after every entry in the whole graph has been read, so no removal can start before all E reads are done. In CYC it reads all V entries and finds nothing to remove.

**Q30 (U). Define build reads, removal reads and total.**
Build = one per entry in pass 1 (always E). Removal = one per entry of each dequeued vertex (= sum of out-degrees of the removed vertices, R). Total = E + R.

**Q31 (U). Why `vertices_removed = 0` and `peak_queue_length = 0` on CYC?**
Every indegree is 1: no source exists, nothing is ever enqueued, so nothing is removed and the peak (measured after enqueues) stays 0.

**Q32 (U). In A1_W06 why are 1 and 5 not removed although they are not on the cycle?**
Vertex 1 has the in-edge `2 -> 1` from the cycle vertex 2; vertex 5 depends on 1. Both stay at indegree 1 after vertex 0 is removed.

**Q33 (U). Why does Kahn read exactly 2E on any DAG?**
Every vertex gets removed, so removal reads = sum of all out-degrees = E; total = E + E.

**Q34 (U). What is `peak_queue_length` precisely?**
The maximum queue length measured right after any enqueue, including the initial seeding; 0 if nothing was enqueued. It is 1 for ACY, LATE, CHAL and W06; 0 for CYC.

**Q35 (U). Kahn's costs?**
Theta(V) state init, Theta(E) mandatory pass 1, Theta(V + R) pass 2; Theta(V+E) on every input; space Theta(V).

**Q36 (U). What does Kahn's removal order give you?**
A topological order of the removed vertices; for a DAG a full topological order. The checker verifies it with the supplied `verify_topological` and checks that every in-neighbour of a removed vertex was removed earlier.

**Q37 (U). Is Kahn's count label-invariant? Why?**
Yes. Build = E; the removed set (vertices with no cycle among their ancestors) and its out-degree sum R are properties of the graph structure, unchanged by renaming. Only the initial queue content changes.

**Q38 (U). What does `V - removed` represent?**
The number of vertices that have a cycle among their ancestors: the cycle plus everything reachable from it. W06: 6 - 1 = 5; LATE: 3; CYC: V.

## 13.4 Group D - Cost, complexity and fairness

**Q39 (J). Are the worst-case bounds different?**
No: both Theta(V+E) time, Theta(V) space.

**Q40 (A). Why is early stopping "not a better worst-case bound"?**
On acyclic inputs, or when the cycle is found last, DFS reads all E. Early stopping is an input-dependent saving of the E term only.

**Q41 (J). Prove DFS <= E <= Kahn.**
DFS reads each entry at most once (`<= E`); Kahn reads all E in pass 1 and R >= 0 more.

**Q42 (J). When does DFS equal Kahn's total?**
Iff DFS reads all E entries and R = 0 (Kahn removes no vertex with an outgoing entry), e.g. the long cycle (V = E = 270).

**Q43 (J). Explain `Kahn_total - DFS = R + (E - ex)`.**
Because `Kahn_total = E + R`. R is what DFS saves by not preprocessing/removing; `E - ex` is what it saves only by stopping early. W06: 11 - 7 = 3 + 1; challenge: 175 - 3 = 86 + 86.

**Q44 (J). How much of the challenge gap is due to early stopping?**
86 of 172. On LATE_090 (original labelling) all 86 of the gap is R and 0 is early stopping.

**Q45 (U). Explain `V + 3 = 93` versus `V + 89 + 86 = 265`.**
In the unit cost model (one entry read or one array-cell write = 1) DFS pays 90 setup + 3 reads, Kahn pays 90 setup + 89 build + 86 removal. It is a model, not a measurement; the measured time ratio is 18.9, because CPython's array fill is a single C call and fixed per-call costs matter at ~1 microsecond.

**Q46 (U). Why do constant reads still leave Theta(V) work?**
The colour array of V cells is allocated and filled before the first read, so DFS total is at least V + 3, never O(1); early stopping cuts only the E term.

**Q47 (J). What if Kahn's indegree pass were not counted?**
Kahn would look cheaper on CYC (0 vs 90 at V = 90) and LATE (86 vs 89), tie on ACY (177), and lose only on the challenge (86 vs 3). That is why "after preprocessing is included" matters.

**Q48 (J). What makes the comparison fair?**
Same adjacency object, same orders, one read = 1 unit in both, setup reported separately and in the cost model, same language and machine, no library routines, verification outside measurement, time includes setup but not I/O.

**Q49 (A). Could the recursion overflow?**
CPython's default recursion limit is about a thousand frames; we set 10000 because V = 270 needs about 275 frames. For much larger V one would use an iterative DFS.

**Q50 (J). What do `state_init_entries` mean and is it counted in edge reads?**
V for both (colour or indegree array). It is not an adjacency read, so not in edge counts; it is in the cost model and the timed region.

## 13.5 Group E - Experiments and results

**Q51 (J). Why these three families?**
Acyclic (no certificate exists), long cycle (certificate is the last entry), late small cycle (certificate after a long chain): they separate the three regimes - no early stop possible, no gain possible, gain depends on labelling.

**Q52 (J). Why V = 30, 90, 270?**
They are the required core sizes of the brief (factor 3 each) [SR / GRAPH_SPEC].

**Q53 (J). What is A1_W06's role, and is it the challenge?**
It is the six-vertex worked example only (acyclic branch + cycle, black edge `2->1`, unread `0->5`). The challenge is a separate input, `A1_CHAL_LATE_090_RELAB`.

**Q54 (J). How do you know the predictions were made before the code?**
D01-D04 were hashed with SHA-256 at 17:18:32Z when `submission/code/` was empty (list in `results/analysis/derivations_sha256.txt`); a header-time typo is explained in the erratum M00; a separate agent re-derived all numbers without seeing them.

**Q55 (J). What does "132/132 match" prove and not prove?**
It shows that the code reproduces what the hand analysis predicted for these 11 inputs (22 cycle bits, 22 state sizes, 88 counters). It does not prove the theorems for all graphs, nor anything about random graphs, nor timing.

**Q56 (U). What are the 231 checks and why are they trustworthy?**
Nine universal checks on each of 22 method-case outputs plus witness checks; the decision is recomputed by BFS reachability, the DFS certificate is checked to close a real cycle, Kahn's removed set is checked to avoid an independent cycle, acyclic outputs pass `verify_topological`. `verify.py` imports neither algorithm file.

**Q57 (J). Read LATE_270 from Table 1.**
V = 270, E = 269; DFS 269 reads, 270 entered, depth 267; Kahn build 269, removal 266, total 535, removed 267, peak queue 1.

**Q58 (J). What does the timing show?**
DFS median below Kahn in all six acyclic and late cases but only by 1.01-1.32x (read ratio about 2), with overlapping repeat ranges at V = 270 (so only the sign); Kahn faster on CYC (0.37-0.75) at equal reads; on the challenge Kahn/DFS = 18.9. Nothing beyond this machine.

**Q59 (J). Why is Kahn faster on CYC in time although reads are equal?**
Plausibly per-frame recursion cost in CPython versus Kahn's tight loop, and Kahn's removal loop being empty; it is an untested hypothesis.

**Q60 (J). Why five repeats and a median, and why is time secondary?**
The brief makes timing optional; five fresh calls plus median reduce noise but the inputs are tiny, the runtime is interpreted and counter overhead is inside the timed region; counts are exact.

**Q61 (J). If you re-run, what changes?**
Timing rows and text derived from them (1.01-1.32, 18.9) change; counters, outputs' counters and checks do not. An audit re-run gave LATE_090 and LATE_270 ratios of 0.88 and 0.97, so even the sign is fragile.

**Q62 (J). How would you reproduce one result?**
`python3 code/reproduce_result.py A1_CHAL_LATE_090_RELAB` recomputes both methods from the saved input and compares every counter with `measurements.csv` (all lines print OK).

**Q63 (J). What is in the manifest and why is `seed` blank?**
One row per input: `case_id,family,size_or_setting,input_file,parameters,seed`; all inputs are deterministic recipes, so the seed is blank.

**Q64 (U). What does the Fig. 1 show?**
Edge reads versus V for the three families: Kahn total, Kahn build only, DFS. ACY: DFS 537 vs Kahn 1074 at V = 270; CYC: 270 vs 270; LATE: 269 vs 535. Kahn-build markers lie under DFS markers on ACY and LATE (both equal E).

**Q65 (J). What is in a trace and which cases have traces?**
W06 and the challenge, both methods, JSON and CSV: DFS colour/edge events; Kahn queue/indegree events.

**Q66 (J). What do `entered` and `removed` tell you?**
DFS entered counts how many vertices DFS touched (3 in the challenge, 90 in LATE_090); Kahn removed counts how many vertices were peeled (87 in LATE_090 and the challenge, 0 on CYC).

## 13.6 Group F - Labelling and the challenge

**Q67 (A). Describe the challenge and its result.**
Relabel LATE_090 so the 3-cycle has IDs 0,1,2 and chain vertex i becomes i+3, on every edge; V = 90, E = 89 unchanged. DFS drops from 89 to 3 reads; Kahn stays at 175.

**Q68 (A). Why does the Boolean not change?**
Relabelling is an isomorphism; cycle existence is invariant under renaming.

**Q69 (A). Why does Kahn's 175 not change?**
Build = E = 89; the removed set (87 chain vertices) and its out-degree sum 86 are structural; only the initial queue changes (vertex 3 instead of 0).

**Q70 (A). Which claim does the challenge refute?**
"Early stopping saves work whenever a cycle exists": the saving depends on where the cycle sits in DFS order.

**Q71 (A). What are the minimum and maximum DFS reads over labellings of the late-cycle structure?**
Minimum 3, maximum V-1 = E; every value in between occurs.

**Q72 (A). When is the maximum attained?**
Iff the path head's ID is below every cycle ID (e.g. the recipe labelling).

**Q73 (A). When is the minimum attained?**
Iff no non-sink path vertex has an ID below the smallest cycle ID. Vertex 0 on the cycle is sufficient (the challenge), but not necessary (the sink labelled 0 also works).

**Q74 (A). Give the formula.**
`reads = 3 + (V - 4 - k*)` where k* is the first path position whose ID is below the smallest cycle ID, and `reads = 3` if there is none.

**Q75 (A). What happened in the V = 8 study?**
All 40320 labellings: DFS reads 3, 4, 5, 6, 7 for 17280, 2880, 4032, 6048, 10080 labellings; max for 1/4; reads = 3 for 3/7; vertex 0 on the cycle in 3/8; Kahn total 11 for all; formula matches every labelling.

**Q76 (A). Why 3/7 and not 3/8 for the minimum?**
3/8 is only the fraction with vertex 0 on the cycle. The minimum holds whenever the smallest ID among the V-1 vertices (non-sink path vertices plus cycle) is on the cycle: probability 3/(V-1) = 3/7 at V = 8.

**Q77 (A). Why is P(max) = 1/4 for every V?**
The head p0 must be the smallest among the four vertices {p0, c0, c1, c2}: 1/4.

**Q78 (A). Can relabelling ever help DFS on CYC?**
No: each vertex has out-degree 1, so any entry point walks the whole cycle; reads = V always.

**Q79 (A). Can relabelling change Kahn's total on LATE?**
No: 2V-5 for every labelling (175 at V = 90, 11 at V = 8).

**Q80 (A). Give a V = 8 labelling with 5 reads.**
`perm = [2,3,0,4,5,1,6,7]` (path IDs 2,3,0,4,5; cycle IDs 1,6,7): ID 0 is p2, reads p2->p3, p3->p4 (2 reads), then the cycle (3 reads) = 5.

## 13.7 Group G - What if ... (variants)

**Q81 (J). What if DFS were iterative?**
With an explicit stack of (vertex, next index) it reads entries in the same order and has the same counts; its depth is the stack size; it avoids RecursionError. Our study tested only the recursive version (report: "no iterative DFS"). A naive version that pushes all neighbours at once would count differently and loses the grey-path property.

**Q82 (U). What if Kahn used a stack instead of a queue?**
The cycle decision, the removed set, the build reads and the removal reads are unchanged (R depends only on the removed set); removal order and peak container size may change. On our families at most one vertex is ever available (ACY, LATE) or none (CYC), so the peak would stay 1 or 0 by the same argument. Not run in the study.

**Q83 (A). What if neighbours were scanned in descending order?**
DFS reads can change because the order of discovery changes. A1_W06 with descending neighbour lists would read 5 entries instead of 7 (recomputed in a scratch session with the project code; not in the package: `0->5, 0->2, 2->3, 3->4, 4->2`). Kahn's counts are unchanged. On any DAG DFS still reads E. In LATE and the challenge it makes no difference (out-degree <= 1).

**Q84 (J). What if the graph had self-loops?**
DFS: the entry `u -> u` finds u grey immediately, a 1-cycle certificate; Kahn: u's indegree includes itself, so it is never removed. Both stay correct and the soundness proof works with `j = k` allowed; our model excludes self-loops (`build_directed` rejects them), as the brief requires.

**Q85 (J). What if the graph were undirected?**
Each edge appears twice (`u->v` and `v->u`); plain DFS would see the tree edge back to the parent as grey and report a false cycle, so you must skip the parent edge (by edge identity if multi-edges are allowed); a cycle then exists iff DFS meets a visited vertex that is not the parent. The Kahn analogue is peeling degree-1 vertices. The entry count doubles. Not studied here.

**Q86 (J). What if the graphs were random?**
We claim nothing: eleven structured deterministic inputs. For random graphs you need many independent seeds saved, then report distributions; one generated input does not characterise a distribution [SR].

**Q87 (J). What if the graph were stored as an adjacency matrix?**
Finding the neighbours of a vertex costs V per row, so DFS and Kahn become Theta(V^2); our unit "adjacency entry read" would no longer mean the same thing.

**Q88 (A). What if DFS used just "visited / unvisited" (two colours)?**
It would report a false cycle on every acyclic input: ACY has V-2 black reads (28, 88, 268). Black targets are not certificates.

**Q89 (A). What if DFS counted only reads of white targets?**
ACY would show V-1 (29, 89, 269) instead of 2V-3 and the comparison with Kahn (which counts every entry) would be unfair.

**Q90 (A). What if DFS started only from vertex 0?**
It would miss cycles in other components: LATE has its 3-cycle in a separate component and would be reported acyclic. That is why the outer loop exists.

**Q91 (J). What if edges were duplicated?**
Not allowed (`build_directed` rejects duplicates). If allowed, every duplicate entry would be read and counted by both methods, and Kahn's indegree would count it twice.

**Q92 (J). What if Kahn used a min-heap (priority queue)?**
Same decision, same removed set, same reads; different removal order (the A2 variant of the course).

**Q93 (J). What if there are several cycles?**
DFS stops at the first grey edge it meets; Kahn leaves every vertex that has a cycle among its ancestors unremoved.

**Q94 (A). Can you extract the cycle?**
From DFS: the stack path from v to u plus the certificate edge `u -> v`. Our code records only the certificate edge; the independent checker finds a witness cycle by BFS.

**Q95 (J). What if V were one million?**
Recursive DFS would exceed Python's stack limits; iterative DFS would be needed; memory is Theta(V+E) for both. Not tested.

**Q96 (J). What if the graph has V = 1?**
DFS enters 0, no reads, no cycle. Kahn: indegree 0, queue [0], removed 1 = V, no cycle. (`build_directed` requires V >= 1.)

## 13.8 Group H - Honesty and process

**Q97 (J). Did you use AI? What did it do and what did you do?**
Say it plainly: a GenAI assistant produced the first drafts of all code, derivations, the six-vertex example, the report text, slides and this guide; separate agent instances audited the package. Then say, truthfully, what *you* personally did after that: traced, re-ran, corrected, rejected (Appendix A/B). Never claim more.

**Q98 (J). The predictions were "derived by hand" - by whom?**
Drafted by the assistant and frozen before coding; the report says "derived analytically, AI-assisted". You may say you derived them yourself only if you re-derived them (hand-traced W06, closed forms) - and say which.

**Q99 (J). Which results did you personally verify?**
(Fill in truthfully.) Candidates: hand traces of W06, `reproduce_result.py`, `verify.py`, the V = 8 study, the closed forms.

**Q100 (J). What is the freeze erratum?**
The D01-D04 headers contain typed freeze times (17:20-17:35Z) that are wrong; the authoritative record is the SHA-256 list at 17:18:32Z (code folder still empty); the erratum M00 explains this and the files were deliberately not edited.

**Q101 (J). What are your report's weaknesses?**
Eleven deterministic inputs; one implementation each; timing sign-only and fragile; theorems derived not measured; AI-assisted drafting; Sections 1-8 at the 8-page limit.

**Q102 (J). What would you do with more time?**
Random graphs with many saved seeds, an iterative DFS and stack/priority Kahn, a V-sweep on the challenge labelling to measure the Theta(V) setup, counting colour/indegree accesses, cleaner timing (warm-up, GC off).

**Q103 (J). Who did what?**
Planned: Abdul - DFS, small-example counts, min/max relabelling, grey-edge rule; Umar - Kahn, two-pass counts, stopping criterion, independent checks; joint - inputs, experiments, interpretation, conclusion. Actual personal work: as written in your own Appendix A.

**Q104 (J). Where is the independent re-derivation?**
`results/analysis/CHECK_R0_independent_derivations.md`; produced by an agent instance instructed not to read D01-D04, using only the brief and the spec; it agrees on every number.

**Q105 (J). Why do you cite no AI as a source?**
Sources are Sedgewick and Wayne (Algorithms, 4th ed., §4.2), CLRS (the DFS chapter: Lemma 22.11 / Theorem 22.12 as cited in the report), Kahn (CACM 1962), and the course-supplied `graph_io.py`. The AI assistance is declared in Appendix B, not cited as an authority.
*Caution (unverified; I had no access to the book): those CLRS numbers are the numbering of the 3rd edition, where DFS is chapter 22; I believe the 4th edition places elementary graph algorithms in chapter 20. The report says "4th ed., ch. 22". Open your copy and check the edition and numbers you cite; if unsure, say "the CLRS chapter on depth-first search, the theorem that a digraph is acyclic iff DFS yields no back edge".*

---

## 13.9 Common traps (read twice)

1. **"Visited again means cycle."** Only **grey**.
2. **"DFS is faster."** Reads: never more; worst case equal; early stopping only if the cycle is early.
3. **"Early stopping always saves work."** Refuted: 89 vs 3 on the same graph.
4. **"Kahn's removed < V counts the cycle length."** It counts everything blocked.
5. **Forgetting Kahn's pass 1** ("after preprocessing is included").
6. **3/8 vs 3/7** and **1/4**: say which statement each belongs to.
7. **99 vs 132.** 132 is right.
8. **Saying time medians "follow the reads".** They do not: 1.01-1.32x at a read ratio of 2; reversed on CYC; 18.9 vs the 2.85 model.
9. **Claiming something about random graphs.** No.
10. **"I derived it by hand"** without having done it.
11. **Confusing the worked example and the challenge.** W06 is not the challenge.
12. **Saying DFS depth = V** (LATE: V-3; challenge: 3).
13. **Quoting time numbers as if they were reproducible.** They describe the saved run.
14. **Counting the root's `color == WHITE` test or the colour fill as edge reads.** Neither is.
15. **Thinking a bigger V means bigger early-stopping savings.** The saving depends on order, not V.

## 13.10 The five-minute talk (matches `slides/presentation.pdf`, 8 frames)

Source of the roles: the frame headers in `code/slides_src/presentation.tex` ("Umar opens (0:00-0:30)", "Abdul: DFS trace / Umar: Kahn trace", "Abdul: grey-edge rule / Umar: stopping criterion", "Umar", "Umar: families / Abdul: labelling", "Abdul", "Abdul concludes (4:30-5:00)"). Speaking speed: about 130 words per minute. Total about 5:00.

| Frame | Slide title | Time | Speaker | Content |
|---|---|---|---|---|
| 1 | Title | - | - | (skip: start talking as the title shows) |
| 2 | Question and claim | 0:00-0:35 | **Umar** | question, claim, what is counted, evidence |
| 3 | Worked example A1_W06 | 0:35-1:30 | **Abdul** (DFS) then **Umar** (Kahn) | traces |
| 4 | Why it is correct | 1:30-2:20 | **Abdul** (grey rule) then **Umar** (stopping criterion) | proofs |
| 5 | Costs | 2:20-2:55 | **Umar** | table, DFS <= E <= Kahn, 90+3 vs 90+89+86 |
| 6 | Results: nine core cases | 2:55-3:40 | **Umar** (families) then **Abdul** (labelling teaser) | Figure 1 |
| 7 | Challenge | 3:40-4:30 | **Abdul** | 89 -> 3, 175 -> 175, min/max, V = 8 |
| 8 | Answer | 4:30-5:00 | **Abdul** | conclusion and limits |

Approximate speaking time: Umar 2:25, Abdul 2:35 - both carry technical content.

### Script

**Frame 2 - Umar (0:00-0:35).** "Our question: when does early-stopping DFS reduce cycle-detection work compared with Kahn indegree elimination, preprocessing included? Our claim, which we tested: on the same adjacency lists DFS reads at most E entries and Kahn at least E. DFS goes below E only if a grey edge shows up early, which depends on the labelling, not on V. We count every adjacency entry read, even to visited vertices; array setup is reported separately. Evidence: eleven saved inputs, exact counters, predictions frozen before coding, and an independent verifier with 231 checks, all true."

**Frame 3 - Abdul (0:35-1:05), then Umar (1:05-1:30).**
*Abdul:* "Worked example A1_W06: six vertices, eight edges, a cycle 2-3-4 and an acyclic branch 0, 1, 5. DFS goes 0, 1, 5 and finishes them black. Then 0 to 2. The edge 2 to 1 hits a *black* vertex: no certificate. Then 2 to 3, 3 to 4, and 4 to 2 hits a *grey* vertex: stop. Seven reads of eight; the edge 0 to 5 is never read. Entered six, depth four."
*Umar:* "Kahn: pass one reads all eight entries and gives indegrees 0, 2, 2, 1, 1, 2. Queue is just vertex 0. Dequeue it: three removal reads, nothing reaches zero, the queue is empty. Removed one is less than six, so a cycle. Total eleven reads. Predicted before running: seven and eight plus three, and it matched."

**Frame 4 - Abdul (1:30-1:55), then Umar (1:55-2:20).**
*Abdul:* "Why the grey-edge rule is correct. The grey vertices are exactly the recursion path. An edge to a grey vertex closes a cycle, so there are no false alarms. If a cycle exists, its first vertex to turn grey reaches its predecessor while it is still grey, so a certificate appears. A black vertex is finished: before any certificate everything reachable from it is black, so it cannot reach the unfinished vertex; no cycle."
*Umar:* "Kahn: a vertex is removed only when all its predecessors are removed. The first removed vertex of a cycle would still have an unremoved predecessor, so no cycle vertex is ever removed. If we get stuck with a leftover set, each vertex in it has a predecessor in it, so walking back gives a cycle. Hence cycle if and only if removed is less than V. Each vertex is dequeued at most once and each entry read once, so it terminates."

**Frame 5 - Umar (2:20-2:55).** "Costs. DFS: Theta of V setup plus the reads before the first grey edge; worst case Theta of V plus E. Kahn: V setup, a *mandatory* pass over all E entries, and removal; Theta of V plus E on every input. So DFS at most E, at most Kahn. Kahn cannot stop early, because indegrees are known only after all entries are read. Early stopping is an input-dependent saving of the E term, not a better worst case. Even three reads leave V setup: on the challenge, ninety plus three for DFS against ninety plus eighty-nine plus eighty-six for Kahn - that is the cost model, not a timing."

**Frame 6 - Umar (2:55-3:20), then Abdul (3:20-3:40).**
*Umar:* "Results for V equals 270. Acyclic: DFS 537, Kahn 1074 - no grey edge, so DFS reads E and Kahn reads twice. One long cycle: 270 against 270, a tie. Late small cycle: 269 against 535 - roots ascend, so DFS crosses the chain first. All 132 counter values equal the frozen predictions. Timing is secondary: only the sign is supported, and recursion overhead can make Kahn faster at equal reads."
*Abdul:* "In the late-cycle family the cycle sits at the high IDs, so DFS meets it last. What if we change the labelling? That is the challenge."

**Frame 7 - Abdul (3:40-4:30).** "Challenge: the same graph, V ninety, E eighty-nine, but the cycle relabelled to IDs 0, 1, 2. Root 0 is now on the cycle, so DFS reads three entries, 0 to 1, 1 to 2, 2 to 0 grey. Before: eighty-nine. Kahn: one hundred seventy-five before and after - its reads do not depend on labels. Same graph, same Boolean, only the order meets the cycle first. Over all labellings of this structure the minimum is three and the maximum is E equals V minus one; we checked it exhaustively at V equals eight, forty thousand three hundred twenty labellings, every value three to seven occurs."

**Frame 8 - Abdul (4:30-5:00).** "Answer. DFS never reads more than Kahn; Kahn's indegree pass is mandatory preprocessing. DFS beats E only when the first grey edge appears early, which is order and labelling, not size. For a late, absent or all-covering cycle there is no saving beyond not preprocessing: a tie on the long cycle, half of Kahn on acyclic input. Worst case is Theta of V plus E for both. Limits: eleven deterministic inputs, Python timings on one machine, nothing about random graphs."

*(If the examiner interrupts early, the slides' last bullet and your Q&A answers carry the rest.)*

### Rehearsal rules

* Do the talk at least three times with a timer; Umar must not run over frame 2, Abdul must keep the challenge to 50 seconds.
* Each of you should be able to give the other's frames from memory (the examiner may ask either of you anything).
* Put no number on a slide you cannot source: all numbers on the slides come from `numbers.tex`, generated from the results.

**What each of you must be able to say**
**Abdul Rehman (S1):**

* Answer Groups B and F (DFS and labelling) fluently and Groups A, C, D, E at least at the level of the model answers.
* Deliver frames 3 (DFS half), 4 (grey rule), 6 (labelling teaser), 7 and 8 within time.
* Explain every "what if" in Group G for DFS (iterative, neighbour order, two colours, only root 0, self-loops, undirected).

**Umar Farooq (S2):**

* Answer Groups C, D and E fluently and Groups A, B, F at least at the level of the model answers.
* Deliver frames 2, 3 (Kahn half), 4 (stopping criterion), 5 and 6 (families) within time.
* Explain every "what if" for Kahn (stack/heap queue, self-loops, several cycles, duplicate edges) and the honesty answers (Group H).


---

# Chapter 14 - Glossary and one-page cheat sheet

> 🤝 Joint — inputs, experiments, interpretation, conclusion

## 14.1 Glossary

| Term | Meaning in this project |
|---|---|
| **A1_W06** | the six-vertex worked example (V=6, E=8); not the challenge |
| **A1_CHAL_LATE_090_RELAB** | the challenge: LATE_090 with the cycle relabelled to IDs 0,1,2 and chain `i -> i+3` |
| **acyclic** | no directed cycle (a DAG) |
| **adjacency entry** | one element of one adjacency list = one directed edge; reading it = 1 unit of edge work |
| **adjacency list** | for each vertex the sorted list of its out-neighbours (`build_directed`) |
| **back edge** | DFS entry whose target is grey; the cycle certificate |
| **black** | DFS state: finished |
| **certificate (edge)** | the grey-target entry `[u, v]` at which DFS stops; saved as `certificate_edge` |
| **closed form** | formula in V for a family's counter (e.g. ACY DFS = 2V-3) |
| **cost model** | one adjacency read or one array-cell write = 1 unit |
| **counter** | a number the code increments in the loops (e.g. `edge_examinations`) |
| **cross edge / forward edge** | entry to a black target (finished elsewhere / a finished descendant); not a certificate |
| **cycle (directed)** | path of length >= 1 from a vertex to itself; also the Boolean output (1/0) |
| **DAG** | directed acyclic graph |
| **depth (`peak_recursion_depth`)** | max live `visit` frames, root = 1 |
| **E** | number of distinct directed edges |
| **early stopping** | stopping all DFS work, including the root loop, at the first grey edge |
| **edge examination / edge read** | one read of one adjacency entry (before the colour test in DFS) |
| **ex** | shorthand for DFS `edge_examinations` |
| **FIFO** | first-in-first-out queue (`collections.deque`) |
| **frozen prediction** | hand-derived expected counters written and SHA-256-hashed before any code (D01-D04) |
| **grey** | DFS state: active (on the call stack) |
| **grey-edge rule** | an entry to a grey vertex proves a cycle; to a black vertex does not |
| **indegree** | number of in-edges (from unremoved vertices, in Kahn) |
| **independent verification** | `verify.py`: decisions by BFS reachability, witnesses, topological checks; imports neither algorithm |
| **isomorphism** | a renaming of vertices preserving edges; cycle existence is invariant |
| **k\*** | first path position (from the head) whose ID is below the smallest cycle ID |
| **Kahn elimination** | indegree build, FIFO peeling of zero-indegree vertices, `cycle = removed < V` |
| **labelling** | assignment of IDs `0..V-1` to the vertices of a fixed structure |
| **late cycle** | the cycle sits at the highest IDs, so ascending DFS meets it last |
| **m** | smallest ID on the 3-cycle |
| **manifest** | `data/manifest.csv`, one row per saved input |
| **median** | the third of the five sorted timing repeats |
| **out-degree** | number of out-edges |
| **path** | sequence of edges `a -> ... -> b` |
| **peak queue length** | max FIFO length after any enqueue (0 if none) |
| **preprocessing** | work before the decision logic: Kahn's pass 1 (E reads) plus array setup |
| **R** | Kahn's `removal_edge_reads` (sum of out-degrees of removed vertices) |
| **reachable** | there is a path from a to b |
| **recursion limit** | `sys.setrecursionlimit(10000)` |
| **removal read** | one read of one entry of a dequeued vertex in Kahn pass 2 |
| **root** | a vertex from which the outer DFS loop starts a new `visit` (ascending IDs) |
| **self-loop** | edge `u -> u`; excluded in the model |
| **sink / source** | out-degree 0 / indegree 0 |
| **SHA-256 list** | `derivations_sha256.txt`, the freeze record at 17:18:32Z |
| **state initialisation (`state_init_entries`)** | V cells of the colour / indegree array; not an edge read |
| **stopping criterion (Kahn)** | `cycle <=> vertices_removed < V` |
| **Theta(f)** | tight asymptotic bound |
| **topological order** | vertex order with every edge forward; exists iff acyclic |
| **trace** | saved event log of a run (W06 and challenge) |
| **tree edge** | DFS entry to a white vertex |
| **V** | number of vertices |
| **vertices entered / removed** | DFS first entries / Kahn dequeues |
| **white** | DFS state: unseen |
| **worked example** | W06; role: traced by hand and predicted before running |

## 14.2 One-page cheat sheet

**The question.** When does early-stopping DFS reduce cycle-detection work vs Kahn, preprocessing included?

**The answer in 3 lines.** (1) `DFS <= E <= Kahn` always (identical adjacency). (2) DFS < E only if a grey edge appears early in DFS order = labelling + cycle position, not V. (3) Worst case Theta(V+E) time / Theta(V) space for both; Kahn's E-sized pass is mandatory.

**DFS (Abdul).** white/grey/black; grey = call stack. Entry to grey = cycle (stop everything incl. root loop); entry to black = nothing. Counter += 1 **before** colour test. Outer loop over roots ascending. Reads <= E, entered <= V. Proofs: soundness (stack path + edge), completeness (first grey vertex of the cycle; white path), black lemma (all reachable from a finished vertex are black before any certificate).

**Kahn (Umar).** pass 1: E reads -> indegrees; seed zero-indegree ascending; pass 2: dequeue, read entries (R), decrement, enqueue exactly at 0. `cycle = removed < V`. Proof: first removed cycle vertex has an unremoved predecessor; stuck set has predecessors inside it. Total = E + R. DAG: R = E, total 2E. Label-invariant.

**Decomposition.** `Kahn_total - ex = R + (E - ex)`: R = saved by not preprocessing; `E - ex` = saved by early stopping.

**Families (formulas; V = 30 / 90 / 270).**

| Family | E | DFS reads | DFS depth | Kahn build/removal/total | removed | peak q |
|---|---|---|---|---|---|---|
| ACY | 2V-3 = 57/177/537 | 2V-3 | V | 2V-3 / 2V-3 / 4V-6 = 114/354/1074 | V | 1 |
| CYC | V = 30/90/270 | V | V | V / 0 / V | 0 | 0 |
| LATE | V-1 = 29/89/269 | V-1 | V-3 | V-1 / V-4 / 2V-5 = 55/175/535 | V-3 | 1 |

**W06 (V=6, E=8).** DFS 7 reads, 6 entered, depth 4, certificate `4->2`, `0->5` unread, black `2->1`. Kahn indegrees `[0,2,2,1,1,2]`, build 8, removal 3, total 11, removed 1, peak 1. Gap 4 = 3 + 1.

**Challenge (V=90, E=89).** DFS 89 -> 3 (certificate `2->0`, entered 3, depth 3). Kahn 175 -> 175 (89 + 86; removed 87). Gap 86 -> 172 = 86 + 86. Cost model 93 vs 265; time ratio 18.9.

**Labelling (late structure).** `reads = 3 + (V-4-k*)` or 3. Max V-1 iff `ID(p0) < m`. Min 3 iff no non-sink path vertex below m. P(max) = 1/4, P(min) = 3/(V-1). V = 8: 40320 labellings; 3/4/5/6/7 -> 17280/2880/4032/6048/10080; 3/7, 1/4; vertex 0 on cycle 3/8; Kahn total 11 always.

**Evidence.** 11 cases x 2 methods = 22 outputs; 132 predicted values all match (22 cycle + 22 state + 88 counters); 231 checks true; 264 measurement rows; Python 3.13.18; timing = 5 repeats + median, **secondary**.

**Timing in one line.** Sign only: DFS median < Kahn in 6/6 acyclic/late cases by 1.01-1.32x; overlaps at V=270; Kahn faster on CYC (0.37-0.75); challenge 18.9; saved run only.

**Limits.** 11 deterministic inputs; no random graphs; one implementation each; theorems derived, not measured; AI-assisted drafting - state personally what you did.

**Commands (fresh extract).** `python3 code/generate.py` / `run_experiments.py` / `verify.py` (231, 0 failed) / `labelling_study.py` / `make_plots.py` (mismatches 0) / `reproduce_result.py A1_CHAL_LATE_090_RELAB` (12 x OK).

**Your to-do (students only).** Attest Appendix A/B (remove TODOs), hand-trace W06, re-run in a fresh extract, redo cross-review, rehearse 5 min, compile if desired, upload on Google Classroom.

**What each of you must be able to say**
**Abdul Rehman (S1):**

* Recite the cheat sheet's DFS, labelling and challenge lines and define every glossary term in the DFS/labelling rows without notes.

**Umar Farooq (S2):**

* Recite the cheat sheet's Kahn, decomposition, families and evidence lines and define every glossary term in the Kahn/verification rows without notes.

