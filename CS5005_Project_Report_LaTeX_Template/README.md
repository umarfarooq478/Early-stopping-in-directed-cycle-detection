# CS5005 project report template Revision 3

Use this revision with the final assigned-investigation brief and the published
CS5005_Project_Groups.xlsx. Every member follows their named technical role.

## Choose the correct source

- G02-G18, two students: use main.tex at the root of this package.
- G01, S1, three students: use S1/main.tex. It has all three identity entries,
  contribution records, assistance entries and method rows. Its initial group ID,
  investigation title and method labels are supplied; fill the student details.
- Student 1, Student 2 and Student 3 follow the published group-list order.
  Copy names and roll numbers exactly and preserve their order.

For Overleaf, create a blank project and upload ONLY the selected main.tex as
the project's main.tex. Add your figures and bibliography files. Select pdfLaTeX.
For local compilation, work inside the directory containing the selected main.tex:

    pdflatex -interaction=nonstopmode -halt-on-error main.tex
    pdflatex -interaction=nonstopmode -halt-on-error main.tex

Edit the identity and method commands near the top. Replace every grey guidance
paragraph, [Replace] field, sample label, dummy reference and figure box with your
completed content. Resolve all references and read the final PDF. Standard TeX
Live/Overleaf packages are used. No external figure is needed for the blank template.
If you choose BibTeX, include the .bib file and follow its normal compilation steps.

## Structure and length

Keep Sections 1-8 in their existing order. Their completed content occupies 6-8
pages, including the identity block, tables and figures. References and Appendices
A-B are excluded. Do not add a separate cover page or change the 12-point font,
Letter paper, one-inch margins or one-column layout. Adapt table columns and
figure placement when needed to explain the assigned algorithms clearly.
The unfilled template's page count is not a finished-report target.

## Investigation and evidence

Follow every analytical task, variant, input family/workload, scale, measurement,
worked example and challenge in the assigned brief and its referenced supporting
specifications. Use prescribed values where fixed; document your choices where
the brief permits them. Do not substitute algorithms or omit required conditions.
A challenge overlaps a core/worked case only where the guide or brief allows;
an explicitly separate challenge remains separate. Runtime is optional unless
the brief expressly requires it. If reported, save all five timings and the median.

The report must connect its prediction, correctness reasoning, complexity analysis,
results and conclusion. Address every compared method. Link every figure/table
to case IDs, input paths, raw results and the README command that recreates it.
Save the numeric plot data. Include the actual saved input files for every core,
worked, challenge and other reported case; generators and seeds supplement them.

For S1, retain the nine deterministic core files (27 method/file comparisons),
the prescribed worked event stream and the two separate challenge streams.
Report build/update/query arithmetic counts, allocated entries and the required
traces; save every query answer and direct-scan verification outcome. Read S1_SPEC.md
from the investigation support folder for the exact variants and recipes.

## Each student's contribution

Each student completes their own Appendix A entry, recording:

1. The assigned lead responsibilities and which actions were individual or joint.
2. Actual implementation, analytical and experimental work, including their own
   actions on joint tasks and any difference from the originally assigned role.
3. ZIP-relative source paths and function names for code, instrumentation,
   integration or independent checking they completed.
4. Report sections and worked-example/trace locations for their prediction,
   correctness reasoning and cost derivation.
5. Case IDs, raw output/measurement files and checks they personally ran or
   inspected, explaining what they verified and any correction.

Each member also completes Appendix B with material GenAI/external/supplied-code
assistance, affected parts and personal verification/adaptation. State explicitly
if no GenAI was used. Full prompt transcripts and daily logs are unnecessary.
README.md must contain a consistent member-to-role/file/function mapping.

Every member must understand the whole investigation and
answer individually without consulting an LLM. Writing/formatting alone is insufficient.

Pairs: one shared 5-minute presentation + 5-minute Q&A for the group.
G01/S1: one shared 10-minute presentation + 10-minute Q&A for the group.
Every member presents technical content. Weights are unchanged: 20% shared report,
20% individual presentation, 60% individual Q&A.

## Exact submission

Use the exact filenames printed on page 3 of your assigned brief:

    CS5005_<GroupID>_<InvestigationID>_Report.pdf
    CS5005_<GroupID>_<InvestigationID>_Submission.zip

The ZIP opens directly to these folders and README.md, with no extra enclosing folder:

- report/: completed main.tex and all figure/bibliography dependencies needed to
  compile the submitted PDF. Copy the selected variant here as main.tex.
- code/: the runnable algorithms, generation, measurement, verification and plotting
  source used. Include and credit supplied/adapted components.
- data/: all actual input files, manifest.csv and generation parameters/seeds.
- results/: measurements.csv, complete outputs in outputs/<case_id>_<method>.json,
  required traces in traces/, checks.csv and the numeric data underlying plots.
- slides/: presentation.pdf for the shared presentation.
- README.md: language/runtime version, dependencies, relative-path commands to run
  every required case, verify outputs, recreate plots and compile the report; map
  report figures/tables to case IDs/results and members to roles/files/functions.

Use these exact CSV headers:

    data/manifest.csv
    case_id,family,size_or_setting,input_file,parameters,seed

    results/measurements.csv
    case_id,method,metric,value,unit,repeat

    results/checks.csv
    case_id,method,check,passed,details

Use one manifest row per saved input/configuration and one measurement row per
observation. Use ZIP-root-relative paths and consistent case/method IDs. Quote CSV
cells containing commas. Seeds are blank for deterministic data; repeat is blank
for deterministic counts. For timing use 1-5 and median. passed is true/false;
details describes the check or discrepancy. Verification is outside compared
counters/timing. Document method labels, JSON output fields and all metrics/units.

Before uploading, extract the finished ZIP into a fresh directory, run all output
checks, reproduce at least one report result and compile the report using its
README commands. Every member reviews the final report and supporting files.
Do not include environments, caches or build intermediates. Submit actual files;
a repository link or screenshots alone are insufficient. Use Google Classroom
for deadlines, upload fields, which member uploads and the presentation schedule.
