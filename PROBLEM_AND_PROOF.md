# Problem and proof

**Theorem.** There are exactly **431,712,278,366** order-five corner-sum hypermatrices on fixed coordinate axes. Carnevale and O’Brien define the set in Definition 3.1 and tabulate its cardinalities through order four. [Original source, §§3 and 7](https://arxiv.org/abs/2605.25727)

## Which arrays count?

An array assigns an integer to each lattice point of the cube from 0 to n inclusive. A coordinate-zero face is zero. With one coordinate n the entry is the product of its other two coordinates. On a unit edge directed along an increasing coordinate, if the other two coordinates are a and b, the allowed differences are all integers from ℓ(a,b) = max(0,a+b−n) through h(a,b) = min(a,b). The axes retain their labels. Permuting axes can therefore give another counted array.

## Count by planes

Hold the first coordinate at i. For each second coordinate j, generate the row in k by choosing n increments from [ℓ(i,j),h(i,j)] that sum to ij. Starting at zero and taking prefix sums reconstructs the row uniquely. Append rows in increasing order of j, testing their differences at each k against [ℓ(i,k),h(i,k)]. This constructs exactly the legal planes. The j = 0 and j = n row bounds are singletons and automatically enforce the prescribed boundary rows.

A preceding plane A and a next plane B fit together exactly when B(j,k)−A(j,k) lies in [ℓ(j,k),h(j,k)] at all sites. On the boundary the fixed face values already imply that test. All other sites are checked. A full array restricts to a unique plane path, and a plane path satisfies every face and edge condition.

Give the initial zero plane weight one. At each step add every compatible predecessor’s weight to its successor. By induction, each weight counts partial arrays ending in that plane. There is a unique final plane with entries jk, so its weight is the answer. [Plane counter](verification/planes.py) · [Replay output](receipts/planes.txt)

| First coordinate | Legal planes | Paths ending anywhere at this layer |
| ---: | ---: | ---: |
| 0 | 1 | 1 |
| 1 | 429 | 429 |
| 2 | 12,844 | 1,436,794 |
| 3 | 12,844 | 3,229,445,598 |
| 4 | 429 | 431,712,278,366 |
| 5 | 1 | **431,712,278,366** |

The code represents a set of compatible predecessor planes by a bit mask. To sum their multiplicities it groups all predecessors by each binary digit of their weights, counts the members of the compatible set with that digit, and multiplies their number by the corresponding power of two.

## Count by thresholds

A line with fixed coordinates a,b begins at 0 and ends at ab. At position t its value lies between max(tℓ, ab−(n−t)h) and min(th, ab−(n−t)ℓ). Intersect these ranges in all three directions at each point p, giving [L(p),H(p)]. Introduce a Boolean threshold for every integer s strictly above L(p) and at most H(p). Its meaning is C(p)≥s. Thresholds through L(p) are already true. Those above H(p) are false.

Each true threshold implies the preceding one at that point. Along an increasing edge p→q, a true (p,s) forces (q,s+ℓ), and a true (q,s) forces (p,s−h). A legal array satisfies all these implications. Conversely the true thresholds form an initial segment at each point. Taking the greatest true threshold, including the forced lower value, reconstructs an array. The two implications impose respectively both inequalities on every difference. The code checks the forced-lower-bound cases and checks that every free threshold's implication stays within the target upper bound.

Orient the resulting order downward along implications and take transitive closure. Antisymmetry is checked for each input. The legal assignments correspond exactly to ideals. At order five there are 112 free thresholds. To count the ideals of the remaining poset, pick one threshold x. Including it forces its remaining lower set. Omitting it forces its remaining upper set to be absent. Add the two residual counts. Disconnected comparability components contribute independent factors, and the empty set contributes one. This calculation yields the same 431,712,278,366 arrays. [Threshold counter](verification/thresholds.py) · [Replay output](receipts/thresholds.txt)

A third program fills columns in alternating directions across layers and sums the multiplicities of equal frontier states. All three computations give 1, 2, 35, and 62,858 for n = 1 through 4. A one-unit change in the asserted order-five value is rejected. [Column counter](verification/columns.py) · [Negative control](receipts/negative-control.txt)
