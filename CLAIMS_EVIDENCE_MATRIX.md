# Claims and evidence

| Claim | Status | Load-bearing evidence |
| --- | --- | --- |
| Fixed-axis arrays in Definition 3.1 are in bijection with compatible complete plane paths | Proved (internally reviewed) | [Path argument, including all boundary faces](PROBLEM_AND_PROOF.md) |
| The number at order five is 431,712,278,366 | Computational theorem (internally reviewed) | Path bijection and [exact transfer](verification/planes.py) with [layer totals](receipts/planes.txt) |
| The order-ideal model gives the same answer on 112 free thresholds | Independently reproduced computation | [Threshold argument](PROBLEM_AND_PROOF.md), [code](verification/thresholds.py) and [receipt](receipts/thresholds.txt) |
| The column computation agrees through order five and rejects an altered target | Independently replayed | [Source](verification/columns.py), [positive](receipts/columns.txt) and [negative](receipts/negative-control.txt) outputs |
| The published table ends at order four in this row | Verified source fact | [Carnevale–O’Brien, §7](https://arxiv.org/html/2605.25727v1#S7) |
| No earlier public evaluation found | Qualified literature finding | [Dated priority review](audits/PRIORITY.md) |

The release does not establish a formula for arbitrary orders.
