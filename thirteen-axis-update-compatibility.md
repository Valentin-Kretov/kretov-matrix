# When do thirteen axes determine one center update?

## Question

One center reads 26 labeled shell sites arranged in 13 opposite
pairs. The one-axis update has already been tested on the ring.
Does extending that same local reading to every axis specify one
next phase for the center?

This note gives an exact answer on a balanced background, a minimal
conflict, and a count of the possible continuations in a precisely
defined class. No physical evolution law is selected by fitting.

## Local reading

All phases are in the ternary cycle. Let $p$ and $c$ be the
previous and current phases of the one center. On axis $i$, the
endpoint phases are $l_i,r_i$. Use the existing selector

$$
F(l,c,r)=
\begin{cases}
l,&l=r,\\
c,&l\ne r.
\end{cases}
$$

The proposal from axis $i$ and its signed departure from the
center's unforced continuation are

$$
q_i=F(l_i,c,r_i)+c-p,\qquad d_i=F(l_i,c,r_i)-c.
$$

Thus $q_i=2c-p+d_i$. An axis gives $d_i=+$ precisely when both
endpoints are $c+1$. It gives $d_i=-$ precisely when both are
$c-1$. The other seven ordered pairs give $d_i=0$.

## Exact result on a balanced background

Suppose each pair has opposite offsets relative to the center:

$$
l_i-c=-(r_i-c).
$$

For unequal endpoints the selector returns $c$. For equal endpoints
the common offset equals its own negative. Only zero has that
property in the ternary cycle. Thus every axis gives $d_i=0$ and

$$
c_{\mathrm{next}}=2c-p,\qquad c_{\mathrm{next}}-c=c-p.
$$

The center's phase increment is preserved in this update. The result
does not by itself establish that the next shell remains balanced.
That requires a simultaneous update of its sites.

Balance is sufficient for unanimity. It is not necessary: distinct
endpoint phases can give a zero proposal even when their offsets
are not opposite.

## Counting unanimous configurations

Fix $p,c$ and allow all 26 endpoint phases. All 13 departures are
zero in $7^{13}$ configurations. There is one configuration with
all departures positive and one with all departures negative.
Hence the exact unanimous count is

$$
7^{13}+2=96\,889\,010\,409
$$

out of $3^{26}=2\,541\,865\,828\,329$ shell configurations.
These are counts of preparations. No probability measure or
reachability assumption is used.

Starting with $p=c=0$ and an all-zero shell, changing one endpoint
cannot activate an axis. Changing both endpoints of the same axis
to $+$ produces the first possible conflict: one positive proposal
and twelve zero proposals. The same two positive changes on
different axes produce thirteen zero proposals.

## How much freedom survives the one-axis law?

Consider a deliberately restricted class of extensions. Let $P$
and $M$ count the axes giving positive and negative departures.
The other $13-P-M$ axes give zero. Write

$$
c_{\mathrm{next}}=2c-p+H(P,M).
$$

This restriction makes all axes interchangeable and removes all
information except their proposal counts. It is a test of
sufficiency, not an axiom about the physical identity of the
26 shell positions.

Impose the following conditions:

1. Reversing all polarities reverses the correction:
   $H(M,P)=-H(P,M)$.
2. With one nonzero proposal, reproduce that proposal:
   $H(1,0)=+$ and $H(0,1)=-$.
3. With unanimous proposals, reproduce their common value:
   $H(13,0)=+$, $H(0,13)=-$, and $H(0,0)=0$.

There are 105 possible pairs $(P,M)$ with $P+M\le13$. Seven lie
on the diagonal $P=M$. Reversal forces all seven diagonal outputs
to zero. The other 98 inputs form 49 reversal pairs. The single-axis
condition fixes one pair; nonzero unanimity fixes another. Each of
the remaining 47 pairs admits three independent choices. Therefore

$$
\#H=3^{47}=26\,588\,814\,358\,957\,503\,287\,787.
$$

Every input counted here can be realized by a shell preparation.
Every function in the class preserves common phase shifts, endpoint
exchange, axis permutations, and sign reversal. A different number
of admissible laws would require a different set of requirements.

## A four-site preparation that separates two extensions

Two explicit witnesses suffice to disprove uniqueness under the
stated conditions.

- **Rule A:** $H_A(P,M)=P-M$ modulo three.
- **Rule B:** give $+$ when only positive departures are present,
  give $-$ when only negative departures are present, and give
  zero when both signs or neither sign are present.

Both reproduce the one-axis law. Both reproduce nonzero unanimity
because 13 is congruent to 1 modulo three. Neither introduces an
adjustable coefficient.

Set $p=c=0$. Change both endpoints of each of two axes to $+$,
leaving the other 22 endpoints at zero. Then $(P,M)=(2,0)$ and

$$
c_{\mathrm{next}}^{A}=-,\qquad
c_{\mathrm{next}}^{B}=+.
$$

Four changed endpoints are minimal for distinguishing these two
rules from the uniform preparation. With at most three changed
endpoints, at most one axis can have a nonzero departure, and the
rules agree. Sign reversal gives the corresponding negative trial.

## Independent count

The two rules disagree on exactly **1,432,292,672,356** unrestricted
shell configurations for fixed $p,c$. This count was checked in two
ways. The first builds the shell one axis at a time with multiplicities
$7,1,1$ for zero, positive, and negative departures. The second weights
each final pair $(P,M)$ directly by

$$
\frac{13!}{P!\,M!\,(13-P-M)!}\,7^{13-P-M}.
$$

Both methods count the same disagreements. The count establishes
that the witnesses differ throughout the stated input domain.
Whether a proposed dynamics reaches any particular conflicting
preparation is a separate question.

## Next discriminating test

Return to the four-site preparation before adding a new rule.
Ask what the original model specifies when two distinct axes
simultaneously carry identical departures. If its existing
relations imply additive composition, derive that implication.
If they preserve the common sign, derive the corresponding
constraint. If the preparation is claimed to be unreachable,
identify the preparation law or invariant that excludes it.

The immediate target is one justified prediction for one center
at one tick. Light, mass, consciousness, and physical constants
are not needed to decide this mathematical question.
