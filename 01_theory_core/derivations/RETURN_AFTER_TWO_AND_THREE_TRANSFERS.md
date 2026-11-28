# Return to the Origin After Two and Three Transfers

[Cell axioms](../AXIOMS_AND_POSTULATES.md) · [Closed paths and circulation](./CLOSED_PATHS_AND_CIRCULATION.md) · [Path lengths and return](./PATH_LENGTHS_AND_RECURRENCE.md)

A detector at the starting site can register a return without identifying the route that produced it. The ternary cell allows an exact calculation of this ambiguity. The route counts below follow from geometry alone. Converting them into returned quantities requires a specified transfer rule.

## 1. What counts as a route?

At each site the allowed displacement set is

$$
S=\{-1,0,+1\}^3\setminus\{(0,0,0)\}.
$$

Starting at the origin, an ordered route of length $n$ is a sequence of $n$ displacements from $S$. It returns to the origin precisely when their vector sum is zero. Opposite traversal orders are recorded separately because they give different directed transfer histories.

Here $n$ counts transfers. Links can have different lengths, so routes with the same $n$ need not take the same physical time.

## 2. Two transfers: exact retracing

Choose any first displacement $u\in S$. The second displacement must be $-u$ to return to the origin. Its value is fixed by the first choice. Thus exactly 26 of the $26^2$ ordered routes return after two transfers.

Every such route traverses one link in both directions. Its net directed transfer along that link is zero when the outward and returning quantities are equal.

## 3. Three transfers: count one coordinate first

Write the displacements as $u,v,w$. Closure requires $u+v+w=0$ in each coordinate. For a single coordinate, three entries from $\{-1,0,+1\}$ sum to zero in exactly seven ordered ways:

- One triple has three zeros.
- Six triples are the permutations of $(-1,0,+1)$.

The three coordinates can be chosen independently. This gives $7^3=343$ closed sequences before excluding zero displacement vectors. A zero in one coordinate is allowed; a step that is zero in all three coordinates is excluded by the definition of $S$.

If one specified displacement is the zero vector, the other two must be opposites. There are 27 choices for that pair at this stage of the count, including the all-zero pair. If two specified displacements are zero, closure forces the third to be zero as well. Inclusion–exclusion therefore gives

$$
N_3=7^3-3\cdot27+3\cdot1-1=264.
$$

Each of these routes visits two distinct intermediate sites. If either intermediate site were the origin, or if both intermediate sites coincided, one of the three steps would be zero. Thus every three-transfer return traces a triangle. Reversing its orientation pairs the 264 routes into **132 distinct triangles through the origin**.

## 4. Independent check by the first displacement

Fix the first displacement $u$. A second displacement $v$ permits closure if $w=-u-v$ also belongs to $S$. In a coordinate where $u$ is nonzero, exactly two values of that coordinate of $v$ keep $w$ within the ternary range. Where $u$ is zero, all three values are available.

If $u$ has $k$ nonzero coordinates, this gives $2^k3^{3-k}$ choices before two exclusions: $v=0$ and $v=-u$. The second exclusion would make the final step zero.

| First displacement | Number of first choices | Valid continuations per choice | Ordered returns |
|---|---:|---:|---:|
| Face class, $k=1$ | 6 | $2\cdot9-2=16$ | 96 |
| Edge class, $k=2$ | 12 | $4\cdot3-2=10$ | 120 |
| Vertex class, $k=3$ | 8 | $8-2=6$ | 48 |
| **Total** | **26** | | **264** |

Although every site offers 26 possible first directions, the number of ways to close a triangle depends on the radial class of the first step.

## 5. Conditional benchmark for the returned quantity

For this benchmark, launch one unit at the origin. At every subsequent transfer, let each incoming portion divide equally among all 26 outgoing channels. Assume the portions add at a destination and undergo no retention, cancellation, or interaction. Extending equal division to every arrival is an explicit benchmark assumption. The manuscript leaves the interaction of arriving pulses open.

Under these conditions each ordered route of $n$ transfers carries $26^{-n}$ of the original unit.

| Transfers | Ordered routes | Routes ending at the origin | Fraction at the origin |
|---:|---:|---:|---:|
| 2 | $26^2=676$ | 26 | $1/26$ |
| 3 | $26^3=17576$ | 264 | $264/17576=33/2197$ |

The last column groups contributions by the number of completed transfers. Comparing it with a detector reading at a specified time requires a propagation and arrival model.

The three-transfer signal contains contributions from 132 triangles traversed in both orientations. Under equal division, each triangle and its reverse contribute equally to the return. A detector at the origin accumulates both contributions, while their oriented currents cancel pairwise. Detecting persistent circulation therefore requires a direction-resolved record across repeated circuits. The exact return fraction above provides a reference signal that already exists before any mechanism for sustained circulation is introduced.
