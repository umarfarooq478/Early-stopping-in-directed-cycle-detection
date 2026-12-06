# Presentation script (G15, 14 slides, about 5 minutes)

Keep only what is true for you. If over time, shorten slides 5, 6 and 10-13 to one sentence each.

**1 Title (Abdul)** Assalamualaikum. We are Group G15, Abdul Rehman and Umar Farooq. Our question: when does early-stopping DFS reduce cycle-detection work compared with indegree elimination, once preprocessing is counted?

**2 Question and claim (Abdul)** Both answer the same yes/no question: does this directed graph contain a cycle? DFS can stop at the first back edge, but Kahn must first build indegrees, which costs E reads. So DFS wins when the cycle is found early; on acyclic input or a late cycle it saves less or nothing.

**3 Methods (Abdul)** DFS uses white, grey, black. An edge to a grey vertex is the certificate and we return immediately through every frame. Kahn builds indegrees, queues zero-indegree vertices FIFO, and removes them; a cycle exists exactly when fewer than V vertices are removed. We count edge reads with the same rules for both.

**4 Cost and predictions (Umar)** Before coding we froze closed-form predictions. Key identity: Kahn total minus DFS = R + (E - DFS), where R is Kahn's removal reads. DFS <= E <= Kahn build <= Kahn total, so DFS never reads more edges than Kahn.

**5 Setup (Umar)** 11 inputs in four families: acyclic, one long cycle, late cycle, and the hand-checkable A1_W06. Timing is the median of 5 runs; edge counters are deterministic.

**6 Measurement and correctness (Umar)** An independent BFS-based checker confirmed every decision: 231 checks, all true, and all 132 counter values match the frozen predictions.

**7 Main result (Umar)** At V = 270, acyclic: DFS 537, Kahn 1074. Single long cycle: tie, 270 vs 270. Late cycle: DFS V-1 = 269 vs Kahn 535.

**8 Results vs prediction (Abdul)** Every measured counter equals its prediction exactly, including vertices entered, peak depth, peak queue and removed count. The model explains the behaviour; it does not just fit it.

**9 Challenge (Abdul)** Relabel the late-cycle input so cycle IDs are 0, 1, 2: DFS stops after 3 reads, Kahn still pays 175. Original labelling costs DFS 89. Labelling alone moves DFS from 89 to 3 while Kahn stays at 175.

**10 DFS implementation (Abdul)** The counter is incremented before the colour test, so black targets and the certificate edge are counted. Grey vertices are exactly the recursion path, so a grey edge closes a cycle (sound). The first-entered cycle vertex is still grey when its predecessor is reached (complete). Black is not a certificate: in A1_W06 the edge 2->1 is black.

**11 DFS trace and labelling (Abdul)** By hand, A1_W06 takes 7 reads of 8, 6 entered, depth 4, predicted before running and matched. Late-cycle labellings give 3 to V-1 reads; all 40320 labellings at V = 8 gave 3 to 7, maximum for exactly 1/4.

**12 Kahn implementation (Umar)** Pass 1 builds indegrees (E reads); FIFO removal enqueues a neighbour exactly when its indegree reaches 0. A1_W06: indegrees 0,2,2,1,1,2; 8 build + 3 removal = 11 reads; 1 of 6 removed. Cycle vertices are never removed, so removed < V is exactly the cycle condition.

**13 Independent checks (Umar)** verify.py uses BFS reachability and imports neither implementation. It checks the answer, witnesses, topological order, counter identities and the 132 counter values. 231 checks, all true.

**14 Conclusion (Umar)** After preprocessing, DFS never reads more edges than Kahn here: about half on acyclic input, a tie on a long cycle, and a dramatic saving when the cycle is found early. Limitation: we count edge reads (machine-independent); wall-clock time is noisy and inputs are synthetic. Thank you; happy to take questions.

## Q&A cheat sheet

Both: Why edge reads not time? Deterministic and machine-independent. Does DFS ever lose? Not on edge reads (DFS <= E <= Kahn build <= Kahn total). Integration work? Shared graph I/O and counter rules, one runner producing measurements.csv, independent checker compares results.

Abdul: Why count before the colour test? So every examined edge is counted. Is black a certificate? No, a finished vertex cannot reach the current one. Does early stop include the outer loop? Yes, True propagates through every frame and the root loop.

Umar: Why removed < V means cycle? Cycle vertices never reach indegree 0 because each has an unremoved predecessor in the cycle. Why independent verification? It shares no code with either algorithm. Where do 11 reads for A1_W06 come from? 8 build + 3 removal.
