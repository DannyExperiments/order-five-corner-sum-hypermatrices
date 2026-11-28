"""Exact order 1–5 counter, from Def. 3.1. Standard library only."""
from collections import defaultdict
from functools import lru_cache
from itertools import accumulate, product
from pathlib import Path
import sys


def count(n):
    def bounds(a, b):
        return max(0, a + b - n), min(a, b)

    @lru_cache(None)
    def columns(i, j):
        lo, hi = bounds(i, j)
        return [
            (0, *accumulate(deltas))
            for deltas in product(range(lo, hi + 1), repeat=n)
            if sum(deltas) == i * j
        ]

    def allowed(first, second, coord):
        for k, (a, b) in enumerate(zip(first, second)):
            lo, hi = bounds(coord, k)
            if not lo <= b - a <= hi:
                return False
        return True

    # Key positions are j=1,...,n-1. The initial i=0 columns are unique.
    totals = {(0,) * (n - 1): 1}
    for i in range(1, n):
        rightward = bool(i % 2)
        for j in range(1, n) if rightward else range(n - 1, 0, -1):
            current = columns(i, j)
            neighbor = j - 1 if rightward else j + 1
            def horizontal(adjacent, value):
                return (allowed(adjacent, value, i) if rightward
                        else allowed(value, adjacent, i))

            @lru_cache(None)
            def options(above_id, side_id):
                above = columns(i - 1, j)[above_id]
                side = columns(i, neighbor)[side_id]
                return tuple(
                    index for index, value in enumerate(current)
                    if allowed(above, value, j) and horizontal(side, value)
                    and (i < n - 1 or allowed(value, columns(n, j)[0], j))
                    and (j != 1 or allowed(columns(i, 0)[0], value, i))
                    and (j != n - 1 or allowed(value, columns(i, n)[0], i))
                )

            replacements = defaultdict(int)
            for state, weight in totals.items():
                side_id = state[neighbor - 1] if 0 < neighbor < n else 0
                for index in options(state[j - 1], side_id):
                    replacements[state[:j - 1] + (index,) + state[j:]] += weight
            totals = replacements
    return sum(totals.values())


if __name__ == '__main__':
    actual = [count(n) for n in range(1, 6)]
    print(*actual, sep='\n')
    if len(sys.argv) > 1:
        expected = [1, 2, 35, 62858, int(Path(sys.argv[1]).read_text())]
        if actual != expected:
            sys.exit('rejected: observed cardinalities differ from reference')
