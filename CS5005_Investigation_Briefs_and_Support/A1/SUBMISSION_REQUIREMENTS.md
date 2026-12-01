# CS5005 submission requirements

Read this with your assigned brief, the common Investigation Guide and the
standard LaTeX report template. Dates, allocation and attachment instructions
come from Google Classroom. The brief adds topic-specific requirements.

## Files to submit

Submit CS5005_G15_A1_Report.pdf and
CS5005_G15_A1_Submission.zip using actual assigned IDs.
The instructor must receive the report, associated code and actual datasets,
not only a repository URL or screenshots. They will be reviewed together.

Inside the ZIP include:
- report/: main.tex and every local figure/bibliography dependency.
- code/: runnable source, including supplied components used, clearly credited.
- data/: the exact input files for every reported case, including all core
  conditions and the challenge; generators and seeds supplement those files.
- results/: machine-readable raw measurements, output artifacts and plotted data.
- slides/: presentation.pdf for the shared presentation (5 minutes; S1: 10).
- README.md: language/version, dependencies, exact run commands, example command
  reproducing one report result, and mapping of report figures/tables to case IDs.

Use relative paths, standard available dependencies and portable text/binary
input files. Do not require access to a private account. Include all small data
needed to rerun the study. Exclude virtual environments and caches. The work is
bounded: no large external dataset is required for any investigation.

## Data manifest

Include data/manifest.csv with these columns:
case_id,family,size_or_setting,input_file,parameters,seed

One row identifies one saved experimental input/configuration. input_file is a
path relative to the submission root, such as data/C01.json. parameters records
method settings or points to a JSON settings file; seed is blank for deterministic
inputs. Quote CSV cells containing commas. Give each order or capacity variant
its own case ID. Every compared method uses the same case input/configuration.

Use these simple input conventions or document an equally readable equivalent:
- A1/A2/A4: JSON n and directed edges; A3: JSON n and an ordered add/query stream.
  Follow support/GRAPH_SPEC.md for the exact schema and deterministic recipes.
- B1/B2: JSON P and R arrays of complete preference lists; row/column IDs start at 0.
- B4: JSON student/programme preference arrays and both capacity vectors.
- C1: JSON a,b.
- C4: JSON moduli and residues arrays in the actual checking order.
- D: JSON points as [x,y] pairs, or CSV point_id,x,y.
- E: the exact .bin byte file, plus parameters in JSON or the manifest.
- S1: JSON initial array and ordered add/sum events, following support/S1_SPEC.md.

Keep the original item/point/participant IDs stable. Save any changed orders,
capacities or parameters rather than reconstructing them informally in prose.

## Measurements and outputs

Include results/measurements.csv with columns:
case_id,method,metric,value,unit,repeat

Use one row per numeric observation. repeat is blank for a deterministic count;
use 1..5 for timing repetitions and median for their reported median. State
timing units explicitly. Additional columns/files are allowed. Explain names,
counter definitions and missing values in the README. Do not record a cutoff as
a completed runtime. Save full outputs separately as the brief specifies.

Use one language/runtime for timed method comparisons. A supplied baseline may
be translated with attribution while preserving its algorithm and counter rules.
When making general claims about random inputs, use independent instances and
save all their seeds; one generated input does not characterize a distribution.

For each report figure/table, identify the case IDs, input paths, raw result
file and command that produced the values. Save the plotted numeric values,
not only an image. Derive claims from the submitted evidence.

## Report and individual assessment

Use the common LaTeX template. Sections 1-8 occupy 6-8 pages including the first
page identity block, tables and figures; references and contribution/assistance
declarations are outside that limit. Include every member's concrete technical
contributions and material GenAI/external assistance with personal verification.

Two-student groups have 5 minutes presentation plus 5 minutes Q&A. The assigned
three-student S1 group has 10 minutes presentation plus 10 minutes Q&A. Every member
presents and answers individually and must understand the complete investigation.
The project weights remain 20% shared report, 20% individual presentation and
60% individual questioning. Code/data/results support review of the report;
they do not introduce an extra assessment category.

Reproduce at least one reported result from the final README before submitting.
The required checks establish algorithm outputs; a professional software-testing
portfolio is not a separate deliverable.

## Mandatory work and permitted choices

Every analytical task, input family, measurement and output named in your brief
is required. A scale marked required must be used. A suggested scale is guidance:
you may select three distinct practical scales within the stated domain and explain
the selection. A runtime measurement marked optional is optional; operation counts
and output verification remain required. Do not replace prescribed methods/families.
Read supporting specifications referenced by the brief; their format, variant and
counter rules apply. No additional unlisted algorithm or experiment is required.
The small worked example and challenge may overlap only where the guide/brief
allows this. Save the actual input for either and state clearly which roles it serves.

Unless a recipe fixes them, choose the concrete preference lists, integer points,
byte motifs, seeds and small worked/challenge inputs yourself. They must satisfy
the named family and domain; explain and save their exact construction. You may
choose your language and internal data representation where the brief does not
fix them. For a counter without a prescribed counting rule, state your exact rule
before interpreting it and apply it consistently to all cases. These documented
choices are part of the investigation; they do not require instructor approval.
One saved input per required family/scale combination is the minimum. Additional
independent instances are required only when making claims about a random-input
distribution, rather than the particular saved instances. Do not claim a random
average from a single instance. Timing is optional unless expressly required.

## Exact output records and individual responsibilities

The ZIP opens directly to report/, code/, data/, results/, slides/ and README.md.
Use slides/presentation.pdf. Store method outputs in
results/outputs/<case_id>_<method>.json and required traces in results/traces/.
Document method labels and JSON fields in README.md. JSON may contain scalars,
arrays or objects appropriate to the brief. Include every case and every method.
Preserve any additional output/log formats expressly required by the topic brief.
For E investigations, token/code streams must be complete and include settings
needed by the supplied decoder; checks record exact reconstructed-byte equality.

Add results/checks.csv with headers:
case_id,method,check,passed,details
Use true/false in passed; details gives the witness, discrepancy or verification
performed. Verification runs outside compared counters/timing. This is evidence
of algorithm correctness checks, not a professional software-testing portfolio.

Student numbers refer to the released group-list order. Follow your brief's
individual lead responsibilities. Collaboration is permitted; accurately explain
each person's actions on joint work. Each member hand-traces their method,
justifies its correctness/costs and personally reviews another method. Each
member completes Appendix A with assigned role, actual work, code files/functions,
report sections, case/result IDs and personal checks. Appendix B records their
material AI/external assistance and what they verified. Include the same concise
member-to-role/file/function mapping in README.md. Every member must understand the complete investigation.

Before uploading, extract the final ZIP into a fresh directory. Follow README
commands to run all required output checks, reproduce at least one report result,
and compile the report. Every member reviews the final report and supporting files.
Runtime remains optional unless a topic expressly requires it. If reported, save
all five repetitions plus their median with explicit units. Follow Google Classroom
for deadline, upload fields and which member uploads the shared files.
