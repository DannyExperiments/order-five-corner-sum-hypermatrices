# Reproducibility

Use Python 3.10 or later. The counters use the standard library and arbitrary-precision integers.

* Run `python3 -B verification/check.py` for the quick two-algorithm check. It reruns the plane and column counters and validates the saved layer totals for all five orders.
* Run `sh verification/replay.sh` for the complete replay with the independent threshold recursion and the incorrect-answer control. The full threshold run stores roughly 4.5 million memo entries.
* Run `sha256sum --check --strict SHA256SUMS.txt` on Linux or `shasum -a 256 -c SHA256SUMS.txt` on macOS to compare the files with the release manifest.
* To rebuild the paper using a TeX distribution with AMS-LaTeX, run `latexmk -pdf -halt-on-error main.tex` from `paper/`. The repository includes both the source and the BibTeX database. The PDF workflow rebuilds them with a pinned TeX distribution.

The three programs are separate implementations. The plane and column counters share the idea of transfer by a geometric frontier. The ideal counter represents each threshold separately and branches on its inclusion. The complete replay checks the five resulting cardinalities and the number of thresholds in each computation where applicable.
