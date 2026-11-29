# 124. First local transmission and confinement of finite preparations

[Reversible phase-memory rule](./123-reversible-phase-memory-and-local-recurrence.md)

## Observation conditions

Use the 26-neighbor graph and the synchronous rule of step 123.
A node selects the most frequent current phase among its neighbors.
At a tie it uses its own current phase. Write this selection as
$m_i(t)$. The update is

$$
\phi_i(t+1)=m_i(t)+\phi_i(t)-\phi_i(t-1)\pmod 3.
$$

Compare with the active synchronized solution $b(t)=b(0)+t$
modulo three. A local arrival is the first departure of a previously
unperturbed node from this reference. For the seed-size test,
the previous layer is synchronized and only the current layer
is perturbed.

## Exact minimum seed for a new arrival

With at most 13 perturbed sites, every node in the prepared set
has at most 12 perturbed neighbors. Its selector returns the
background. Outside the set, at most 13 neighbors can differ.
The background wins or ties for first place. At a tie the
exterior node uses its own background phase.

Consequently the selector returns the background everywhere.
The deviation recurrence of step 123 holds on the prepared set,
and zero deviations stay zero outside it. Induction gives this
conclusion for every subsequent update.

For sufficiency, shift 14 neighbors of a background probe. Let
$p,m$ count the two nonbackground phases among those neighbors.
The remaining 12 neighbors are on the background. A first-step
arrival occurs precisely for

$$
(p,m)\in\{(14,0),(13,1),(1,13),(0,14)\}.
$$

These four patterns give 30 signed assignments per chosen
14-site support. Thus a fixed probe has
$30\binom{26}{14}=289731000$ minimal first-step preparations.
This counts preparations, not their physical probabilities.

## Why a finite perturbation cannot travel arbitrarily far

On the infinite graph, take a finite coordinate box containing
all deviations in both initial phase layers. Coordinates here
label the graph adjacency. No Euclidean distance enters the proof.

Any exterior node lies beyond at least one face of the box.
If it is adjacent to the box, only one of the three offsets along
that face's index direction can enter it. The two remaining
index directions give at most $3\times3=9$ neighbors inside.
Farther exterior nodes have none.

Suppose both stored layers agree with the synchronized background
outside the box. Every exterior node has at least 17 current
background neighbors, so its selected phase is the background.
Its two local phase layers then give the next background value
under the update. Induction shows exact agreement outside the
same box for all future times.

The argument allows arbitrary evolution inside the box. It also
allows new arrivals at previously unperturbed interior sites.

## Recurrence and physical scope

A finite box has finitely many two-layer phase configurations.
Together with the three possible background phases these form
a finite forward-invariant state set. The update is injective
by the inverse in step 123, hence acts as a permutation on that
set. Every finite preparation on this background is periodic
from the outset. This argument gives no short universal period
and imposes no particular winding pattern.

## Independent checks

Enumerating all 378 neighboring phase-count triples of total
26 gives a minimum of 14 changed neighbors for a first-step
arrival at a background probe.

A separate simulation used a periodic 9-by-9-by-9 graph and
computed the actual neighborhood selector at each node. In 24
preparations, 14 distinct neighbors of a central probe were
shifted, with either all shifts equal or one shift reversed.
The probe responded at the first update in every trial. Across
18 updates per trial, all deviations remained within the initial
3-by-3-by-3 containing box.

These results apply to the specified local selector, phase
memory, adjacency and synchronized background. Propagation on
a structured active background is a separate dynamical question.
