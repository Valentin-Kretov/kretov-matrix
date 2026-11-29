# 122. Winding updates in an active ternary phase network

[Minimal winding preparations](./121-minimal-phase-winding-on-an-active-background.md)

## What changes a winding reading?

Consider two successive phase records on the same graph.
Let B return the balanced representative in {-1,0,+1} modulo three.
On an oriented link from i to j, write

$$
d_{ij}=B(\phi_j-\phi_i),\qquad
\tau_i=B(\phi'_i-\phi_i),\qquad
d'_{ij}=B(\phi'_j-\phi'_i).
$$

Define the signed integer carry on that link by

$$
q_{ij}=\frac{d_{ij}+\tau_j-\tau_i-d'_{ij}}{3}.
$$

The numerator is divisible by three because both link expressions
represent the same final phase difference. The carry is therefore
fixed by the two records. It changes sign when the link is reversed.

For a closed oriented walk C, let
$W(C)=\frac13\sum_{ij\in C}d_{ij}$. The node increments telescope,
giving the exact update identity

$$
W'(C)-W(C)=-\sum_{ij\in C}q_{ij}.
$$

Thus winding on a given loop is preserved exactly when the net
carry around that loop vanishes. Carries can occur on individual
links and cancel. If every node advances by the same phase increment,
each link reading stays fixed and every carry is zero.

This identity compares snapshots. It requires neither a metric nor
an assumption about which local transitions the dynamics permits.

## Exhaustive triangle check

Independently enumerate all 27 initial and 27 final assignments on
an oriented triangle. Compute both winding readings directly.
Then compute the three carries from the node increments and
compare their negative sum with the observed winding change.

| Change in winding | Ordered snapshot pairs |
|---:|---:|
| −2 | 9 |
| −1 | 126 |
| 0 | 459 |
| +1 | 126 |
| +2 | 9 |

All 729 comparisons satisfy the identity. The counts classify
possible snapshot pairs; a transition law must supply any rates.

## Control rule: copying the dominant neighboring phase

As a test rule, each node reads its 26 neighbors at the current
update. If one phase occurs most often, the node adopts that
phase advanced by one modulo three. At a tie it advances its
own phase by one. Use a common synchronous schedule for this
control. No tie occurs in the preparations below.

A synchronized background follows the cycle exactly. Compare it
with the same background after shifting one node, or two adjacent
nodes, before the update. Every receiving neighborhood still has
at least 24 entries at the original background phase. All nodes
therefore produce precisely the unperturbed next state.

In the two-node preparation with opposite shifts, the initial
winding triangles disappear on this first update. The carry
identity accounts for the winding change on each loop. From the
next snapshot onward the two preparations have identical phase
records. The control has no buffer in which a difference can
survive.

## Implication for operational geometry

The graph admits a one-link route from a perturbed node to its
neighbor. Yet under this control the perturbation produces no
new phase difference from the background at any previously
unperturbed node. A phase-arrival measurement on this preparation
therefore cannot use link count alone as its travel time.

A candidate rule for a mobile or persistent defect must distinguish
some affected local preparations that this control merges. The
next comparison can hold the graph, active background and initial
shifts fixed while varying the proposed local memory or response
to relative phases. Persistence should be tested on the evolving
phase relations; an internal clock still requires its own readout.
