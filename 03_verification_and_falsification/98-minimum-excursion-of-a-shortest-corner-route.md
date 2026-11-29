# 98. How close can a shortest corner route stay to its plane?

[Signed plane readings along shortest routes](./97-plane-crossings-between-corner-sites.md)

Fix a primitive normal $n=(a,b,-N)$, with $1\le a\le b$,
$\gcd(a,b)=1$ and $N=a+b$. Use the first off-axis endpoint
$P=(N,-N,a-b)$. Among all shortest routes from the origin to $P$,
minimize the greatest perpendicular distance of a visited site
from the plane. All distances use the same axial step unit.

## A lower bound that every route must meet

At step $j$, let $r_j$ count the increases in the third coordinate.
The site is $(j,-j,2r_j-j)$. Its half plane reading is

$$
H_j=\tfrac12 n\cdot(j,-j,2r_j-j)=aj-Nr_j.
$$

Perpendicular distance is $2|H_j|/\|n\|$. Whatever route is taken,
$H_j$ has residue $aj$ modulo $N$. As $j$ runs from $0$ to $N-1$,
these residues visit every class once because $\gcd(a,N)=1$.
One of those classes lies $\lfloor N/2\rfloor$ units from the
nearest multiple of $N$. Hence every route satisfies

$$
\max_j |H_j|\ \ge\ \lfloor N/2\rfloor.
$$

## A route attaining the bound

Choose $r_j$ to be a nearest integer to $aj/N$. These choices
start at zero and end at $a$. Consecutive targets $aj/N$ increase
by $a/N$, strictly between zero and one. Their nearest integers
therefore stay fixed or increase by one, exactly the two allowed
updates of the count $r_j$. Each resulting route attains the bound.

For odd $N$, each residue has exactly one representative in
$[-\lfloor N/2\rfloor,\lfloor N/2\rfloor]$. This fixes every
$r_j$ and gives one optimal route. For even $N$, exactly one
intermediate residue admits the two representatives $-N/2$ and
$+N/2$. Either choice gives a valid route; all other steps of
the cumulative count are fixed. There are exactly two optima.

The minimum possible peak distance is consequently

$$
d_{\min}=\frac{2\lfloor N/2\rfloor}{\sqrt{a^2+b^2+N^2}}.
$$

## Two length-five families

On the route to $P$, every first-coordinate step is positive
and every second-coordinate step is negative. The third-coordinate
signs therefore specify the whole route.

| Family | Third-coordinate steps of the unique optimum | All shortest routes to $P$ | Minimum peak distance |
|---|---|---:|---:|
| {235} | $-,+,-,+,-$ | 10 | $4/\sqrt{38}$ |
| {145} | $-,-,+,-,-$ | 5 | $4/\sqrt{42}$ |

For both families the optimal peak half reading is 2.
Dividing the full reading by the length of its own plane normal
is essential when comparing distances across different planes.
Inversion gives the corresponding routes to $-P$.

## Independent bounded-route count

Start with one route at $H_0=0$. Each transfer updates the reading
by either $+a$ or $a-N$. For a chosen integer bound $B$, propagate
both counts, discard readings outside $[-B,B]$, and count routes
at zero after $N$ transfers. A final reading of zero forces exactly
$a$ increases in the third coordinate and thus the required endpoint.

For every coprime pair with $1\le a\le b$ and $a+b\le100$,
the count at $B=\lfloor N/2\rfloor-1$ was zero. At
$B=\lfloor N/2\rfloor$ the count was one for odd $N$ and two
for even $N$. All 1,522 tested classes agreed with the proof.

For the separate one-step case $a=0,b=1$, there is one route,
no intermediate site and zero peak distance. The calculation
characterizes available routes. A claim about which route carries
excitation requires a physical selection law.
