"""Build work/upload/CS5005_G15_A1_Presentation.pptx (editable copy of the slides; same content/numbers as slides/presentation.pdf)."""
import re, subprocess, os
from pptx import Presentation
from pptx.util import Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
N = dict(re.findall(r"\\newcommand\{\\(\w+)\}\{(\d+)\}", open(f"{ROOT}/submission/code/slides_src/numbers.tex").read()))
png = "/tmp/claude-0/s/fig2.png"
subprocess.run(["pdftoppm", "-r", "220", "-png", "-singlefile", f"{ROOT}/submission/report/figures/fig2_challenge.pdf", png[:-4]], check=True)

NAVY, INK, RULE, MINT, MINTB, TEAL, TEALL = (RGBColor.from_string(x) for x in
    ("15304A", "55677A", "B9CCD3", "E8F2F0", "C5D9D6", "0B7A73", "9FD8D0"))
prs = Presentation(); prs.slide_width = Pt(960); prs.slide_height = Pt(540)
blank = prs.slide_layouts[6]

def text(sl, x, y, w, h, s, size=16, color=INK, bold=False, h_align=None):
    tb = sl.shapes.add_textbox(Pt(x), Pt(y), Pt(w), Pt(h)); tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]; r = p.add_run(); r.text = s
    r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = color; r.font.name = "Arial"
    if h_align: p.alignment = h_align
    return tb

def label(sl, x, y, w, s):
    text(sl, x, y, w, 20, s, 13, NAVY, True)
    ln = sl.shapes.add_connector(1, Pt(x), Pt(y + 21), Pt(x + w), Pt(y + 21)); ln.line.color.rgb = RULE; ln.line.width = Pt(.75)

def base(title, who):
    sl = prs.slides.add_slide(blank)
    text(sl, 54, 36, 850, 40, title, 26, NAVY, True)
    text(sl, 54, 486, 500, 16, "Presenter  " + who, 9.5, TEAL, True)
    return sl

def box(sl, x, y, w, h):
    b = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Pt(x), Pt(y), Pt(w), Pt(h))
    b.fill.solid(); b.fill.fore_color.rgb = MINT; b.line.color.rgb = MINTB; b.shadow.inherit = False
    return b

A, U = "Abdul Rehman", "Umar Farooq"
# 1 title
sl = prs.slides.add_slide(blank)
bg = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
bg.fill.solid(); bg.fill.fore_color.rgb = NAVY; bg.line.fill.background()
W = RGBColor(255, 255, 255)
text(sl, 54, 56, 800, 20, "CS5005 Advanced Analysis of Algorithms", 13, W, True)
text(sl, 54, 80, 800, 16, "Course project presentation, Fall 2026", 10, RGBColor(0xC8, 0xD2, 0xDC))
text(sl, 54, 150, 850, 100, "Early stopping in directed cycle detection", 34, W, True)
text(sl, 54, 286, 800, 24, "Group G15      Investigation A1", 15, TEALL, True)
text(sl, 54, 341, 800, 16, "Student 1      Abdul Rehman, 26I-7828", 11, W)
text(sl, 54, 360, 800, 16, "Student 2      Umar Farooq, 26I-7832", 11, W)
text(sl, 54, 476, 800, 14, "Suggested duration      5 minutes", 9.5, RGBColor(0xC8, 0xD2, 0xDC))

S = 16
sl = base("Investigation question and main claim", A)
label(sl, 54, 118, 852, "Investigation question")
text(sl, 54, 150, 852, 80, "When does early-stopping DFS reduce cycle-detection work compared with indegree elimination (Kahn), after preprocessing is included?", S)
label(sl, 54, 266, 852, "Main claim")
text(sl, 54, 298, 852, 150, "On the same adjacency lists DFS never reads more entries than Kahn (DFS ≤ E ≤ Kahn), and it reads fewer than E only when a grey edge shows up early in the DFS order. That depends on the labelling of the vertices, not on V alone. Conditions: directed graphs without self-loops, ascending root and neighbour order, FIFO queue.", S)

sl = base("Methods compared", A)
label(sl, 54, 118, 402, "Method 1: Early-stopping DFS"); label(sl, 495, 118, 411, "Method 2: Kahn elimination")
text(sl, 54, 150, 402, 150, "Recursive, white / grey / black. Roots and neighbours in ascending ID. Every adjacency read counts as one edge examination. An edge to a grey vertex is a cycle: stop all work. An edge to a black vertex is not a certificate.", 15)
text(sl, 495, 150, 411, 150, "Pass 1 builds all indegrees (E reads). A FIFO queue starts with the zero-indegree vertices. Removing a vertex decrements its neighbours, and a neighbour is enqueued when its indegree reaches 0. Cycle exactly when fewer than V vertices were removed.", 15)
label(sl, 54, 316, 852, "Operation that drives cost")
text(sl, 54, 346, 852, 90, "Kahn must scan all E entries before its first removal and cannot stop early. DFS can stop at the first grey edge, but it still pays Θ(V) to initialise its colour array.", S)

sl = base("Cost analysis and prediction", U)
label(sl, 54, 118, 852, "Cost analysis")
text(sl, 54, 150, 852, 110, "V vertices, E edges, ex = DFS edge reads, R = Kahn removal reads. DFS: Θ(V) setup plus ex ≤ E reads, worst case Θ(V+E). Kahn: Θ(V) setup, E indegree reads, then R removal reads: Θ(V+E) on every input. Space Θ(V) for both.", 15)
label(sl, 54, 276, 852, "Prediction")
text(sl, 54, 306, 852, 150, "Kahn total − DFS = R + (E − ex), so DFS ≤ E ≤ Kahn. Predicted before coding (DFS vs Kahn edge reads): A1_W06 7 vs 11; acyclic 2V−3 vs 4V−6; long cycle V vs V; late cycle V−1 vs 2V−5; relabelled challenge (V = 90) 3 vs 175.", 15)

sl = base("Experimental setup", U)
label(sl, 54, 118, 402, "Inputs and conditions"); label(sl, 495, 118, 411, "Comparison controls")
text(sl, 54, 150, 402, 150, "11 saved JSON inputs: acyclic chain, one long cycle and late small cycle at V = 30, 90, 270; the six-vertex example A1_W06; the challenge A1_CHAL_LATE_090_RELAB. Generated by code/generate.py from the GRAPH_SPEC recipes.", 14.5)
text(sl, 495, 150, 411, 150, "Varied: family, V, and the labelling (challenge). Fixed: the same adjacency from build_directed, ascending orders, the same Python 3.13 run for both methods.", 14.5)
label(sl, 54, 326, 852, "Run procedure")
text(sl, 54, 356, 852, 110, "run_experiments.py loads each input once and builds the adjacency outside measurement. It then runs dfs and kahn for the counters, plus five timed runs and their median (secondary). verify.py checks the outputs afterwards.", 15)

sl = base("Measurements and correctness", U)
label(sl, 54, 118, 852, "Measurements")
text(sl, 54, 150, 852, 130, "Edge reads in edges (DFS edge_examinations; Kahn build, removal, total). Entered, removed and peak queue in vertices; recursion depth in frames; state_init_entries in entries; time_ns in ns (5 runs and median). Counts exclude file I/O, validation and verification; timing includes state initialisation.", 15)
label(sl, 54, 296, 852, "Correctness check")
text(sl, 54, 326, 852, 130, "An independent verify.py (BFS reachability, no DFS or Kahn code) checks each Boolean against the generator's known structure, that both methods agree, and a witness cycle or a topological order: 231 checks, all true. All 132 counter values equal the predictions frozen before coding.", 15)

sl = base("Main result", U)
box(sl, 54, 118, 511, 300)
text(sl, 74, 132, 471, 20, "Edge reads (edges): DFS vs Kahn total", 13, NAVY, True)
rows = [("Case", "DFS", "Kahn total"), ("A1_ACY_270", N["ACYdfs"], N["ACYkahn"]), ("A1_CYC_270", N["CYCdfs"], N["CYCkahn"]),
        ("A1_LATE_270", N["LATEdfs"], N["LATEkahn"]), ("A1_CHAL_LATE_090_RELAB", N["CdfsEx"], N["CkahnTot"])]
tbl = sl.shapes.add_table(5, 3, Pt(74), Pt(170), Pt(471), Pt(200)).table
tbl.columns[0].width = Pt(271); tbl.columns[1].width = Pt(90); tbl.columns[2].width = Pt(110)
for i, r in enumerate(rows):
    for j, v in enumerate(r):
        c = tbl.cell(i, j); c.text = str(v); c.fill.solid(); c.fill.fore_color.rgb = MINT if i else RGBColor(0xD2, 0xE4, 0xE1)
        pr = c.text_frame.paragraphs[0]; pr.runs[0].font.size = Pt(15); pr.runs[0].font.bold = (i == 0)
        pr.runs[0].font.color.rgb = NAVY if i == 0 else INK; pr.runs[0].font.name = "Arial"
        if j: pr.alignment = PP_ALIGN.RIGHT
label(sl, 595, 118, 311, "Cases shown")
text(sl, 595, 150, 311, 100, "Acyclic, long cycle and late cycle at V = 270, and the relabelled challenge at V = 90. DFS edge reads vs Kahn total edge reads.", 14)
label(sl, 595, 262, 311, "Measured difference")
text(sl, 595, 292, 311, 150, f"Acyclic: DFS reads half of Kahn ({N['ACYdfs']} vs {N['ACYkahn']} edges). Long cycle: tie ({N['CYCdfs']} vs {N['CYCkahn']}). Late cycle: {N['LATEdfs']} vs {N['LATEkahn']} edges.", 14)

sl = base("Results compared with prediction", A)
label(sl, 54, 118, 852, "Prediction check")
text(sl, 54, 150, 852, 130, f"A1_W06: predicted and measured DFS 7 reads, 6 entered, depth 4; Kahn 8 + 3 = 11 reads. All 132 counter values match the prediction. DFS ≤ E ≤ Kahn held in every case; DFS equals Kahn only on the long cycle ({N['CYCdfs']} vs {N['CYCkahn']}).", 15)
label(sl, 54, 296, 852, "Algorithm explanation")
text(sl, 54, 326, 852, 130, "Acyclic: no grey edge exists, so DFS reads all E and Kahn reads 2E. Long cycle: DFS stops only at its last entry and Kahn's pass finds nothing to remove. Late cycle: roots ascend, so DFS crosses the whole chain first and reads V−1 entries before the cycle.", 15)

sl = base("Challenge case", A)
box(sl, 54, 118, 511, 300)
sl.shapes.add_picture(png, Pt(94), Pt(130), width=Pt(430))
text(sl, 64, 372, 491, 40, "DFS trace: enter 0, 0→1 white, enter 1, 1→2 white, enter 2, 2→0 grey: stop", 12, INK, False, PP_ALIGN.CENTER)
label(sl, 595, 118, 311, "Condition tested")
text(sl, 595, 150, 311, 100, "A1_LATE_090 relabelled so the 3-cycle has IDs 0, 1, 2 (chain i → i+3). V = 90 and E = 89 are unchanged.", 14)
label(sl, 595, 262, 311, "What happened")
text(sl, 595, 292, 311, 160, f"DFS fell from {N['LdfsEx']} to {N['CdfsEx']} reads; Kahn stayed at {N['CkahnTot']}. Same graph, same answer: only the root order now meets the cycle first. DFS still initialises 90 colours.", 14)


def two(title, who, l1, t1, l2, t2, y2=296):
    sl = base(title, who)
    label(sl, 54, 118, 852, l1); text(sl, 54, 150, 852, 130, t1, 14.5)
    label(sl, 54, y2, 852, l2); text(sl, 54, y2 + 30, 852, 140, t2, 14.5)

two("Abdul Rehman: DFS implementation and justification", A,
    "What I implemented and instrumented",
    "code/dfs_cycle.py, dfs_has_cycle: recursive visit, grey on entry, black on finish. The edge counter is incremented before the colour test, so black targets and the certificate edge are counted. The first grey edge returns True through every frame and the root loop. It also records vertices entered, peak depth and the certificate edge.",
    "Why the grey-edge rule is correct",
    "Grey vertices are exactly the recursion path, so an edge to a grey vertex closes a cycle (sound). For a cyclic graph, the predecessor of the first-entered cycle vertex is reached while that vertex is still grey (complete). A black vertex is finished and cannot reach the current one: in A1_W06 the edge 2→1 is black, and the acyclic family has V−2 black reads.")
two("Abdul Rehman: DFS trace and labelling extremes", A,
    "Hand trace of A1_W06 (7 reads of 8)",
    "0→1, 1→5 (5 and 1 turn black), 0→2, 2→1 black: no certificate, 2→3, 3→4, 4→2 grey: stop. The entry 0→5 is never read. Predicted 7 reads, 6 entered, depth 4 before running; measured the same.",
    "Late-cycle family: minimum and maximum over labellings",
    "DFS reads 3 + (V−4−k*), where k* is the first chain position labelled below the smallest cycle ID (or just 3 if none). Minimum 3, e.g. cycle IDs 0, 1, 2 (the challenge); maximum E = V−1 when the chain head is labelled below the cycle (" + N["LdfsEx"] + " at V = 90). Checked on all 40320 labellings at V = 8: values 3 to 7, maximum for exactly 1/4 of them.", 266)
two("Umar Farooq: Kahn implementation and stopping criterion", U,
    "What I implemented and traced",
    "code/kahn_cycle.py, kahn_has_cycle: pass 1 builds indegrees (E reads), FIFO seeded in ascending ID, a neighbour is enqueued exactly when its indegree reaches 0, one removal read per outgoing entry. A1_W06: indegrees [0,2,2,1,1,2], 8 build reads, dequeue 0 (3 reads), queue empty, removed 1 < 6: " + N["WkahnTot"] + " reads in total.",
    "Why removed < V is exactly a cycle",
    "A dequeued vertex has all predecessors removed, so the first removed vertex of a cycle would still have an unremoved predecessor: cycle vertices are never removed. If removal stops with a set S left over, every vertex in S has a predecessor in S, and walking back through S repeats a vertex: a cycle. Each vertex is enqueued once, so the loop ends after at most V dequeues.")
two("Umar Farooq: independent checks of every cycle decision", U,
    "How verify.py stays independent",
    "code/verify.py imports neither the DFS nor the Kahn code. It decides each case by BFS reachability (a cycle exists exactly when some vertex reaches itself) and takes the expected answer from the generator's known structure. It runs outside all counters and timing.",
    "What it checks: 231 checks, all true",
    "Both Booleans match the generator and each other. A witness: the DFS certificate edge closes a real cycle (challenge: 2→0 with path 0→1→2), no cycle vertex was removed by Kahn, or an acyclic input passes verify_topological. Kahn removal order respects predecessors, counter identities hold, and all 132 counter values equal the frozen predictions.", 266)

sl = base("Conclusion and limitation", U)
label(sl, 54, 118, 852, "Answer to the investigation question")
text(sl, 54, 150, 852, 150, f"Early-stopping DFS never needs more adjacency reads than indegree elimination. It goes below E only when the first grey edge comes early in DFS order ({N['LdfsEx']} reads became {N['CdfsEx']} on one graph), while Kahn's mandatory E-read indegree pass cannot stop early. With a late, absent or all-covering cycle DFS gains nothing below E. Worst case is Θ(V+E) for both.", 15)
label(sl, 54, 316, 852, "Limitation")
text(sl, 54, 346, 852, 80, "Only 11 deterministic, structured inputs and Python timings from one machine: no claim for random graphs or other languages.", 15)

out = f"{ROOT}/work/upload/CS5005_G15_A1_Presentation.pptx"
prs.save(out); print(out)
