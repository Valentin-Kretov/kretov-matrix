# Recovering a focus across nested ternary blocks

[Three-trit focus recovery](./THREE_TRIT_FOCUS_RECOVERY.md)  
[Four-face readout](./FOUR_FACE_FOCUS_READOUT.md)

A local focus reading repeats after three axial steps. What information
distinguishes two positions with the same local address but different
parent blocks?

## Define the nesting

Use an aligned cubic block with $3^n$ sites per axis. In units of the
finest axial step, each focus position has a unique balanced address

$$
p=d_0+3d_1+\cdots+3^{n-1}d_{n-1},
\qquad d_j\in\{-1,0,+1\}^3.
$$

Here $d_0$ is the position within the finest block, $d_1$ locates
that block within its parent, and so on. This construction includes
all 27 children at each subdivision. The earlier recursive selection
of 26 shell children describes a different set of admissible addresses.

Keep the four labeled reference vectors $A,B,C,D$ and the same
coordinate origin as in the single-cell calculation. Extend the
geometric reading $h_v(p)=1+v\cdot p$ to these positions. Its
reference planes remain fixed in finest-step units.

## The same reconstruction works at every depth

Let $m=3^n$. Retaining the lowest $n$ balanced trits of each face
reading gives its residue $r_v$ modulo $m$. Two integer identities
from the single-cell geometry still hold:

$$
\sum_v h_v(p)=4,\qquad \sum_v h_v(p)v=4p.
$$

Three labeled residues determine the fourth through the first identity.
The second then determines $p$ modulo $m$, because 4 and every power
of 3 are coprime:

$$
p\equiv 4^{-1}\sum_v r_v v\pmod{3^n}.
$$

Each coordinate in the centered block lies between
$-(3^n-1)/2$ and $(3^n-1)/2$. This range contains exactly one
representative of each residue. Recovery within the block is exact.

For $n=1$, the inverse of 4 is 1 modulo 3. For $n=2$, it is 7
modulo 9, since $4\cdot7=28\equiv1\pmod9$. Reusing the single-cell
factor at the second level would give an incorrect position.

## A pair that one local reading cannot distinguish

| Focus | Full readings in face order $A,B,C,D$ |
|---|---|
| $(1,0,0)$ | $(2,2,0,0)$ |
| $(4,0,0)$ | $(5,5,-3,-3)$ |

The two rows agree component by component modulo 3. Their difference
is $(3,3,-3,-3)$, which is visible modulo 9. In balanced coordinates
the second focus has $4=1+3\cdot1$: it occupies the same local site
as the first focus, one parent block away along the first axis.

## Exhaustive two-level check

For each integer triple in $[-4,4]^3$, compute the four face readings.
In turn, omit each labeled face and retain the other three residues.
The exact enumeration gives:

| Precision per retained face | Distinct records | Positions per record |
|---|---:|---:|
| One trit | 27 | 27 |
| Two trits | 729 | 1 |

The two-trit result holds for each of the four choices of omitted
face. Three faces carrying $n$ trits each supply $3n$ trits in total.
This reaches the counting minimum for distinguishing the $3^{3n}$
positions in the specified block.

## Scope for an internal focus

Repeating the same one-trit observation at the same reference yields
the same ambiguity. Resolving a parent address requires a retained
higher trit, or a separately identifiable observation at the parent
scale. The existence of an address in the mathematics does not
establish which of those records an internal receiver can access.
