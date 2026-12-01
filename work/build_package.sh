#!/usr/bin/env bash
# READY: clean intermediates, compile report twice, build ZIP (root = report/ code/ data/ results/ slides/ README.md)
set -euo pipefail
cd "$(dirname "$0")/../submission"
find . -name __pycache__ -type d -prune -exec rm -rf {} +
mkdir -p results/analysis
cp ../work/derivations/D0*.md ../work/derivations/M00*.md ../work/derivations_sha256.txt ../work/reviews/S1_reviews_kahn.md ../work/reviews/S2_reviews_dfs.md ../work/reviews/CHECK_R0_independent_derivations.md results/analysis/
(cd report && pdflatex -interaction=nonstopmode -halt-on-error main.tex >/dev/null && pdflatex -interaction=nonstopmode -halt-on-error main.tex >/dev/null)
mkdir -p ../work/upload
cp report/main.pdf ../work/upload/CS5005_G15_A1_Report.pdf
rm -f report/main.aux report/main.log report/main.out report/main.pdf
rm -f ../work/upload/CS5005_G15_A1_Submission.zip
python3 - <<'PY'
import os, zipfile
out = "../work/upload/CS5005_G15_A1_Submission.zip"
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for top in ("report", "code", "data", "results", "slides"):
        for d, dn, fn in os.walk(top):
            dn[:] = sorted(x for x in dn if x != "__pycache__")
            for f in sorted(fn):
                z.write(os.path.join(d, f))
    z.write("README.md")
print("built", out)
PY
unzip -l ../work/upload/CS5005_G15_A1_Submission.zip | tail -1
