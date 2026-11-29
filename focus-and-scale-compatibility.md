# When do a change of focus and a change of scale agree?

## Observable fixed before comparison

Take two 27-site blocks, A and B, at the same source tick. Every
site carries a phase in the cycle {−1, 0, +1}. Each block retains
its site labels and its designated structural center.

Let $x_A,x_B$ be the phase configurations and $c_A,c_B$ the phases
of the two observers' reference sites. Let $G$ be the same specified
coarse-graining rule on both blocks. The quantity to be recovered is
the relative phase of the two meta-sites:

$$
\Delta=G(x_B)-G(x_A)\pmod 3.
$$

This choice matters. Two procedures agree only if they recover this
same quantity from the same snapshot.

## Two routes to the same reading

Assume that advancing every phase by $d$ advances the output of
the rule by $d$:

$$
G(x+d)=G(x)+d.
$$

The designated structural site, if used by $G$, stays fixed when
the reference changes.

In the first route, apply $G$ to each block in a common reference
and subtract the two outputs. In the second route, each observer
first expresses its block relative to its own zero and then applies
$G$. The local outputs are

$$
u_A=G(x_A-c_A)=G(x_A)-c_A,\qquad
u_B=G(x_B-c_B)=G(x_B)-c_B.
$$

Consequently the exact comparison is

$$
\boxed{\Delta=u_B-u_A+(c_B-c_A)\pmod 3.}
$$

The last term is measurable reference information. Its coefficient
and sign follow from the two readings. No fitted factor enters.

## What two local zeros leave undetermined

For disjoint blocks with no constraint linking their phases,
advance all phases in B by one trit, including its reference.
Every local reading in B stays the same. All readings in A stay
the same as well. Yet $\Delta$ advances by one. Repeating the shift
realizes all three target values with identical local records.

Thus one additional trit is necessary in the worst case, and the
reference difference $c_B-c_A$ is sufficient. This is an ambiguity
of the available records. It does not assert that the medium
physically makes an arbitrary choice.

If the observers both read a labeled site $X$ at the same tick,
their local readings already contain the missing trit:

$$
r_A(X)-r_B(X)
=(\phi_X-c_A)-(\phi_X-c_B)=c_B-c_A.
$$

A second shared site must give the same answer under this protocol.
Disagreement is a direct test for inconsistent readings, site
identification, or source times.

## What scales to 27 blocks

For $m$ disjoint blocks whose common phase shifts are independent,
local observations admit $3^{m-1}$ different assignments of
relative meta-phases. One global shift cancels from every target
difference. Hence at least $m-1$ independent trits of alignment
information are required. Differences along any spanning tree
suffice: sum the oriented edge readings along the path connecting
the chosen centers.

For 27 blocks the minimum is 26. Shared observations may already
provide some or all of these trits. In any closed comparison loop,
the oriented reference differences sum to zero at a common tick.
Under this additive rule, returning by another path cannot by
itself reverse phase orientation.

## Counterexample: moving the structural center

Consider the candidate rule that takes the most frequent phase
when the maximum is unique and the designated center's phase when
the maximum is tied. Prepare a block with nine sites of each phase.
Let site A carry 0 and site B carry +1.

With A designated as the structural center, the coarse phase is 0.
Changing the coordinate reference to B makes the output read −1
relative to B; conversion back to the original reference gives 0,
as required. If B is instead designated as the tie-breaking site,
the coarse phase in the original reference becomes +1. No site
has changed phase between the two evaluations.

This exposes a decision for the physical model. If the focus only
sets the reference, the two routes agree after alignment. If the
focus also selects which site decides a tie, moving it changes
the observable itself. The model must state which operation a
given observation performs.

## Independent checks and scope

The comparison identity was checked on all 81 assignments of the
two reference phases and two coarse phases. The candidate tie rule
was separately checked on all 1,134 classes defined by shell
multiplicities and center phase. Weighted by their multiplicities,
these classes cover all $3^{27}=7,625,597,484,987$ labeled block
states. All six combinations of common shift and sign orientation
preserved the expected transformation in every class.

Global phase transport here is a symmetry of the readout. The
calculation does not establish conservation of energy, a unique
physical coarse-graining rule, or compatibility with time evolution.

## Measurement comparison and next question

Geodetic leveling offers an operational comparison: it measures
height differences between rods and combines measured differences
along a survey route. This is a physical example of aligning local
relative observations. Its observable is height; this model's
observable is a trit at a specified source tick. No physical phase
value or uncertainty for the Kretov cell follows from leveling.
[NOAA National Geodetic Survey, Geodetic Digital Leveling](https://ngs.noaa.gov/GEOID/GSVS/geodetic-digital-leveling.shtml)

The next test concerns evolution. Take two fine-scale preparations
with identical local coarse readings and identical inter-center
alignment. Evolve both by the same specified microscopic rule and
compare the next aligned meta-phase difference. A discrepancy would
show that the present moment is consistently describable across
observers while its next observable state still depends on detail
lost during coarse-graining.
