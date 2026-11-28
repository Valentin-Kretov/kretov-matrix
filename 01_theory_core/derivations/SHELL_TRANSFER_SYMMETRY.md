# Symmetry of Equal Transfer on the Ternary Shell

[Axioms and postulates](../AXIOMS_AND_POSTULATES.md) · [Lexicon](../../02_ontology_and_lexicon/LEXICON_TABLE.md)

Consider one unit of outward transfer from the central site. The shell geometry determines the 26 possible destination offsets. The equal-channel postulate assigns a share of $1/26$ to each. This calculation describes the distribution of that unit among destinations. It requires no assumption about arrival times or subsequent transfers.

## 1. Transfer received by each radial class

Write a shell offset as $v=(x,y,z)$ with coordinates in $\{-1,0,+1\}$. In axial step units, its squared length is $x^2+y^2+z^2$. This equals the number of nonzero coordinates.

| Destination | Squared length | Channels | Share of the unit transfer |
|---|---:|---:|---:|
| Face center | $1$ | $6$ | $6/26=3/13$ |
| Edge midpoint | $2$ | $12$ | $12/26=6/13$ |
| Vertex | $3$ | $8$ | $8/26=4/13$ |

The shares sum to one. Edge midpoints receive the largest total share because they provide twelve distinct destinations. Every individual destination still receives the same share.

## 2. Zero mean displacement with nonzero spatial spread

For any function $f$ of a destination offset, define its transfer-weighted mean by

$$
\langle f\rangle=\frac{1}{26}\sum_{v\in S}f(v),
\qquad S=\{-1,0,+1\}^3\setminus\{(0,0,0)\}.
$$

Each pair $v,-v$ carries equal shares, so its contributions to the mean displacement cancel:

$$
\langle v\rangle=(0,0,0).
$$

The mean squared displacement, computed from the same transfer, is strictly positive:

$$
\langle x^2+y^2+z^2\rangle
=\frac{6\cdot1+12\cdot2+8\cdot3}{26}
=\frac{27}{13}.
$$

These results describe two different observables. The weighted center of the destinations remains at the origin. The transferred unit is distributed over sites at three nonzero distances from it.

## 3. Every axis has the same second moment

Exactly 18 shell offsets have $x\ne0$: there are two choices for $x$ and three each for $y$ and $z$. Thus $\langle x^2\rangle=18/26=9/13$. Permuting the coordinates gives the same result for $y$ and $z$.

Reflecting $x$ to $-x$ preserves the shell and all channel shares while reversing the sign of $xy$. Hence $\langle xy\rangle=0$. The same argument applies to $xz$ and $yz$.

For any unit vector $u=(u_x,u_y,u_z)$, the projection of the destination offset onto that axis therefore satisfies

$$
\langle (u\cdot v)^2\rangle
=\frac{9}{13}(u_x^2+u_y^2+u_z^2)
=\frac{9}{13}.
$$

A measurement of the mean squared projection alone cannot distinguish an axis through face centers from any other axis.

## 4. The fourth moment detects the cube

Along the coordinate axis $e_x=(1,0,0)$, the projection is $x$. Since $x^4=x^2$ at every ternary site,

$$
\langle(e_x\cdot v)^4\rangle=\frac{9}{13}.
$$

Now take the unit vector $d=(1,1,0)/\sqrt{2}$ through two opposite edge midpoints. Exactly 12 offsets have both $x$ and $y$ nonzero: two choices for each sign and three choices for $z$. Therefore $\langle x^2y^2\rangle=12/26=6/13$. Terms odd in either coordinate cancel by reflection. Expanding the fourth power gives

$$
\begin{aligned}
\langle(d\cdot v)^4\rangle
&=\frac14\langle(x+y)^4\rangle\\
&=\frac14\left(\langle x^4\rangle
+6\langle x^2y^2\rangle+\langle y^4\rangle\right)\\
&=\frac14\left(\frac9{13}+6\frac6{13}+\frac9{13}\right)
=\frac{27}{26}.
\end{aligned}
$$

The fourth moment along the edge-midpoint axis is exactly $3/2$ times its value along the face-center axis. A rotationally invariant spatial distribution would give identical values along both axes. The equal-channel shell therefore has direction-independent second moments and direction-dependent fourth moments.

## Scope of the result

The factor $3/2$ is a geometric prediction for one equal transfer to the 26 specified destinations. It can be checked by direct enumeration. Interpreting it as a measurable anisotropy of a propagating pulse requires a dynamical law and a measurement that samples these destination weights.
