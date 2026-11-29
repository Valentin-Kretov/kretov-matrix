# 97. Changing sides of a plane without visiting a plane site

[Shortest corner routes and first return to a plane site](./96-shortest-corner-route-multiplicity.md)

## A three-transfer example

Take the plane with normal $(1,2,-3)$ and the first off-axis
endpoint $P=(3,-3,-1)$. One shortest route visits the sites

$$
(0,0,0),\quad (1,-1,-1),\quad (2,-2,0),\quad (3,-3,-1).
$$

Evaluate $H=(x+2y-3z)/2$ at these sites. The sequence is
$0,1,-1,0$. Neither intermediate site belongs to the plane,
yet the route changes sides between the first and second sites.
A straight segment joining them intersects the plane. The signs
at the sites are defined even without specifying a path between them.

## Exact count for a primitive plane

Use the normal $(a,b,-a-b)$ with $1\le a\le b$ and
$\gcd(a,b)=1$. Set $N=a+b$ and fix $P=(N,-N,a-b)$.
A shortest route to $P$ has $a$ increases and $b$ decreases
in the third coordinate. The first two coordinates at step $j$
are always $j$ and $-j$.

If $r_j$ counts the third-coordinate increases through step $j$,
the signed plane reading divided by two is

$$
H_j=aj-Nr_j.
$$

The initial and final readings are zero. The $N$ readings
$H_0,\ldots,H_{N-1}$ have distinct residues modulo $N$:
their residues are $aj$, and $\gcd(a,N)=1$. In particular,
the minimum and maximum of these readings each occur just once.

Group the step sequences by cyclic rotation. Each group has
exactly $N$ members. A shorter period would make the sequence
a repetition, with the repetition count dividing both $a$ and $b$.

Starting immediately after the prefix with the lowest reading
makes every intermediate reading positive: cyclically restarting
subtracts that unique minimum from every other prefix reading.
Starting at the highest reading makes every intermediate reading
negative. Every other starting position encounters both a higher
and a lower reading along the route.

Thus each group has one route on each side and $N-2$ routes
visiting both sides. Writing $M=\binom{N}{a}$, the exact counts
for one endpoint are

| Intermediate-site readings | Route count |
|---|---:|
| All positive | $M/N$ |
| All negative | $M/N$ |
| Both signs occur | $M(N-2)/N$ |

Inversion gives the same counts at $-P$ and exchanges the signs.
For the primitive case $a=0$, $b=1$, the route has just one step
and no intermediate site. Its classification is separate.

## Independent check and scope

For every coprime pair $1\le a\le b$ with $a+b\le20$, enumerate
all choices of the $a$ increasing steps. For each route, accumulate
the signed readings and classify its intermediate sites by their
signs. All 647,792 routes across 64 plane classes agreed with
the counts above.

The fraction $(N-2)/N$ describes the set of shortest routes.
Converting it into a fraction of transferred excitation requires
a physical rule assigning contributions to those routes.
