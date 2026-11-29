# 99. A local construction for minimum plane excursion

[Minimum excursion of a shortest corner route](./98-minimum-excursion-of-a-shortest-corner-route.md)

## What information does one step require?

Fix the primitive plane normal $(a,b,-N)$ with
$1\le a\le b$, $\gcd(a,b)=1$ and $N=a+b$.
Choose the first off-axis endpoint $P=(N,-N,a-b)$.
On a shortest route to $P$, the first coordinate increases
and the second decreases at every step.

At the current site $(x,y,z)$, read

$$
H=\frac{ax+by-Nz}{2}.
$$

The two possible corner steps give the following updates:

| Corner step | Next reading |
|---|---:|
| $(+1,-1,-1)$ | $H+a$ |
| $(+1,-1,+1)$ | $H-b$ |

Choose the reading with smaller absolute value. At equality,
retain both choices. Since the plane normal is fixed, comparing
these magnitudes is exactly equivalent to comparing perpendicular
distances. The comparison uses the current site and the chosen
geometry.

## Why the local choice attains the global minimum

Both candidate readings have the same residue modulo $N$.
They differ by exactly $N$. Starting at zero, suppose the current
reading lies in the closed interval $[-N/2,N/2]$. Then $H-b$
is at most $N/2$, and $H+a$ is at least $-N/2$. Since they
are spaced by $N$, at least one candidate lies in the interval.
Choosing the smaller magnitude keeps the route in that interval.

After $j$ steps the reading is congruent to $aj$ modulo $N$.
Before the final step these residues run through all residue
classes, forcing a peak of at least $\lfloor N/2\rfloor$ on
every route. The local construction attains this lower bound.
After $N$ steps the only allowed representative of zero in the
interval is zero itself. This fixes the number of positive
third-coordinate steps at $a$ and gives the required endpoint.

Conversely, a route attaining the bound must remain in the same
interval. Where only one candidate lies inside, its choice is
forced. Two candidates fit only at the opposite boundaries of
the interval, where their magnitudes are equal. The local rule
therefore generates every optimum. Odd $N$ gives one route;
even $N$ gives two.

## Why the sign of the reading alone is insufficient

For $(a,b)=(1,4)$, the updates are $H+1$ and $H-4$.
On the unique optimal route the same positive sign occurs
at two sites requiring different actions:

| Current $H$ | Candidates | Chosen $H$ | Third-coordinate step |
|---:|---|---:|---:|
| 1 | 2, −3 | 2 | −1 |
| 2 | 3, −2 | −2 | +1 |

Thus a deterministic rule given only the current sign and the
fixed plane cannot reproduce this route. The exact reading
suffices. Equivalently, the decision can use a ternary comparison:
$2H<b-a$, $2H=b-a$, or $2H>b-a$. The threshold follows by
comparing $(H+a)^2$ and $(H-b)^2$.

## Computational check and physical scope

For every coprime pair with $1\le a\le b$ and $a+b\le300$,
start at zero and propagate only the locally minimizing updates.
Keep both choices at ties and count paths when their readings
merge. Across 13,699 classes, all 18,282 resulting paths ended
at the required target. Each class attained the predicted peak
and the predicted number of optima.

This construction assumes a selected plane, endpoint and
minimum-excursion criterion. Its physical use requires a transfer
mechanism that supplies the comparison and a reason that the
excitation follows it.
