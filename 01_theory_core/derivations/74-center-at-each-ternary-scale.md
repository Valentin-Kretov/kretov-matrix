# 74. Recognizing the local center at each ternary scale

[Parent recovery](./73-ternary-parent-recovery.md) ·
[Nested addresses](./NESTED_TERNARY_FOCUS_RECOVERY.md) ·
[Recursive shell](./RECURSIVE_SHELL_DIMENSION.md)

A focus can occupy the center of its own block while that block
occupies a shell position in its parent. Which face readings
distinguish these two facts?

## Local center criterion

Use the four face labels of the nested address construction.
At the scale under examination, let $p$ be the focus address and
let $d=B(p)$ be its local digit. Here $B$ takes the balanced
residue modulo three, coordinate by coordinate.

For each face label $v$, the reading and its low trit are

$$
h_v(p)=1+v\cdot p,\qquad \ell_v=B(h_v(p)).
$$

**Claim.** Choose any three labeled faces. The local digit is
$d=(0,0,0)$ exactly when all three low trits are $+1$.

**Proof.** If $d=(0,0,0)$, every coordinate of $p$ is divisible
by three. Hence $h_v(p)\equiv1\pmod3$ on every face.

Conversely, suppose three readings are $+1$ modulo three.
The four exact readings sum to $4$, so the fourth is also
$4-3\equiv1\pmod3$. By the face reconstruction identity,

$$
4p=\sum_v h_v(p)v\equiv\sum_v v=0\pmod3.
$$

Since $4\equiv1\pmod3$, each coordinate of $p$ is divisible by
three. Its balanced local digit is therefore $(0,0,0)$.
The face value $+1$ at the center comes from the existing
offset in $h_v$. It requires no change to the center coordinate.

## Applying the criterion at the parent scale

Write $p_0=p$. After recovering $d_j=B(p_j)$, the parent address
is $p_{j+1}=(p_j-d_j)/3$. Its face readings satisfy

$$
h_v(p_{j+1})
=1+\frac{h_v(p_j)-1-v\cdot d_j}{3}.
$$

This division is exact. If the input is known modulo $3^m$,
the result is determined modulo $3^{m-1}$. Thus three labeled
readings with $n$ trits each suffice to locate every occurrence
of the local center through $n$ levels. At each level, apply
the criterion to the readings recovered for that scale.

For example, take $p=(3,0,0)$. Its local digit is $(0,0,0)$,
so all four low face trits are $+1$. Its parent address is
$(1,0,0)$. Two face labels have first coordinate $+1$ and two
have first coordinate $-1$, giving parent readings $2,2,0,0$
in that order. Their low trits are $-1,-1,0,0$.
The focus is central at the fine scale and axial at the parent scale.

## Connection to the recursively retained shell

Under the repository's recursive shell rule, each retained block
keeps the 26 children with a nonzero local digit. A depth-$n$
subcube therefore survives exactly when its address has no
$(0,0,0)$ digit at any of the $n$ levels. The face criterion
allows the same decision directly from the nested readings.

More generally, the number of depth-$n$ addresses with exactly
$k$ local center digits is

$$
N_{n,k}=\binom{n}{k}26^{\,n-k}.
$$

Choose the $k$ center levels. Each has one central position.
Each remaining level has 26 shell positions. In particular,
$N_{n,0}=26^n$ recovers the retained shell count.

## Exhaustive check at depth three

For each address in $[-13,13]^3$, compute the face residues
modulo 27 and omit one face in turn. At each of the three scales,
compare the three-face criterion with the local digit obtained
by direct balanced ternary decomposition.

| Local center digits per address | Addresses |
|---:|---:|
| 0 | 17,576 |
| 1 | 2,028 |
| 2 | 78 |
| 3 | 1 |
| **Total** | **19,683** |

All four choices of omitted face gave the correct center levels
for every address. The count concerns finite geometric addresses.
Whether an internal observer can access these readings remains open.
