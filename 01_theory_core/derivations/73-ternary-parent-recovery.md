# 73. Recovering the parent of a ternary address

Given the readings of three labeled faces of a nested node modulo nine,
what can we recover about its parent? The parent address and all four
parent face readings are uniquely determined modulo three.

## Address and face readings

Let $B(x)$ denote the unique element of $\{-1,0,+1\}$ congruent to
the integer $x$ modulo three. Apply $B$ componentwise to vectors.

Write the nested address as $p=d+3q$, where $d=B(p)$ is the local
address and $q$ is the parent address. Use the four face labels

$$
V=\{(+1,+1,+1),(+1,-1,-1),(-1,+1,-1),(-1,-1,+1)\}.
$$

The reading of face $v$ is $h_v(p)=1+v\cdot p$.
Since the four labels sum to zero, the readings sum to four.
Given three labeled readings modulo nine, recover the missing reading
by subtracting their sum from four modulo nine.

## The carry from the local address

For each face, extract the low trit and the next trit:

$$
\ell_v=B(h_v(p)),\qquad
t_v=B\!\left(\frac{h_v(p)-\ell_v}{3}\right).
$$

Any representative of $h_v(p)$ modulo nine gives the same two trits.
The face identity $\sum_{v\in V}h_v(p)v=4p$ follows by expansion:
$\sum_v v=0$ and $\sum_v vv^\mathsf{T}=4I$.
Reducing modulo three gives the local address directly:

$$
d=B\!\left(\sum_{v\in V}\ell_v v\right).
$$

The exact local reading $1+v\cdot d$ can extend beyond a single trit.
Its carry is the integer

$$
c_v=\frac{1+v\cdot d-\ell_v}{3}.
$$

Substitution of $p=d+3q$ gives the exact equality

$$
h_v(p)=\ell_v+3(c_v+v\cdot q).
$$

Thus $t_v$ records $c_v+v\cdot q$ modulo three.
Removing the known carry and restoring the face origin gives the
parent reading $r_v$ and then the parent address modulo three:

$$
r_v=B(1+t_v-c_v)=B(h_v(q)),\qquad
B(q)=B\!\left(\sum_{v\in V}r_v v\right).
$$

Every term in these formulas is fixed by the three input readings
and their face labels.

## A node whose parent is the center

Take $p=(+1,0,0)$. Then $d=(+1,0,0)$ and $q=(0,0,0)$.
In the face order listed above, the calculation is:

| Quantity | Face 1 | Face 2 | Face 3 | Face 4 |
|---|---:|---:|---:|---:|
| Exact reading $h_v(p)$ | 2 | 2 | 0 | 0 |
| Low trit $\ell_v$ | −1 | −1 | 0 | 0 |
| Next trit $t_v$ | +1 | +1 | 0 | 0 |
| Local carry $c_v$ | +1 | +1 | 0 | 0 |
| Parent reading $r_v$ | +1 | +1 | +1 | +1 |

All four parent readings agree with $h_v(0)=1$.
The two positive carries arise from the local reading
$2=(-1)+3(+1)$.

## Scope of the result

Taking both $d$ and $q$ over $\{-1,0,+1\}^3$ gives 729 addresses.
Exhaustive evaluation recovered all four parent readings at every
address. Using the next trits directly as the four parent readings
gave at least one wrong face at every address.

The proof also identifies the precision required at greater depth.
Readings modulo $3^n$ determine parent readings modulo $3^{n-1}$
for $n\ge2$: subtract the exact local reading $1+v\cdot d$,
divide by three, and add one. Each recovered level consumes one trit
of precision. With only the low trits, every address $d+3q$ has
the same local record for fixed $d$, whatever its parent $q$.
