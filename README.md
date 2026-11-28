# Counting corner-sum hypermatrices of order five

[![Repository verification](https://github.com/DannyExperiments/order-five-corner-sum-hypermatrices/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/order-five-corner-sum-hypermatrices/actions/workflows/verify.yml)
[![Exact verifier replay](https://github.com/DannyExperiments/order-five-corner-sum-hypermatrices/actions/workflows/replay.yml/badge.svg)](https://github.com/DannyExperiments/order-five-corner-sum-hypermatrices/actions/workflows/replay.yml)
[![PDF build](https://github.com/DannyExperiments/order-five-corner-sum-hypermatrices/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/order-five-corner-sum-hypermatrices/actions/workflows/pdf.yml)
[![Reserved version DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24636062-blue)](https://doi.org/10.5281/zenodo.24636062)

How many corner-sum hypermatrices of order five exist when all three axes keep their labels? **431,712,278,366.** This fills the first blank cell in the corner-sum row of Carnevale and O’Brien’s Section 7 table. Their four earlier counts are 1, 2, 35, and 62,858.

[Read the paper (PDF)](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Problem and proof](PROBLEM_AND_PROOF.md) · [Original table](https://arxiv.org/html/2605.25727v1#S7)

## Explore the count in 3D

![Six successive planes of the corner sums of a cyclic Latin square of order five, alongside the counts for all possibilities.](figures/guide.gif)

The sweep shows a single legal array. The orange node tracks the value at one fixed pair of row and column indices. The totals at right count all admissible planes and partial arrays at that stage. At the sixth plane every path ends in the same prescribed boundary, so its accumulated weight gives the final count.

## How the proof works

Every admissible array corresponds to one path through legal coordinate planes. A program adds up predecessor weights through six layers. Its two middle layers each have 12,844 plane states. A separate computation counts ideals of a 112-element poset of entry thresholds. A third sweeps columns. All three agree on the entire five-order prefix. [Exact replay](verification/replay.sh) · [Proof and numerical receipts](PROBLEM_AND_PROOF.md) · [Reproduction instructions](REPRODUCIBILITY.md)

The search through November 29, 2026 located no earlier public evaluation of the order-five cell. This is a finite computation, internally reviewed and awaiting external peer review. [Prior art](audits/PRIORITY.md) · [Claim-to-evidence matrix](CLAIMS_EVIDENCE_MATRIX.md)
