# Pole conventions and physical reversal in quartet readings

[Three-axis ambiguity rule](./THREE_AXIS_AMBIGUITY_RULE.md)  
[Minimal edge readout](../01_theory_core/derivations/MINIMAL_EDGE_READOUT.md)  
[Three-axis relation](../01_theory_core/derivations/THREE_AXIS_RELATION.md)

A quartet identifies four axes. Each axis is an unordered pair of shell
sites. To record a signed imbalance, a calculation chooses which pole
to read first. What happens if this convention changes while the
physical shell stays fixed?

## A test on one quartet

Take three nonzero imbalances on a quartet and let the fourth be zero.
In the receiver's chosen pole convention, suppose the record is
$(+,+,+,0)$. Its exact sum is three and its lowest trit is zero.

Now reverse the names of the two poles on the first axis only. The
same physical preparation has coordinates $(-,+,+,0)$ in the new
convention. Blindly summing these entries gives one. A mere change
of notation would appear to produce a new physical reading.

To express the original receiver in the new coordinates, its first
contribution must also reverse sign. Its reading is then
$-(-1)+1+1=3$, as before. By contrast, if the imbalance at the first
physical pair reverses while the receiver stays fixed, its sum really
does change from three to one.

## General rule

Let $x_i$ be the signed imbalance on axis $i$ in a calculation.
Let $\epsilon_i=+1$ when the calculation and receiver use the same
reference pole, and $\epsilon_i=-1$ when they use opposite poles.
The recorded lowest trit for quartet $L$ is

$$
b_L=\sum_{i\in L}\epsilon_i x_i \pmod 3.
$$

Renaming the poles on one axis sends both $x_i$ and $\epsilon_i$ to
their negatives. Their product is unchanged. In the receiver's own
convention every $\epsilon_i=+1$, recovering the formula of the
preceding documents. These signs translate between descriptions of
the same receiver; they are fixed by pole identity and provide no
adjustable channel weights.

## What survives if only axis identities are available?

Suppose an observer retains $x_i\in\{-1,0,+1\}$ on each identified
axis but has no reference for independently comparing the names of
its poles. Then the support

$$
S(x)=\{i:x_i\ne0\}
$$

is invariant under every independent pole renaming. It is also a
complete invariant for this particular record: two trit assignments
with the same support can be transformed into one another by reversing
exactly the signs on which they differ. Different supports cannot be
related by pole renaming.

For a fixed support of size $k$, this gives $2^k$ signed descriptions.
The factor two counts the two names available on each active pair.
All three trit values remain available. This count assumes the record
contains no relative pole information. A shell with remembered site
identities or measured directional relations can distinguish more.

## Consequence for the Active Zero hypothesis

A change of focus that merely renames the poles must preserve the
readout when the receiver convention is transformed consistently.
A physical redistribution between identifiable poles can change it.
The distinction can be tested by applying these two operations
separately to the same preparation.

The matrix already offers an example of information independent of
arbitrary pole names: for three axes, the product of their three
pairwise dot products survives reversal of any representative.
That result shows how a joint geometric relation can be intrinsic.
Whether an internal focus can retain the pole correspondences needed
for the signed quartet sums is a separate question about its state.
