# Predicting a four-tick arrival before emission

## Observable and domain

Use the nine-site periodic ring with the existing two-layer update.
Site 0 is the source. Site 1 is the receiver. At tick zero, add a
known trit $k\in\{-1,+1\}$ to the current source phase. Keep the
previous layer unchanged. Arrival is the first tick at which site 1
departs from its undisturbed phase.

The initial background advances one phase per tick. Write $s_i$ for
its phase at tick zero and $c=s_0$. All phase equations use arithmetic
modulo three. The predictor reads only $s_{-2},s_{-1},c,s_1,s_2$
and the sign of the intended perturbation.

## Five-site criterion

Within the complete family of advancing backgrounds on this ring,
the first arrival is at tick 4 exactly when

$$
s_{-1}=c=s_1,\qquad s_{-2}\ne c+k,\qquad s_2=c-k.
$$

Sufficiency follows from the local update below. Necessity on this
finite domain was independently checked against all 5,598 trials.
The claim does not yet extend to arbitrary initial histories or to
the full 27-site cell.

## Derivation

The selector $F(l,m,r)$ returns $l$ when $l=r$ and returns $m$
otherwise. An advancing background satisfies $F(s_{i-1},s_i,s_{i+1})
=s_i$ everywhere. Let $b(t)$ denote the complete signed departure
from this background and let $e_0$ be supported at the source.

**First tick.** For $b(1)$ to remain exactly $k e_0$, the selector
at the source must keep its old output after the middle input
changes. This requires equal neighbors. The advancing-background
condition then forces both neighbors to equal $c$.

At the right neighbor, the two outer inputs after injection are
$c+k$ and $s_2$. If they agree, the right neighbor responds at
once. Otherwise its selector keeps its own phase $c$. The same
calculation on the left uses $s_{-2}$. Consequently,

$$
b(1)=k e_0
\quad\Longleftrightarrow\quad
s_{-1}=c=s_1,\quad s_{-2}\ne c+k,\quad s_2\ne c+k.
$$

**Second and third ticks.** Under these conditions the selector
outputs remain at their background values through the first
update. With two successive deviation layers both equal to
$k e_0$, their contributions cancel in the next update. Once
the current deviation is zero, the memory term supplies the
opposite sign:

$$
b(0)=k e_0,\quad b(1)=k e_0,\quad b(2)=0,\quad b(3)=-k e_0.
$$

**Fourth tick.** The right neighbor now sees outer inputs $c-k$
and $s_2$ in the frame of the advancing background. Its selector
changes exactly when $s_2=c-k$. Its signed departure is then
$-k$. This gives the five-site criterion above.

## Independent checks

The predictor was compared with direct evolution of the absolute
phases. A second calculation used deviations and ran every
first-tick-retained trial until detection or an exact return of
both deviation layers.

| Quantity | Exact count |
|---|---:|
| Advancing backgrounds × two source signs | 5,598 |
| First tick retains exactly the source perturbation | 576 |
| Predicted and observed first arrivals at tick 4 | 234 |
| False positives / false negatives | 0 / 0 |
| First-tick-retained trials with permanent silence at site 1 | 342 |

The silence certificates had return periods of 6, 10, 14, 18, 22,
and 30 ticks, with counts 210, 78, 36, 6, 6, and 6 respectively.
A return of the complete state certifies repetition at all future
ticks under the deterministic update.

## Why the nearest neighbors alone are insufficient

Use digits `0`, `1`, `2` for phases `0`, `+`, `−`, and read sites
in order from 0 through 8. Compare `000000000` with `001100000`.
Apply the same negative impulse in both trials. The source and
both nearest neighbors initially read zero in both backgrounds.

The uniform background leaves site 1 permanently silent. In the
second background, site 2 has phase `+`, which equals $c-k$.
Site 1 first departs at tick 4. Hence a predictor restricted to
the source and its nearest neighbors cannot always decide this
question, even with the source sign supplied.

## Symmetries and interpretation

Every condition compares phases relative to $c$. A common phase
advance leaves the prediction unchanged. Reversal of all phase
signs together with the impulse sign also preserves it. Reflecting
the ring exchanges the left and right criteria and moves the
receiver to site $-1$.

The zero layer at tick 2 is a cancellation in the measured phase
departure. The previous layer still contains information. No energy
observable is defined in this test, so the cancellation establishes
no energy loss or energy conservation claim.

## Experimental boundary and next test

Propagation failure has been observed in a discrete nonlinear
electrical lattice. That experiment investigated a propagating front
and coupling conditions. The ring calculation predicts a signed
single-site departure from an advancing ternary background. A
quantitative comparison would require matching the preparation,
observable, and time unit in advance.
[Physical Review E 64, 027102](https://doi.org/10.1103/PhysRevE.64.027102)

For delay 8, first group histories by the same five initial phases
and source sign used here. If any group contains both a delay-8
arrival and another outcome, exhibit the two histories. That pair
would prove that predicting delay 8 requires information absent
from this five-site record.
```
