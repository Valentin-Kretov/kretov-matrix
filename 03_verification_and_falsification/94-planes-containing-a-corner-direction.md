# 94. All lattice-plane orientations through a corner direction

[Three class-preserving lattices](./93-three-class-cubic-lattice-comparison.md)

## Which restriction did step 93 impose?

Step 93 selected planes containing the largest number of nearest
corner axes. That question gave the six orientations of the
family {110}. Here we fix one corner direction and retain every
lattice-plane orientation containing it. The transfer class,
lattice and cubic metric remain those of step 93.

## Complete classification

Fix the direction $d=(1,1,1)$. A plane through the origin with
integer normal $n=(h,k,l)$ contains $d$ exactly when

$$
n\cdot d=h+k+l=0.
$$

Use primitive normals: divide out the greatest common divisor of
the components and identify opposite normals. Up to permutation
and overall sign, every solution has the form

$$
n=(a,b,-a-b),\qquad 0\le a\le b,\qquad \gcd(a,b)=1.
$$

Indeed, a nonzero triple summing to zero has entries of both signs.
Choose the overall sign so the two entries of like sign are
nonnegative, allowing one zero, then sort those two entries.
The remaining entry is fixed by their sum.

The primitive squared normal length is therefore

$$
Q=a^2+b^2+(a+b)^2=2(a^2+ab+b^2).
$$

Here the integers label plane orientations. An index of magnitude
two or three introduces no new elementary transfer direction.

## First five families in the cubic metric

| $a$ | $b$ | Primitive normal | $Q$ | Cubic family |
|---:|---:|---|---:|---|
| 0 | 1 | $(0,1,-1)$ | 2 | {110} |
| 1 | 1 | $(1,1,-2)$ | 6 | {112} |
| 1 | 2 | $(1,2,-3)$ | 14 | {123} |
| 1 | 3 | $(1,3,-4)$ | 26 | {134} |
| 2 | 3 | $(2,3,-5)$ | 38 | {235} |

The first five rows are exhaustive through $Q=38$. For $a=0$,
primitivity forces $b=1$. For $b\ge4$ and $a\ge1$, the minimum
is $Q=42$. Testing the coprime pairs with $1\le a\le b\le3$
therefore completes the finite check. The sequence continues
indefinitely: $(1,b,-1-b)$ is primitive for every positive $b$.

## What the comparison establishes

The first three geometric families in this ordering coincide
with the {110}, {112} and {123} plane families listed for slip
along corner directions in BCC metals. Dropping the earlier
maximization condition recovers all three as candidates.

Primitive normal length orders lattice orientations. A physical
preference for shorter normals would require a derivation from
the material state and transfer dynamics. No cutoff at the third
family follows from the classification. Comparing {123} with
{134} under specified loading conditions would directly test
the proposed connection between geometric order and slip.

[NPTEL, IIT Kharagpur — Deformation of Pure Metals II](https://archive.nptel.ac.in/content/storage2/courses/113105023/Lecture9.pdf)
