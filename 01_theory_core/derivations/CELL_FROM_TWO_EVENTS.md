# Recovering a Cell from Two Marked Sites

[Center from local relations](./CENTER_FROM_LOCAL_RELATIONS.md) · [The whole Matrix and local centers](../GLOBAL_MATRIX_AND_LOCAL_CENTERS.md)

A bounded cell allows its sites to recover their common center. Can the boundary itself be recovered from a relation inside an unbounded lattice? Two marked sites provide one exact construction. The only background relation used here is axial adjacency in the three-dimensional lattice.

## 1. Define the region by shortest paths

Let $a$ and $b$ be marked sites. Write $d(p,q)$ for the minimum number of axial links in a path from $p$ to $q$. Define the interval

$$
I(a,b)=\{v:d(a,v)+d(v,b)=d(a,b)\}.
$$

A site belongs to this interval exactly when some shortest path from $a$ to $b$ passes through it. The definition treats the endpoints equally and uses no designated origin, axis order, boundary, or cell identifier.

The metric matters. The earlier transfer model permits face-, edge-, and vertex-class displacements. Here distance counts axial links only. If an application uses this construction, the axial relation must be identifiable in that application.

## 2. Count the interval exactly

For the proof, choose lattice coordinates and let $h_1,h_2,h_3$ be the absolute coordinate differences between the endpoints. A shortest axial path takes $h_i$ steps in coordinate $i$ and never reverses along that coordinate. Conversely, every site lying between the two endpoints in each coordinate belongs to a shortest path. Therefore

$$
d(a,b)=h_1+h_2+h_3,\qquad
|I(a,b)|=(h_1+1)(h_2+1)(h_3+1).
$$

At a separation of six axial steps, the following list exhausts the possibilities up to axis permutations and reflections.

| Endpoint differences | Interval size |
|---|---:|
| $(6,0,0)$ | 7 |
| $(5,1,0)$ | 12 |
| $(4,2,0)$ | 15 |
| $(4,1,1)$ | 20 |
| $(3,3,0)$ | 16 |
| $(3,2,1)$ | 24 |
| $(2,2,2)$ | 27 |

The three positive factors $h_i+1$ sum to nine. Their product is at most $3^3=27$, with equality precisely when all three factors equal three. Hence a six-step interval has 27 sites if and only if it spans exactly two steps along each axis.

## 3. Recover the center without mistaking a midlayer for a point

In the maximal interval, each coordinate has three consecutive positions. Relative to the middle position these are $-1,0,+1$. The induced axial graph is therefore exactly the ternary cell.

Equal distance from both endpoints does **not** identify the center on its own. Choose coordinates $a=(0,0,0)$ and $b=(2,2,2)$. The middle distance layer contains seven sites: $(1,1,1)$ and the six permutations of $(0,1,2)$. Each is three axial steps from both endpoints.

There is nevertheless a unique center. Within the recovered interval, $(1,1,1)$ has six axial neighbors; each of the other six midlayer sites has four. Thus the internal degree rule from the preceding derivation singles out one site after the endpoint relation has supplied the boundary.

## 4. Independent endpoint choices recover the same whole

A ternary cube has eight vertices and four unordered opposite-vertex pairs. Each of those four pairs generates exactly the same interval of 27 sites and the same center.

This gives a stronger consistency check than recovering a cube from one chosen diagonal. Given two candidate event pairs, form their intervals independently and compare the actual sets of sites. Equal counts and equal endpoint distances alone do not establish that the pairs identify the same cell. Equality of the sets does.

## 5. What would turn the construction into a physical mechanism?

The theorem assumes marked endpoints and a known axial relation. It imposes no force, pulse speed, or microscopic preference for maximal intervals. Six has a specific geometric origin here: opposite vertices of a cell spanning two steps in each of three coordinates are six axial steps apart. A law that simply selects six-step pairs because they reproduce the desired cube would leave physical selection unexplained.

A discriminating test can use two event pairs with the same axial separation and different coordinate spans. The pair of type $(2,2,2)$ gives 27 sites and a unique degree-six center. The pair of type $(3,2,1)$ gives 24 sites; every site lies on a boundary in the coordinate of width two, so none has six internal neighbors. A proposed cell-formation law must specify how events mark or retain the relevant paths, and whether subsequent local responses distinguish these preparations.

The result establishes a conditional route from two internal marks to a common region and center. It leaves open how the whole Matrix produces the marks, distinguishes axial links, and registers the resulting region in its own state.
