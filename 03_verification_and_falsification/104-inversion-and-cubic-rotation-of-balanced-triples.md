# 104. Can a cubic rotation reverse a balanced triple?

[Internal reference choices](./103-when-the-reference-pole-is-undetermined.md)

## The inversion test

For an unordered balanced triple $A$, define $-A$ by reversing
each of its three vectors. A proper cubic rotation is a signed
coordinate permutation of determinant $+1$. The question is
whether any such rotation sends the entire set $A$ to $-A$.

| Squared lengths | Triples | Rotations fixing $A$ | Rotations sending $A$ to $-A$ |
|---|---:|---:|---:|
| $(1,1,2)$ | 12 | 2 | 2 |
| $(1,2,3)$ | 24 | 1 | 1 |
| $(2,2,2)$ | 8 | 6 | 0 |

The counts in the last two columns are per triple.
Enumeration used all 24 proper rotations on all 44 triples.
In the last row each rotation orbit has $24/6=4$ members.
Inversion exchanges the two orbits.

## An explicit sign for the equal-edge triples

Each edge vector has one zero coordinate. In a balanced triple
the three entries in any coordinate column sum to zero, so the
column contains either one zero or three zeros. Three edge
vectors supply exactly three zeros in total. Each coordinate
column must therefore contain exactly one.

Label the vectors $v_x,v_y,v_z$ by their respective zero
coordinates. In an oriented cubic frame define

$$
\chi(A)=(v_x)_y\,(v_y)_z\,(v_z)_x.
$$

Each factor is $-1$ or $+1$. In each column the two nonzero
entries have opposite signs. Consequently the product taken
around the reverse cycle is $-\chi(A)$.

An even permutation of the coordinate axes preserves the cycle.
An odd permutation reverses it. Changing individual axis signs
multiplies the product by the product of those three sign changes.
Together these give, for every signed coordinate permutation $R$,

$$
\chi(RA)=\det(R)\,\chi(A).
$$

Proper rotations preserve the sign. Inversion reverses it.
For example, the three vectors labeled by their zero coordinates

$$
v_x=(0,1,-1),\qquad
v_y=(-1,0,1),\qquad
v_z=(1,-1,0)
$$

give $\chi=+1$. Their inverses give $\chi=-1$. The formula was
checked on all eight equal-edge triples under all 48 signed
coordinate permutations. Four triples carry each sign.

## What the sign can distinguish

The three mutual dot products of an equal-edge triple are all
$-1$. Reading along any active member also gives the same signed
count difference, $D=-1$, in both orbits. These observations
alone cannot recover $\chi$. The cubic frame supplies the axis
relations used by the orientation test.

The names of the two signs depend on frame handedness. The
division into two proper-rotation orbits does not. A physical
asymmetry would require a preparation or response that distinguishes
these orbits relative to an identifiable reference. Their equal
geometric counts give no preference by themselves.
