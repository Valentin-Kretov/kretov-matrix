# Recovering the center phase from 13 antipodal pairs

## Question

Can an observer recover the phase of the center by reading its
26 neighbors? The 0–26–27 structure supplies 13 pairs of opposite
positions. This note identifies a phase relation that makes recovery
possible and gives a test for when that relation fails.

## Assumptions

All phases belong to the cycle $\mathbb Z/3\mathbb Z$, written as
$\{-1,0,+1\}$. All equations below use arithmetic modulo 3.
The symbol $c$ denotes the phase at the central position in one
snapshot. It may take any of the three values.

Let $p_i$ and $q_i$ be the phases at opposite ends of axis $i$.
Consider the hypothesis that each pair has opposite phase offsets
relative to the same center:

$$
p_i-c=-(q_i-c), \qquad i=1,\ldots,13.
$$

Pair membership comes from the matrix structure. The equation is
an additional, testable hypothesis about a snapshot. It imposes no
restriction on the choice of sign used to label the ends of an axis.

## Exact recovery criterion

From the two readings on each axis, compute

$$
h_i=-(p_i+q_i).
$$

**A common center phase exists exactly when all 13 values of $h_i$
agree. When it exists, it is unique.**

Proof. The offset equation is equivalent to $p_i+q_i=2c$.
In the ternary cycle, $2c=-c$, so each pair requires
$c=-(p_i+q_i)=h_i$. If two axes give different values, no phase
satisfies both equations. If all values agree, substitution verifies
all 13 equations. If the actual central phase is available, it can
be checked against the recovered value.

For example, a pair with phases $(0,+1)$ gives $h_i=-1$.
Relative to $-1$, its two offsets are $+1$ and $-1$.
Swapping the ends leaves the result unchanged. Advancing both
readings by one phase advances the recovered center by one phase.

## Why the total can hide a broken pair relation

On a consistent shell, summing all pair equations gives

$$
\sum_{i=1}^{13}(p_i+q_i)=26c=-c.
$$

Thus the negative shell sum also recovers $c$ on this domain.
The converse fails. Start with every phase equal to zero.
Change one endpoint of the first axis to $+1$ and one endpoint
of the second axis to $-1$. The shell sum still gives zero.
The two affected axes now give $h_1=-1$ and $h_2=+1$.
The other eleven give zero. No common center satisfies the shell.

This gives two snapshots with the same shell sum and different
internal consistency. Keeping the 13 pair readings distinguishes
them even when the aggregate is unchanged.

## Exhaustive verification

For a chosen center, each axis admits three possible offsets $t_i$:

$$
(p_i,q_i)=(c+t_i,c-t_i).
$$

Each choice of the center and 13 offsets produces one distinct
admissible snapshot. Conversely, an admissible snapshot determines
each offset by $t_i=p_i-c$. The enumeration therefore covers the
entire stated domain exactly once.

| Check | Result |
|---|---:|
| Admissible snapshots, $3^{14}$ | 4,782,969 |
| Snapshots per center phase, $3^{13}$ | 1,594,323 |
| Individual pair recoveries checked | 62,178,597 |
| Incorrect pair recoveries | 0 |
| Incorrect shell-sum recoveries on admissible snapshots | 0 |

### Reproduction

Run with Node.js. The code stores phases as residues `0`, `1`, `2`,
where `2` represents `-1`.

```javascript
const mod3 = value => ((value % 3) + 3) % 3;
const recoverPair = (left, right) => mod3(-left - right);
const axisCount = 13;
const offsetPatterns = 3 ** axisCount;

let snapshots = 0;
let pairErrors = 0;
let shellErrors = 0;

for (let center = 0; center < 3; center++) {
  for (let pattern = 0; pattern < offsetPatterns; pattern++) {
    let digits = pattern;
    let shellSum = 0;

    for (let axis = 0; axis < axisCount; axis++) {
      const offset = digits % 3;
      digits = Math.floor(digits / 3);

      const left = mod3(center + offset);
      const right = mod3(center - offset);
      shellSum += left + right;

      if (recoverPair(left, right) !== center) pairErrors++;
    }

    if (mod3(-shellSum) !== center) shellErrors++;
    snapshots++;
  }
}

console.log({ snapshots, pairErrors, shellErrors });
```

## Consequence for the model

The 13 pairs provide an internal consistency test that requires
neither a distance scale nor a preferred axis. An observer can
compute all pair readings before consulting the central site.

The open dynamical question is precise. Starting from a consistent
snapshot, does the proposed local evolution keep all 13 recovered
values equal to the new central phase at the next tick? If equality
fails, the individual readings identify the axes where it fails.
This distinguishes a relation preserved by the dynamics from one
imposed only on the initial state.
