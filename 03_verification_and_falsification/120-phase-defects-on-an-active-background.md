# 120. Phase defects on an active background

## The proposed change of ontology

Every node participates in the background rhythm. A disturbance is
a change in the phase relations carried by the network. Its motion
must be inferred from successive changes in those relations.

This proposal changes the scope of the isolated-pulse test.
A phase pattern can change through interactions with the background
even when no second localized disturbance is present. Whether
that happens depends on the update law.

## Two observables that need no angle or absolute phase

Let each node have a cyclic phase in {0,1,2}. For a directed
link from i to j, let its reading be the balanced representative
of the phase difference:

$$
d_{ij}=B(\phi_j-\phi_i),\qquad B(r)\in\{-1,0,+1\},
\qquad B(r)\equiv r\pmod 3.
$$

Reversing the link reverses its reading. Advancing all phases
by the same amount preserves every link reading. An active,
synchronized background can therefore have zero relative readings.

For three mutually linked nodes, choose an order of traversal
and define the signed winding

$$
W_{ijk}=\frac{d_{ij}+d_{jk}+d_{ki}}{3}.
$$

The phase differences telescope modulo three. Their integer sum
is between minus three and plus three, so W is exactly ternary.
The divisor is the length of one phase cycle.

| Winding | Phase assignments on the ordered triangle |
|---:|---:|
| −1 | 3 |
| 0 | 21 |
| +1 | 3 |

A nonzero winding occurs precisely when all three phases occur.
Reversing the traversal reverses its sign. A common phase advance
leaves it unchanged. The counts enumerate possible assignments;
they specify no occurrence probabilities.

The link and loop observables carry different information.
For phases (0,0,1), two links register a mismatch while the loop
has zero winding. Thus winding alone cannot detect every defect.
A nonzero winding is a candidate observable for circulation.
Its persistence or transport requires a dynamical test.

## An intrinsic check on the meaning of isotropy

Consider the existing graph realization with 26 neighbors at each
interior site. For a link joining i and j, count the nodes adjacent
to both ends. This count depends only on adjacency.

| Common neighbors of the link endpoints | Links from one site |
|---:|---:|
| 16 | 6 |
| 10 | 12 |
| 6 | 8 |

For verification, temporarily label sites by integer triples.
If adjacent sites differ on k coordinates, their closed
neighborhoods overlap on $2^k3^{3-k}$ sites. Removing the two
endpoints gives the counts above. The labels facilitate the
enumeration; an observer can obtain the same count by comparing
neighbor lists without measuring an angle.

Under the test assumption of one update per direct transmission,
all adjacent sites have the same first-arrival distance. Their
links still have three distinguishable neighborhood structures.
If a different graph is proposed, its adjacency counts must be
derived anew. Large-scale isotropy concerns the actual propagation
law and the coarse observable used to test it.

## First dynamical experiment

Prepare two copies with the same active background, boundaries
and update schedule. In one copy shift the phase at one node by
one position. Compare corresponding link readings and triangle
windings after each update. If the update is stochastic, specify
how the two copies share the background randomness.

Record the first difference at each link, the support of the
difference over time, and whether a localized pattern recurs
relative to the advancing background. These observations separate
propagation, loss of the initial mismatch, and persistent
localization. They do not presume a particle orbit.

A reproducible run needs a local phase-update rule, a background
preparation and an update schedule. The phase alphabet by itself
does not fix an exchange rate of 1/26. If all nodes are advanced
by an external synchronous schedule, that schedule is an explicit
assumption until an internal timing protocol is derived.
