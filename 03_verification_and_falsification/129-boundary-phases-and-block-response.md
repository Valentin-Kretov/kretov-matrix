# 129. Boundary phases and the response of a ternary block

[Block phase and dynamical closure](./128-block-phase-and-dynamical-closure.md)

## Exact reduction for layered states

Take states constant within each layer. Write a block as three
consecutive layer phases $(a,b,c)$. Its left and right external
neighboring layers have phases $l,r$. All arithmetic is modulo
three. Initially each site's previous phase is its current phase
minus one.

The block readout gives equal weight to its three layers and uses
the middle phase at a tie. The microscopic selector for a site
uses weights 9, 8 and 9 for its left, own and right layers and
uses its own phase at a tie. Both operations on a layered triple
give the same function:

$$
F(a,b,c)=
\begin{cases}
a,&a=c,\\
b,&a\ne c.
\end{cases}
$$

If the outer phases agree, they dominate both counts. If they
differ and the middle matches one, the matching phase wins.
If all differ, both tie conventions select the middle phase.

The first updated block reading is therefore

$$
R_{abc}(l,r)=
1+F\big(F(l,a,b),\,F(a,b,c),\,F(b,c,r)\big)\pmod 3.
$$

The added unit comes from the specified initial buffer. Later
updates use the actual current-minus-previous phase at each site.

## A hidden middle phase has an observable consequence

The proposed retained record is $(a,F(a,b,c),c)$.
If $a\ne c$, this record reveals the middle phase exactly.
If $a=c$, it hides it completely. Thus the 27 internal states
give 21 distinct retained records. Only three records are
ambiguous, one for each common boundary phase.

Consider $(a,b,c)=(0,0,0)$ and $(0,1,0)$. Both give record
$(0,0,0)$. The first has $R=1$ for every external context.
The second also gives $R=1$ except at $(l,r)=(1,1)$, where
it gives $R=2$. This example can be embedded between identical
neighboring blocks in two full preparations.

## The smallest exact one-step response label

For each internal state, form the ordered list of its nine
outputs $R_{abc}(l,r)$ over the nine external phase pairs.
The 27 lists fall into exactly nine distinct classes.

Their structure follows directly from the selector:

- If $a=b$ or $b=c$, one endpoint and the middle selector are
  both fixed at $b$. The block responds with $b+1$ in every
  context. This gives three constant response lists.
- If $a=c\ne b$, the usual response is $a+1$. It changes to
  $b+1$ precisely when $l=r=b$. The ordered choice of distinct
  $a,b$ gives six such lists.
- If all three internal phases differ, the middle selector is
  $b$. The two endpoint selectors lie in $\{a,b\}$ and
  $\{b,c\}$ respectively. They can agree only at $b$, so
  the block always responds with $b+1$. These states reuse
  the three constant lists.

A stored internal label sufficient to predict the next block
reading for every supplied external context must distinguish
these nine lists. Nine labels also suffice by lookup. This is
a one-update input–output result for the stated preparation;
it assumes the two incident external phases are available.

## Independent network test

Enumerate all 19,683 initial ternary words on nine periodic
layers. Partition each word into three aligned blocks. For each
block retain its left phase, coarse phase and right phase.
The same record shifted by minus one gives the previous record.

Evolve the full microscopic two-layer rule using actual
neighbor counts and buffers. Group the runs by the initial
retained record of the whole network. At each horizon count
how many groups have more than one future coarse phase word.

| Updates | Distinct initial retained records | Records with multiple future coarse words |
|---:|---:|---:|
| 1 | 9261 | 828 |
| 2 | 9261 | 2814 |
| 3 | 9261 | 3102 |

Here $9261=21^3$ independently checks the grouping count.
The test concerns future coarse phases. An autonomous upper
level would also have to generate its outgoing boundary data
and its next response state. Those are stronger closure tests.
