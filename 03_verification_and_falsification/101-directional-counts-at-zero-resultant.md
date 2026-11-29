# 101. Directional counts at zero resultant

[Balanced triples](./86-center-balance-and-impulse-direction.md) ·
[Axial fraction and weak mixing](./100-axial-shell-fraction-and-cms-weak-mixing.md)

## What does an oriented readout count?

Fix a nonzero reference vector $n$. For a selected set $A$ of
shell directions, retain the three counts $N_-$, $N_0$, $N_+$
according to the sign of $n\cdot v$. Define the signed count
difference as $D_n(A)=N_+-N_-$. Each selected site contributes
one count. A zero projection records a transverse direction.

The vector balance condition is $\sum_{v\in A}v=0$.
It ensures that the signed projection *magnitudes* sum to zero.
The signed *counts* can still differ.

## Why the axial fraction alone gives zero signed count

If $A$ contains both ends of every selected pole pair, inversion
exchanges positive and negative readings and preserves transverse
readings. Hence $D_n(A)=0$ for every reference direction $n$.
The proof also applies to weighted counts if the two ends of each
pair carry equal weight.

Every union of complete radial classes has this symmetry.
The six axial sites constitute the fraction $3/13$ of the shell.
Their directional counts depend on the reference, as follows:

| Reference $n$ | Axial sites $(N_-,N_0,N_+)$ | Full shell $(N_-,N_0,N_+)$ |
|---|---|---|
| $(1,0,0)$ | $(1,4,1)$ | $(9,8,9)$ |
| $(1,1,0)$ | $(2,2,2)$ | $(9,8,9)$ |
| $(1,1,1)$ | $(3,0,3)$ | $(10,6,10)$ |

Enumeration over the eight radial-class selections and all 26
shell references verified zero signed count in all 208 cases.
The inversion proof extends to references outside that finite set.

## How a balanced triple gives a directional count

For the triple
$A=\{(1,0,0),(0,1,0),(-1,-1,0)\}$ and reference $n=(1,1,1)$,
the projections are $1,1,-2$. Their sum is zero and $D_n(A)=1$.
The inverted triple gives $D_n(-A)=-1$ for the same reference.

More generally, three real projections summing to zero either
include a zero or occupy both signs. With one zero, the other two
cancel; with no zeros, one sign occurs twice and the other once.
Thus $D_n(A)$ can only be $-1$, $0$ or $+1$.

| Signed count difference | Triple–reference combinations |
|---|---:|
| $-1$ | 156 |
| $0$ | 832 |
| $+1$ | 156 |
| **Total** | **1,144** |

To reproduce the count, enumerate unordered three-site subsets
of the shell, retain those with zero coordinate sum, and evaluate
the signs of their projections on each of the 26 shell references.
There are 44 retained triples. Inversion pairs their records
exactly, providing an independent check on the two nonzero counts.

## What the experimental comparison still requires

CMS extracts the effective leptonic weak mixing parameter from
Drell–Yan angular data. The ternary count above describes a
geometric readout. Comparing it quantitatively with those data
requires a preparation rule, a correspondence between the
experimental angle and the reference $n$, and a law assigning
contributions to the observed events.

In particular, equal contributions from $A$ and $-A$ at fixed $n$
cancel in the signed count. A surviving response requires a
specified relation that distinguishes these orientations in the
prepared or selected events. The axial shell fraction supplies
no such relation by itself.

[CMS measurement and angular observables](https://cms-results.web.cern.ch/cms-results/public-results/publications/SMP-22-010/index.html)
