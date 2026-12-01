# When does the previous axis change the next center phase?

## Question

A single center can identify a previous axis from a labeled shell
snapshot after a directionally uniform intermediate tick. Does
changing the location of that previous impulse change the next
center phase under a fixed new intervention?

This test distinguishes the observer's available information from
the information used by a particular update law.

## Fixed intervention and observable

Use the periodic 27-site cell and the count-based update from
[the axis-memory test](axis-memory-after-a-uniform-shell-snapshot.md).
At each site, $P$ and $N$ are the counts of positive and negative
axis proposals. The update is

$$
c_{\mathrm{next}}=2c-p+H(P,N)\pmod 3.
$$

Use the already identified regime $H(12,0)=-1$ with polarity
reversal $H(N,P)=-H(P,N)$. This is a conditional calculation.
It introduces no new value for an undetermined entry of $H$.

1. At tick −1 all phases are zero.
2. At tick 0 give both endpoints of axis M the same kick $k$,
   where $k$ is either positive or negative.
3. Evolve twice. At tick 1 only the origin has phase $k$.
   At tick 2 the origin still has phase $k$, both endpoints
   of M have phase $-k$, and the other 24 sites have phase zero.
4. Choose two distinct axes A and B. At tick 2 **add** $k$ to
   their four endpoints. Keep the tick-1 memory layer unchanged.
   Adding a kick to an already marked endpoint is different
   from overwriting that endpoint.
5. Update once and read the origin phase at tick 3. Equivalently,
   the observer can retain its phase at tick 2 and read the signed
   increment at tick 3. The two targets differ by the known $k$.

For a matched comparison, keep A, B and k fixed and vary M.
In every trial the origin has the same two-layer memory $(k,k)$
immediately before the final update.

## Case 1. The previous axis belongs to the new pair

It suffices first to take $k=+1$. The endpoints of M had phase
−1 and the new impulse brings them to zero. The endpoints of the
other stimulated axis reach +1, equal to the center phase.
The remaining eleven axes also have endpoints at zero.

The center therefore receives twelve negative proposals and one
zero proposal. Polarity reversal and the existing regime give
$H(0,12)=+1$. The next center phase is

$$
2(1)-1+1=-1\pmod 3.
$$

For either initial sign, the result is $-k$. For each fixed new
pair, exactly two choices of M give this overlap.

## Case 2. The previous axis lies outside the new pair

Again take $k=+1$. The two axes A and B now match the center
phase and give zero proposals. The endpoints of M remain at −1;
relative to the center at +1, their proposal is +1. The other
ten axes have endpoints at zero and give negative proposals.

Define $t=H(1,10)$. Then polarity reversal fixes $H(10,1)=-t$.
For general $k$ the next center phase is

$$
c_{\mathrm{next}}=k(1+t)\pmod 3.
$$

This formula applies both when M lies in the plane spanned by
A and B and when M lies outside it. The two geometries have
identical proposal counts at the origin.

| Undetermined entry $t$ | M overlaps the pair | M lies outside the pair | Does moving M across the overlap boundary change the reading? |
|---|---|---|---|
| −1 | $-k$ | $0$ | Yes |
| 0 | $-k$ | $k$ | Yes |
| +1 | $-k$ | $-k$ | No |

The three rows are alternative laws still compatible with the
stated constraints. They are not three outcomes assigned equal
probabilities. Conversely, an independently justified or measured
nonoverlap response would fix this entry uniquely: $t=k\,c_{\mathrm{next}}-1$.

## What the experiment establishes

For a fixed A, B, the 13 possible past axes comprise two active
members, two other axes in their plane, and nine outside that
plane. Thus the available labeled shell can distinguish three
incidence classes, while the origin update in this protocol uses
at most two response classes. In the last row of the table even
the overlap distinction disappears from the next origin phase.

This is a one-tick conclusion. It does not assert that the rest
of the cell has identical subsequent histories. Common phase
shifts, global sign reversal, and exchange of endpoints preserve
the comparison after transforming the readings accordingly.
No energy observable is specified.

## Reproduction on the complete cell

Python 3, standard library. The direct calculation updates all
27 sites. For entries not used in the derivation it employs a
fixed additive completion. Varying the one free response across
all three trits tests every row of the analytical table.

```python
from itertools import combinations, product

SITES = tuple(product(range(3), repeat=3))
ORIGIN = (0, 0, 0)


def negative(v):
    return tuple((-x) % 3 for x in v)


AXES = tuple(v for v in SITES if any(v) and v < negative(v))


def endpoint(site, axis, sign):
    return tuple((x + sign * d) % 3 for x, d in zip(site, axis))


LINES = {
    site: tuple(
        (endpoint(site, axis, -1), endpoint(site, axis, 1))
        for axis in AXES
    )
    for site in SITES
}


def correction(positive, negative_count, response):
    special = {
        (12, 0): -1,
        (0, 12): 1,
        (1, 10): response,
        (10, 1): -response,
    }
    return special.get((positive, negative_count), positive - negative_count)


def step(previous, current, response):
    following = {}
    for site, lines in LINES.items():
        center = current[site]
        positive = negative_count = 0
        for left, right in lines:
            if current[left] == current[right]:
                delta = (current[left] - center) % 3
                positive += delta == 1
                negative_count += delta == 2

        following[site] = (
            2 * center - previous[site]
            + correction(positive, negative_count, response)
        ) % 3
    return following


zero = dict.fromkeys(SITES, 0)
trials = 0

for kick, response, old_axis in product((1, 2), range(3), AXES):
    initial = zero.copy()
    initial[old_axis] = initial[negative(old_axis)] = kick
    first = step(zero, initial, response)
    second = step(initial, first, response)
    assert first[ORIGIN] == second[ORIGIN] == kick

    for a, b in combinations(AXES, 2):
        prepared = second.copy()
        for axis in (a, b):
            for site in (axis, negative(axis)):
                prepared[site] = (prepared[site] + kick) % 3

        observed = step(first, prepared, response)[ORIGIN]
        if old_axis in (a, b):
            predicted = -kick
        else:
            predicted = kick * (1 + response)
        assert observed == predicted % 3
        trials += 1

assert trials == 6084
print("Verified 6,084 full-cell intervention trials.")
```

## Next discriminating test

Hold the new pair fixed. Compare two past axes that are both
outside the pair, one in its plane and one outside its plane.
At tick 3 the center phase is provably identical. Compare the
labeled shell departures at that tick, then the origin proposals
at tick 4.

This locates the next possible point of distinction: whether a
geometric relation lost in one central count can propagate through
the surrounding sites and return later as a difference available
to the same center. Record every newly consulted entry of H before
drawing a conclusion about that later response.
