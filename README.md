# Kretov Matrix

**Матрица Кретова** is a proposed physical model built around a cubic cell with one active center and 26 surrounding sites. The manuscript denotes this structure by **0–26–27**. Here **0** labels the center, **26** counts the shell sites, and **27** counts all sites in the cell.

## Geometry of the cell

Place the origin at the center and take the spacing between adjacent sites along a coordinate axis as the unit of length. The cell and its shell are then

$$
C=\{-1,0,1\}^3,\qquad o=(0,0,0),\qquad S=C\setminus\{o\}.
$$

Each coordinate has three possible values, so $|C|=3^3=27$ and $|S|=26$. The Euclidean distance from the center partitions the shell into three classes.

| Shell site | Count | Distance from the center |
| --- | ---: | ---: |
| Face center | 6 | $1$ |
| Edge midpoint | 12 | $\sqrt{2}$ |
| Vertex | 8 | $\sqrt{3}$ |

Every shell site $v$ has a unique opposite site $-v$. The 26 sites therefore define **13 lines through the center**. Pairwise cancellation gives the exact geometric identity

$$
\sum_{v\in S}v=(0,0,0).
$$

The sum concerns position vectors. A claim about the balance of physical forces also requires a force law.

## The ratio 1/26

The ratio of the number of central sites to the number of shell sites is $R=1/26$. The corresponding ratio of the whole cell to the shell is $27/26=1+R$.

The manuscript treats each shell site as an outward channel. Under its **equal-channel postulate**, each channel carries a fraction $R$ of a unit outward transfer. Equal transfer across the three distance classes is a physical assumption. Cubic symmetry preserves each class separately.

In base three, the ratio has an exact periodic expansion:

$$
R=(0.\overline{001})_3
=\sum_{k=1}^{\infty}3^{-3k}
=\frac{1}{3^3-1}.
$$

The manuscript interprets the repeating digits as two stages of accumulation followed by one release. To turn this interpretation into a dynamical prediction, the model must specify what accumulates, how the state changes at each stage, and what triggers release.

## From one cell to a physical model

The manuscript proposes that each lattice site can serve as the center of a local cell. It identifies elapsed time with a count of lattice updates, light with an impulse transmitted between centers, mass with a circulating excitation, and gravity with a change in propagation caused by occupied channels.

These proposals lead to a concrete mathematical question: **what local evolution rule permits both a traveling impulse and a stable circulating excitation on the same lattice?** Such a rule must specify the state carried by a site or channel, the exchange between overlapping cells, and the outcome when impulses meet. Its solutions would make it possible to test the proposed mechanisms and determine which quantities the dynamics conserves.

## Criterion for a physical prediction

A derivation of a physical constant requires an observable defined by the model, an equation that determines its value, and a reproducible calculation from independently stated premises. Numerical agreement can then be evaluated against measurement. Choosing an exponent, coefficient, or correction after inspecting the target value does not meet this criterion.
