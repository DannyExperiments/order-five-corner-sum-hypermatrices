# Manuscript build

Run `latexmk -pdf -halt-on-error main.tex` with AMS-LaTeX, BibTeX and the amsplain bibliography style installed. A local Tectonic build using a previously cached TeX bundle also succeeded, including bibliography resolution. The resulting two-page A4 PDF was rendered and both pages were inspected. CI builds the source in a clean directory and checks the bibliography for unresolved citations.
