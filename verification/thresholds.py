"""Independent threshold-poset count from Carnevale–O'Brien Definition 3.1."""
from functools import lru_cache
from itertools import product


def set_bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def audit(order):
    lower = {}
    upper = {}
    for point in product(range(order + 1), repeat=3):
        lower_bounds = []
        upper_bounds = []
        for axis in range(3):
            position = point[axis]
            i, j = point[:axis] + point[axis + 1:]
            low_step = max(0, i + j - order)
            high_step = min(i, j)
            lower_bounds.extend((position * low_step, i*j - (order-position)*high_step))
            upper_bounds.extend((position * high_step, i*j - (order-position)*low_step))
        lower[point] = max(lower_bounds)
        upper[point] = min(upper_bounds)
        assert lower[point] <= upper[point]

    thresholds = [(point, t) for point in lower
                  for t in range(lower[point] + 1, upper[point] + 1)]
    index = {node: i for i, node in enumerate(thresholds)}
    below = [1 << i for i in range(len(thresholds))]
    for p, t in thresholds:
        targets = [(p, t - 1)]
        for axis in range(3):
            i, j = p[:axis] + p[axis + 1:]
            for offset, shift in ((1, max(0, i+j-order)), (-1, -min(i,j))):
                neighbor = list(p)
                neighbor[axis] += offset
                targets.append((tuple(neighbor), t + shift))
        for q, v in targets:
            assert v <= upper[q]
            if v > lower[q]:
                below[index[p, t]] |= 1 << index[q, v]

    # Check each edge inequality also at the forced lower threshold.
    for p in lower:
        for axis in range(3):
            if p[axis] == order:
                continue
            i, j = p[:axis] + p[axis + 1:]
            q = list(p)
            q[axis] += 1
            assert max(0, i+j-order) <= lower[tuple(q)] - lower[p] <= min(i,j)

    for intermediate, bit in enumerate(1 << i for i in range(len(thresholds))):
        for source, destinations in enumerate(below):
            if destinations & bit:
                below[source] |= below[intermediate]
    above = [0] * len(thresholds)
    for source, destinations in enumerate(below):
        for destination in set_bits(destinations):
            above[destination] |= 1 << source
    assert all(a & b == 1 << i for i, (a, b) in enumerate(zip(above, below)))

    @lru_cache(None)
    def count(remaining):
        if remaining == 0:
            return 1
        component = 0
        frontier = remaining & -remaining
        while frontier:
            component |= frontier
            neighbors = 0
            for node in set_bits(frontier):
                neighbors |= below[node] | above[node]
            frontier = neighbors & remaining & ~component
        if component != remaining:
            return count(component) * count(remaining ^ component)
        pivot = max(set_bits(remaining), key=lambda node: min(
            popcount(below[node] & remaining), popcount(above[node] & remaining)))
        return count(remaining & ~below[pivot]) + count(remaining & ~above[pivot])

    total = count((1 << len(thresholds)) - 1)
    print(order, len(thresholds), total, count.cache_info(), flush=True)
    return total


def popcount(value):
    return bin(value).count("1")


if __name__ == "__main__":
    for n in range(1, 6):
        audit(n)
