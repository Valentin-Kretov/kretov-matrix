# 96. Counting the shortest corner routes to a plane

[Minimum corner-transfer distance](./95-corner-transfer-distance-to-a-plane.md)

## Which sites can be reached first?

Fix the axis $[111]$ and the plane with primitive normal
$(a,b,-a-b)$, where $0\le a\le b$ and $\gcd(a,b)=1$.
Set $N=a+b$. Step 95 established that $N$ corner transfers
are necessary and sufficient to reach an off-axis site in this plane.

Every reachable plane site satisfies
$x-z=2bt$ and $y-z=-2at$ for some integer $t$.
Off the axis, $t\ne0$, so $x-y=2Nt$.
After $N$ steps, both $x$ and $y$ lie between $-N$ and $N$.
Equality forces $t=\pm1$ and fixes the two possible endpoints:

$$
P=(N,-N,a-b),\qquad -P=(-N,N,b-a).
$$

Thus each fixed plane has exactly two first-reachable off-axis
sites. The two sites exchange under inversion about the center.

## How many routes reach each site?

To reach $P$, the first coordinate must increase on every step
and the second must decrease on every step. The third coordinate
must finish at $a-b$ after $a+b$ steps. It therefore increases
exactly $a$ times and decreases exactly $b$ times.

Choosing the positions of the $a$ increases specifies the full
route. Inversion gives the same count for the opposite endpoint.
Hence the number per endpoint is $\binom{a+b}{a}$.

| Plane family | $(a,b)$ | Minimum steps | Routes per endpoint | Routes to both endpoints |
|---|---|---:|---:|---:|
| {110} | $(0,1)$ | 1 | 1 | 2 |
| {112} | $(1,1)$ | 2 | 2 | 4 |
| {123} | $(1,2)$ | 3 | 3 | 6 |
| {134} | $(1,3)$ | 4 | 4 | 8 |
| {235} | $(2,3)$ | 5 | 10 | 20 |
| {145} | $(1,4)$ | 5 | 5 | 10 |

## Can a shortest route touch the plane before arrival?

At step $j$ of a route to $P$, let $r$ count the increases in
the third coordinate so far. The current site is $(j,-j,2r-j)$.
Substitution into the plane equation gives

$$
ax+by-(a+b)z=2(aj-Nr).
$$

A visit to the plane requires $aj=Nr$.
Since $\gcd(a,N)=\gcd(a,b)=1$, this requires $N$ to divide $j$.
There is no such intermediate step for $0<j<N$.
Inversion proves the same result on routes to $-P$.
Thus the first off-axis arrival on every shortest route is also
its first return to the plane after departure.

## Independent enumeration

Start with one route at the origin. At each layer, send the route
count at every site to each of its eight corner neighbors and add
the incoming counts. This retains every ordered route, including
ones that revisit a site.

For each of the 41 coprime pairs with $0\le a\le b$ and
$a+b\le16$, inspect layer $a+b$ and select the off-axis sites
in the corresponding plane. In every case there are two sites
and their combined count is $2\binom{a+b}{a}$. As a separate
normalization check, the total over all sites at layer 16 is
$8^{16}=281474976710656$.

These are geometric counts. A physical transfer law would have
to specify whether different routes carry equal amounts and how
their contributions combine when they reach the same site.
