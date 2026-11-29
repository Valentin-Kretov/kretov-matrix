# Three relative readings complete the line-balance record

## Measurement fixed before testing

Use the periodic cell $V=(\mathbb Z/3\mathbb Z)^3$ and take the
central site as the origin. Let $f(x)$ denote either a phase snapshot
or the signed change between two snapshots. All operations on phases
are modulo three.

Record the sum of $f$ on each of the 117 labeled three-site lines.
Choose three axes in advance and designate one endpoint $v_i$ on
each. Record three additional trits:

$$
r_i=f(v_i)-f(0),\qquad i=1,2,3.
$$

For a change between snapshots, these trits are obtained by taking
the difference of the corresponding relative readings across the
two snapshots. The reconstruction target is $f(x)-f(0)$ at every
site. No bound is placed on the number of changed sites.

## Exact recovery theorem

The record determines the entire relative field if and only if
$v_1,v_2,v_3$ span the ternary cell.

From the [line-balance result](phase-defect-reconstruction.md),
two fields with the same line sums differ by an affine field

$$
h(x)=a+b\cdot x,\qquad b\in V.
$$

The constant $a$ cancels in every relative reading. The difference
between the two candidates at directed reading $i$ is therefore
$b\cdot v_i$. Independent directions force $b=0$ when all three
readings agree. The candidates then differ only by a common phase
shift, so their relative fields coincide everywhere.

If the directions span only a plane, there is a nonzero $b$ with
$b\cdot v_i=0$ on that entire plane. The gradient $h(x)=b\cdot x$
then escapes all 117 line balances and all three extra readings.
This proves necessity as well as sufficiency.

## Why three trits are necessary

Fix any attainable line-balance record. It admits 81 complete
fields, or 27 distinct relative fields after common phase shifts
are identified. Two additional trits can distinguish at most nine
outcomes. Three trits are therefore a lower bound even if the
extra readings are allowed to be nonlinear functions of the field.
The independent-axis construction attains that bound.

## How to reconstruct the field

Choose the three coordinate directions as the reading axes. Solve
the line-balance equations modulo three for any compatible field
$g$. At each selected endpoint, compute the discrepancy

$$
d_i=r_i-\bigl(g(v_i)-g(0)\bigr).
$$

Write a site as $x=x_1v_1+x_2v_2+x_3v_3$. Its reconstructed
relative phase is

$$
f(x)-f(0)=g(x)-g(0)+d_1x_1+d_2x_2+d_3x_3.
$$

The formula gives the same answer for every compatible starting
solution $g$. Reversing a reading axis reverses both its reading
and the corresponding coordinate. Their product is unchanged.

## Exhaustive check of axis choices

There are 13 unoriented axes. For each of their 286 unordered
triples, the calculation evaluated all 27 gradients $b$ and
counted the distinct triples of readings $(b\cdot v_i)_{i=1}^3$.

| Axis choice | Distinct gradient readings | Number of triples |
|---|---:|---:|
| Three axes spanning the cell | 27 | 234 |
| Three axes in one plane | 9 | 52 |

An independent count gives the same result. Each plane through
the origin contains eight nonzero sites, hence four axes. There
are 13 such planes, one for each nonzero normal up to sign.
A dependent triple belongs to exactly one plane, giving
$13\binom{4}{3}=52$ dependent triples and $286-52=234$
independent triples.

For a concrete failed choice, take axes along $(1,0,0)$,
$(0,1,0)$ and $(1,1,0)$. The nonuniform field $h(x)=x_3$ gives
zero on all three readings and on every line balance. Replacing
the third axis by $(0,0,1)$ makes that gradient visible.

## Experimental boundary and next test

A trapped-ion experiment demonstrated preparation and detection of
all three eigenstates of a microwave-dressed three-level system.
Its measured observable is a single-ion basis-state outcome.
Comparison with this theorem requires an encoding and a measurement
protocol for the labeled relative and line readings of the same
27-site configuration. [Physical Review A 91, 012322 (2015)](https://doi.org/10.1103/PhysRevA.91.012322)

The next model test is to replace access to a complete snapshot
with delivery of readings under the project's local update rule.
Record the source tick of each reading and the tick at which it
reaches the observer. Determine whether the observer can recover
one common source snapshot while the medium continues to evolve.
That test addresses the remaining physical question: what part of
the mathematically recoverable field can one internal observer
actually know at a given tick?
