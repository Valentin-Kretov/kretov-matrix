# What an Exact Return Time Identifies

[Three-transfer return times](./THREE_TRANSFER_RETURN_TIMES.md) · [Path lengths and delays](./PATH_LENGTHS_AND_RECURRENCE.md) · [Cell axioms](../AXIOMS_AND_POSTULATES.md)

Can a two-link or four-link route return at exactly the same time as a three-link route? Under the common-speed transport hypothesis, this question has an exact answer. It depends on the three allowed lengths and is independent of how transfer is divided among channels.

## 1. The timing signature of a route

Let $\ell$ be the axial spacing, $c$ the common constant speed along straight links, and $\tau=\ell/c$. Measure elapsed time from a known launch and assume immediate onward transmission at each intermediate site.

For a finite route, let $f,e,v$ count links of lengths $\ell,\sqrt{2}\ell,\sqrt{3}\ell$, respectively. The counts are nonnegative integers. The elapsed time is

$$
T=(f+e\sqrt{2}+v\sqrt{3})\tau.
$$

The triple $(f,e,v)$ records link classes. It retains all three lengths even when routes with different orientations or traversal orders share the same triple.

## 2. Proof of uniqueness

Suppose two routes take exactly the same time. Subtract their count triples and denote the integer differences by $a,b,d$. Then

$$
a+b\sqrt{2}+d\sqrt{3}=0.
$$

Isolating the last term and squaring gives

$$
a^2+2b^2+2ab\sqrt{2}=3d^2.
$$

All terms except $2ab\sqrt{2}$ are integers. Since $\sqrt{2}$ is irrational, $ab=0$.

- If $b=0$, then $a=-d\sqrt{3}$. Irrationality of $\sqrt{3}$ forces $a=d=0$.
- If $a=0$, then $b\sqrt{2}=-d\sqrt{3}$. If both coefficients were nonzero, their ratio would have absolute value $\sqrt{3/2}$, which is irrational. Hence $b=d=0$.

Thus $a=b=d=0$. Routes have equal elapsed times **if and only if** their three link counts agree. In particular, their total transfer counts $f+e+v$ must also agree.

The proof applies to open and closed routes. A detector placed at the launch site supplies the additional observation that the route closed. Timing alone cannot establish closure, distinguish opposite orientations, or identify which triangle was traversed.

## 3. The nearest competing return in the three-transfer window

Exact uniqueness does not specify the clock resolution needed to observe it. For the three arrivals derived previously, the nearest competing returns can be located without enumerating arbitrarily long paths. Every link takes at least $\tau$.

| Closed route or route class | Transfers | Link counts $(f,e,v)$ | Elapsed time $T/\tau$ |
|---|---:|---:|---:|
| Triangle with two axial links | 3 | $(2,1,0)$ | $2+\sqrt{2}\approx3.4142$ |
| Out and back along a vertex link | 2 | $(0,0,2)$ | $2\sqrt{3}\approx3.4641$ |
| Four axial links around a unit square | 4 | $(4,0,0)$ | $4$ |
| Triangle with three distinct lengths | 3 | $(1,1,1)$ | $1+\sqrt{2}+\sqrt{3}\approx4.1463$ |
| Triangle with three edge-class links | 3 | $(0,3,0)$ | $3\sqrt{2}\approx4.2426$ |

The table contains every distinct return time from $(2+\sqrt{2})\tau$ through $3\sqrt{2}\,\tau$, inclusive. Two-transfer returns must retrace one link. The three-transfer classes are exhausted by the closed-triangle enumeration. A four-transfer route containing even one non-axial link takes at least $(3+\sqrt{2})\tau$, beyond this window. Five or more transfers take at least $5\tau$.

The closest pair in the table consists of the first triangle return and the two-transfer vertex return. Their separation is

$$
\Delta T_{\min}
=(2\sqrt{3}-2-\sqrt{2})\tau
\approx 0.04989\,\tau.
$$

Consequently, resolving the three triangle arrivals from one another is a weaker requirement than resolving them in a record that also contains two-transfer returns.

## 4. A finite-resolution criterion

Suppose the launch reference and $\tau$ are known and the total timing error for an individual ideal arrival is bounded in magnitude by $\varepsilon$. For two predicted times separated by $\Delta T$, their error intervals are disjoint when $2\varepsilon<\Delta T$. For the closest pair above, a sufficient bound is therefore

$$
\varepsilon
<\frac{2\sqrt{3}-2-\sqrt{2}}{2}\,\tau
\approx 0.02494\,\tau.
$$

This bound addresses classification by arrival time in the stated window. A physical comparison must also account for pulse width, detector response, and uncertainty in the time scale. Additional site-dependent waiting times would change the timing equation itself.

For a simulation, the exact record is simpler: store the integer triple $(f,e,v)$ along with each contribution and evaluate its arrival time only when needed. Contributions with the same triple can be grouped without rounding. Keep their directed paths separately whenever the observable concerns circulation.
