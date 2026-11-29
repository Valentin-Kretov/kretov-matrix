# 95. Corner-transfer distance to an off-axis site in a plane

[Planes containing a corner direction](./94-planes-containing-a-corner-direction.md)

## What is being counted?

Fix the line through the origin in direction $(1,1,1)$.
Every plane considered here contains that line. Start at the origin
and allow the eight signed corner steps $(\pm1,\pm1,\pm1)$.
Find the fewest transfers needed to reach a site in the plane
outside the fixed line. Intermediate sites may lie anywhere in
the corner-reachable lattice. We then test what changes if every
intermediate site must also belong to the plane.

## Exact transfer distance

After $N$ corner steps, each coordinate is the sum of $N$ signs.
A point is reachable precisely when its three coordinates have the
same parity. For such a point, its shortest distance in transfers is

$$
D(x,y,z)=\max(|x|,|y|,|z|).
$$

Each step changes any coordinate by at most one, giving the lower
bound. To attain it, take $N$ equal to the displayed maximum.
For each target coordinate $q$, choose $(N+q)/2$ positive signs
and $(N-q)/2$ negative signs. Combining the three sign sequences
coordinate by coordinate gives an allowed route of length $N$.

## First off-axis site in a plane

Use the primitive plane normal $(a,b,-a-b)$ from step 94, with
$0\le a\le b$ and $\gcd(a,b)=1$. The plane equation is

$$
a(x-z)+b(y-z)=0.
$$

The coordinate differences of a reachable point are even.
Coprimality then gives an integer $t$ such that

$$
x-z=2bt,\qquad y-z=-2at.
$$

The fixed line corresponds to $t=0$. For an off-axis point,
$|x-y|=2(a+b)|t|$. Since $|x-y|\le 2D$, every route to such
a point needs at least $a+b$ transfers.

The point $(a+b,-a-b,a-b)$ lies in the plane, is off the line,
and has three coordinates of the same parity. Its transfer
distance is exactly $a+b$. Thus the lower bound is attained.

| Plane family | $(a,b)$ | Squared normal length | Minimum transfers |
|---|---|---:|---:|
| {110} | $(0,1)$ | 2 | 1 |
| {112} | $(1,1)$ | 6 | 2 |
| {123} | $(1,2)$ | 14 | 3 |
| {134} | $(1,3)$ | 26 | 4 |
| {235} | $(2,3)$ | 38 | 5 |
| {145} | $(1,4)$ | 42 | 5 |

## Can the route stay inside the plane?

For a corner step $(u,v,w)$ to lie in the plane, it must satisfy
$au+bv=(a+b)w$. If $a,b>0$, the right side has magnitude $a+b$.
Equality forces $u=v=w$. Every in-plane corner route from the
origin therefore stays on the fixed line. Reaching an off-axis
plane site requires at least one intermediate site outside the
plane.

The case $a=0$ is different. Primitivity gives $b=1$, the plane
equation is $v=w$, and four corner steps satisfy it. For example,
$(1,-1,-1)$ reaches an off-axis site in one in-plane transfer.

## Independent enumeration and physical scope

Starting from the origin, expand all eight corner moves at each
layer and retain the first arrival at each site. Through layer 12,
this gives 3,925 distinct sites. For each of the 24 coprime pairs
with $0\le a\le b$ and $a+b\le12$, scan these sites for the first
off-axis arrival in its plane. All 24 minima agree with $a+b$.

The transfer count measures geometric accessibility from the
origin. A physical law would still have to specify which routes
carry excitation under load and whether intermediate excursions
outside the target plane contribute to slip.
