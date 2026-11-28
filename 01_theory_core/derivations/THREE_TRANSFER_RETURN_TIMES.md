# Three-Transfer Return Times and Relative Amounts

[Path lengths and delays](./PATH_LENGTHS_AND_RECURRENCE.md) · [Exact return counts](./RETURN_AFTER_TWO_AND_THREE_TRANSFERS.md) · [Enumeration script](../../04_computational_and_it_sdk/examples/verify_return_paths.py)

Launch one unit from a lattice site and record the portion returning to that site on its third transfer. The ternary geometry determines the possible closed-path lengths. Travel times and returned amounts follow under the transport assumptions stated below.

## 1. Three lengths from the ternary shell

Let $\ell$ be the axial lattice spacing. Each of the three links has length $\ell$, $\sqrt{2}\ell$, or $\sqrt{3}\ell$. Closure restricts which triples of lengths can occur. Enumeration of all ordered displacement triples with zero vector sum gives the three classes in the table.

For the timing calculation, assume simultaneous launch, straight links, a common constant propagation speed $c$, and immediate onward transfer at intermediate sites. Define $\tau=\ell/c$. For the amount calculation, assume equal division among 26 outgoing channels at each transfer and additive contributions at the destination. Each ordered three-link route then carries $1/26^3$ of the launched unit.

| Arrival | Link lengths in units of $\ell$ | Return time in units of $\tau$ | Ordered routes | Share of the three-transfer return |
|---|---|---:|---:|---:|
| First | $1,\ 1,\ \sqrt{2}$ | $2+\sqrt{2}$ | 72 | $3/11$ |
| Second | $1,\ \sqrt{2},\ \sqrt{3}$ | $1+\sqrt{2}+\sqrt{3}$ | 144 | $6/11$ |
| Third | $\sqrt{2},\ \sqrt{2},\ \sqrt{2}$ | $3\sqrt{2}$ | 48 | $2/11$ |

The last column uses the **returned amount after three transfers** as its denominator. Relative to the **launched unit**, the three amounts are $72/26^3$, $144/26^3$, and $48/26^3$. Their sum is $264/26^3=33/2197$.

## 2. Why the equilateral route arrives last

The second class arrives later than the first because their path lengths differ by $(\sqrt{3}-1)\ell>0$.

To compare the last two classes, observe that

$$
(2\sqrt{2})^2=8,\qquad (1+\sqrt{3})^2=4+2\sqrt{3}<8.
$$

Both quantities being squared are positive. Hence $2\sqrt{2}>1+\sqrt{3}$, which gives

$$
3\sqrt{2}>1+\sqrt{2}+\sqrt{3}.
$$

The second route contains the longest individual link, yet the third route has the greatest total length. Arrival order is determined by the complete circuit.

## 3. A timing test independent of the absolute clock scale

Let $t_1,t_2,t_3$ be the ordered arrival times. The successive gaps are

$$
t_2-t_1=(\sqrt{3}-1)\tau,
\qquad
t_3-t_2=(2\sqrt{2}-1-\sqrt{3})\tau.
$$

Taking their ratio removes both the unknown launch-time offset and the scale $\tau$:

$$
\frac{t_3-t_2}{t_2-t_1}
=\frac{2\sqrt{2}-1-\sqrt{3}}{\sqrt{3}-1}
\approx 0.132.
$$

The second and third arrivals are therefore much closer together than the first and second. A timing measurement must resolve the smaller gap before it can distinguish all three classes.

## 4. How to interpret a return record

In a simulation, label each contribution by its number of completed transfers. At the origin, select the records with transfer count three and group them by their three squared link lengths. These integer triples identify the classes exactly, even if the displayed arrival times have been rounded.

Two comparisons can then be made separately:

- **Timing.** The gap ratio tests the assumed relation between path length and travel time. Its derivation does not use equal channel shares.
- **Returned amount.** The ratio $72:144:48=3:6:2$ tests the route weighting, provided contributions are assigned to the correct classes. Its derivation uses equal division and additivity.

A physical detector may combine signals from different transfer counts. Comparison with the table requires an independent way to isolate the three-transfer contribution or an explicit model of the overlapping signals. The three arrivals are returns from a single launch. Their existence establishes neither repeated circulation on one triangle nor a periodic three-tick oscillator.
