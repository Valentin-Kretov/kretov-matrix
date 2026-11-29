# 84. One trit recorded before the endpoint is known

[Endpoint-selected coordinate](./83-one-coordinate-resolves-transfer-class.md)

## What to retain at the first transfer

Let $u$ and $v$ be consecutive nonzero ternary displacements.
The first class $k$ is known and the final displacement $w=u+v$
will be observed. What must be retained about $u$ before $w$
is available?

For an axial first step, record the unique active axis.
For an edge first step, record the unique inactive axis.
Each record identifies one of the three existing coordinate axes
and fits in one trit. For a corner first step all axes are active,
so the class already supplies the required information.

The record refers to the same coordinate frame as the endpoint.
Any fixed assignment of the three axis labels to $-,0,+$ works.
Their encoding carries no physical sign or priority.

## Recovering the second active axes

Let $A(u)$ denote the set of active axes of $u$. The known class
and the advance record determine this set. On each axis, the
observed displacement gives the following exact rule:

- If $|w_i|=1$, exactly one step used axis $i$.
  The second step used it precisely when the first step did not.
- If $|w_i|=0$ or $2$, the two steps have the same activity on
  axis $i$. For $w_i=0$, activity in both steps means cancellation.
  For $|w_i|=2$, both steps used the observed sign.

This determines every active axis of $v$. Counting those axes
then gives its class. Opposite signs can still be indistinguishable
on an axis where cancellation occurred.

## Why three record values are necessary

Assume the advance record is a deterministic function of the
first step. The decoder receives that record, $k$ and $w$.
A record sufficient for all routes must distinguish any two first
steps that can give the same endpoint with different second classes.

**Axial first step.** Consider the three positive unit steps
$e_1,e_2,e_3$. For any distinct indices $i,j$, let $h$ be the
remaining index and take $w=e_j+e_h$. Starting with $e_i$ requires
the corner step $-e_i+e_j+e_h$. Starting with $e_j$ requires the
axial step $e_h$. Thus every pair among the three first steps
must receive different records.

**Edge first step.** Take the three positive edge steps, one
omitting each axis. Compare the step omitting $i$ with the step
omitting $j$, and choose $w=e_i$. The first requires a corner
second step. The second already supplied $e_i$ and requires only
an axial cancellation on its other active axis. Again all three
first steps must receive different records.

Thus three values are necessary for each of these known first
classes, even for recovering the second class alone. The axis
record attains that bound and also recovers the full active set.

## Exhaustive check

For each ordered pair $(u,v)$, generate the advance record from
$u$, compute $w$, and reconstruct the second active set using
only the record, $k$ and $w$. Compare it with the axes of $v$.

| First class | Ordered routes | Active-set mismatches |
|---|---:|---:|
| Axial | 156 | 0 |
| Edge | 312 | 0 |
| Corner | 208 | 0 |
| **Total** | **676** | **0** |

The result specifies the minimum number of distinguishable record
values under these observation conditions. A physical account of
memory would also have to identify what retains the axis label
and how it remains accessible when the endpoint is read.
