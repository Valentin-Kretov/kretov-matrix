# Kretov Matrix — Axioms and Postulates

[Project overview](../README.md)

The notation **0–26–27** refers to three features of one cell. The label **0** identifies its center, **26** counts its shell sites, and **27** counts all its sites. The corresponding counting identity is $1+26=27$. The center contributes one site even though its coordinates are zero.

## Axiom 1. Local ternary geometry

Relative to its center, the cell admits all triples of coordinates drawn from $T=\{-1,0,+1\}$. The cell, center, and shell are

$$
C=T^3,\qquad o=(0,0,0),\qquad S=C\setminus\{o\}.
$$

Coordinates are measured in units of one axial lattice step. The cell has the Euclidean metric of the cube. The three coordinate values specify positions. The internal state of a site, including that of the center, requires its own definition.

### Consequence 1. Shell classes

There are $3^3=27$ sites and $27-1=26$ shell sites. For $v=(x,y,z)$, the squared distance from the center is $x^2+y^2+z^2$. Each nonzero coordinate contributes exactly one to this sum.

| Nonzero coordinates | Shell sites | Count | Distance |
|---:|---|---:|---:|
| 1 | Face centers | $3\cdot2=6$ | $1$ |
| 2 | Edge midpoints | $3\cdot2^2=12$ | $\sqrt{2}$ |
| 3 | Vertices | $2^3=8$ | $\sqrt{3}$ |

Thus the distance ratio $1:\sqrt{2}:\sqrt{3}$ follows from the specified metric. Converting these lengths into travel times requires a propagation law.

### Consequence 2. Opposite pairs

Inversion sends each shell site $v$ to the distinct site $-v$. Applying inversion twice returns $v$. The shell therefore consists of 13 opposite pairs: 3 through face centers, 6 through edge midpoints, and 4 through vertices. Consequently,

$$
\sum_{v\in S}v=(0,0,0).
$$

This identity establishes geometric balance. To infer force balance, the model would also need to specify the forces at paired sites.

## Axiom 2. The same local cell around every lattice site

The manuscript proposes that each lattice site can serve as the active center of its own cell. In axial step units, this arrangement can be written

$$
C_p=\{p+v\mid v\in C\},\qquad p\in\mathbb Z^3.
$$

A site's role depends on the chosen center. If $q=p+v$ with $v\in S$, then $q$ lies on the shell of $p$, and $p=q-v$ lies on the shell of $q$. This reciprocity concerns positions. The direction and timing of a transfer require a rule for the states at those positions.

### Compatibility condition. Shared face and shared neighborhood

The manuscript describes both a cell around every site and cells meeting along a nine-site face. The coordinate definition makes the distinction precise. Let $e=(1,0,0)$.

- The cells centered at $p$ and $p+e$ share two coordinate layers. Their intersection contains $2\cdot3\cdot3=18$ sites.
- The cells centered at $p$ and $p+2e$ share one coordinate layer. Their intersection contains $1\cdot3\cdot3=9$ sites.

Both relations occur in the same lattice. A future rule for a pulse moving “from center to center through a shared face” must identify which displacement constitutes one update. The two displacements give different travel distances per update.

## Postulate 1. Equal outward transfer

For the outward transfer described in the manuscript, each shell site defines one channel from the center. Take the total transferred amount as the unit. The equal-channel postulate assigns the same fraction to each of the 26 channels.

To see exactly what this postulate contributes, first impose cubic symmetry alone. Rotations of the cube relate all six face centers to one another, all twelve edge midpoints to one another, and all eight vertices to one another. They preserve distance from the center. Write $a$, $b$, and $c$ for the fractions per channel in these three classes. Normalization gives

$$
6a+12b+8c=1.
$$

The equal-channel postulate imposes $a=b=c$. Substitution then gives the unique fraction

$$
a=b=c=\frac{1}{26}.
$$

The symbols $a,b,c$ expose the assumption in the derivation. Once equal transfer is imposed, no adjustable channel weight remains. This result concerns the specified outward transfer. Later encounters between pulses require an interaction rule of their own.

## Arithmetic identity and proposed physical rhythm

The ratio of the number of central sites to the number of shell sites is $R=1/26$. Under Postulate 1, the same number also gives the fraction carried by one channel. Its positional expansion in base three is exact:

$$
R=(0.\overline{001})_3
=\sum_{k=1}^{\infty}3^{-3k}
=\frac{1}{26}.
$$

The manuscript associates the repeating digits with two stages of accumulation and one release. To derive this rhythm for a physical cell, an evolution law must identify the stored quantity, determine its change at each update, and produce a release on the third update under stated initial conditions. Until that law is specified, the period of the numeral is established and the proposed period of the cell remains open.
