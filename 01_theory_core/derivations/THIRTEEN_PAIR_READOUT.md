# Reading All Thirteen Opposite-Pair Imbalances

[Electroweak pair audit](../../03_verification_and_falsification/ELECTROWEAK_PAIR_AUDIT.md) · [Shell transfer symmetry](./SHELL_TRANSFER_SYMMETRY.md) · [The whole Matrix and local centers](../GLOBAL_MATRIX_AND_LOCAL_CENTERS.md)

Suppose each shell site $v$ carries a scalar reading $A(v)$ of the same physical kind, in the same units. Define the imbalance across its pair by $\Delta(v)=A(v)-A(-v)$. Then $\Delta(-v)=-\Delta(v)$. There are 13 independently specifiable pair imbalances before any dynamical constraints are imposed.

The question is what a central readout could recover from these values. No microscopic evolution law is assumed.

## 1. What the resultant loses

Choose either pole $p_i$ of each pair, and write $d_i=A(p_i)-A(-p_i)$. The shell's first moment is

$$
M=\sum_{v\in S}A(v)v=\sum_{i=1}^{13}d_i p_i.
$$

Reversing the choice of pole reverses both $d_i$ and $p_i$, leaving their product unchanged. The map from the 13 real-valued imbalances to $M$ has rank three: the shell includes all three axial unit vectors, and its resultant has only three components. Its kernel therefore has dimension ten.

A concrete example uses poles $(1,0,0)$, $(0,1,0)$, and $(1,1,0)$. Give their pairs imbalances $+1,+1,-1$, respectively, and set all other imbalances to zero. Then

$$
M=(1,0,0)+(0,1,0)-(1,1,0)=0.
$$

Three pairs are individually out of balance even though the whole resultant vanishes. This example already works with the three allowed imbalance values $-,0,+$. The dimension count applies to real-valued readings; it is not a count of discrete ternary states.

## 2. An exact readout derived from the ternary coordinates

For $v=(x,y,z)$, each coordinate takes the values $-1,0,+1$ and satisfies $x^3=x$. On these three values, the functions $1,x,x^2$ are independent: evaluating a proposed linear relation first at zero and then at both poles determines all three coefficients. Products of these functions in the three coordinates therefore give a basis of 27 functions on the complete cell.

Under simultaneous polarity reversal, a monomial $f=x^a y^b z^c$ changes sign exactly when $a+b+c$ is odd. With each exponent in $\{0,1,2\}$, there are precisely 13 such functions. Every one vanishes at the center.

| Total degree | Odd functions | Count |
|---|---|---:|
| 1 | $x,\ y,\ z$ | 3 |
| 3 | $x^2y,\ x^2z,\ y^2x,\ y^2z,\ z^2x,\ z^2y,\ xyz$ | 7 |
| 5 | $xy^2z^2,\ x^2yz^2,\ x^2y^2z$ | 3 |

For each listed function record the signed sum

$$
B_f=\sum_{v\in S}A(v)f(v)=\sum_{i=1}^{13}d_i f(p_i).
$$

These 13 sums determine all 13 imbalances. To see why, note that any assignment of values to the 13 chosen poles extends uniquely to an odd function on the shell by assigning the opposite values to their partners. The 13 listed odd functions form a basis of this space. If two imbalance records gave the same sums for every listed function, their difference would have zero pairing with every odd function, including the function that isolates any chosen pair. Every individual difference would therefore vanish.

This finite expansion is exact for the specified sites. It makes no approximation to the dynamics. A choice of axes fixes how the readouts are named; using the same axes throughout preserves the reconstruction.

## 3. A single extra reading distinguishes the worked example

Take $f(x,y,z)=x^2y$. It vanishes on the two axial poles in the example and equals one at $(1,1,0)$. The example therefore gives $B_{x^2y}=-1$, whereas the completely pair-balanced shell gives zero.

Here $x^2$ has a direct ternary meaning: it equals one at either nonzero value of $x$ and zero at $x=0$. Multiplying by $y$ retains the sign along the second coordinate. The readout registers a relation between two coordinates that disappears from the vector sum.

## 4. Limit of the result

Even the complete set of odd readouts misses changes shared equally by both poles. If both readings of a pair rise by the same amount, their difference stays fixed. Recovering the individual readings also requires each pair sum $A(p_i)+A(-p_i)$.

Thus three questions have distinct data requirements: whether the total resultant vanishes, whether every opposite pair balances, and whether the individual pole readings have returned to an earlier state. The current derivation specifies which records distinguish these cases. A physical account of the Active Zero must still explain which of those records the Matrix can retain and use internally.
