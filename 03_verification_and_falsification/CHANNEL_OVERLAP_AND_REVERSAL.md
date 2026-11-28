# Channel Overlap and Opposite-Direction Balance

[Two-transfer return bound](./TWO_TRANSFER_RETURN_BOUND.md) · [Cell axioms](../01_theory_core/AXIOMS_AND_POSTULATES.md) · [Verification protocols](./VERIFICATION_PROTOCOLS.md)

A two-transfer return of $1/26$ certifies equal channel shares when opposite directions are known to receive equal shares. This protocol removes that prior symmetry assumption by adding a direction-resolved record of the first transfer.

## 1. Two quantities from separate records

Launch a unit quantity. Record the fraction $q_v$ reaching each of the 26 shell destinations after one transfer, using the source amount for normalization. The derivation assumes $q_v\geq0$ and $\sum_{v\in S}q_v=1$.

From this first record, calculate the channel overlap

$$
H=\sum_{v\in S}q_v^2.
$$

The overlap has a direct interpretation: if two independent destination samples are drawn according to the recorded shares, $H$ is the probability that they select the same destination. The calculation itself needs only the 26 fractions.

Separately, record the fraction $P_2$ returning to the origin after exactly two transfers. If the same shares apply at every site independently of the incoming direction, and arriving quantities add, the predicted return is

$$
P_2^{\mathrm{pred}}=\sum_{v\in S}q_vq_{-v}.
$$

Keep the measured return separate from this prediction. Computing both sides from the first record would leave the second transfer untested.

## 2. What each difference measures

Normalization gives the first identity. Pairing every displacement with its opposite gives the second:

$$
H-\frac1{26}
=\sum_{v\in S}\left(q_v-\frac1{26}\right)^2,
$$

$$
H-P_2^{\mathrm{pred}}
=\frac12\sum_{v\in S}(q_v-q_{-v})^2.
$$

The factor $1/2$ counts each of the 13 opposite pairs once. The first identity vanishes exactly when all 26 shares are equal. The second vanishes exactly when both directions in every opposite pair carry equal shares. Thus a cell can have exact opposite-direction balance while assigning different weights to different pairs.

## 3. An unequal allocation with the same return

Start with $1/26=2/52$ in every channel. Transfer $1/52$ of the launched unit from the positive $y$ channel to the positive $x$ channel. This gives

$$
q_{(1,0,0)}=\frac3{52},\qquad
q_{(0,1,0)}=\frac1{52}.
$$

The remaining 24 channels still carry $2/52$ each. In particular, both negative-axis partners retain their original shares. The two changed pairs together contribute

$$
2\left(\frac3{52}\frac2{52}
+\frac1{52}\frac2{52}\right)
=\frac{16}{52^2}
$$

to the predicted return, exactly their contribution before the redistribution. All other pairs are unchanged. The resulting diagnostics are

| Quantity | Exact value |
|---|---:|
| Predicted two-transfer return | $1/26$ |
| Excess channel overlap, $H-1/26$ | $1/1352$ |
| Opposite-direction imbalance, $H-P_2^{\mathrm{pred}}$ | $1/1352$ |

The redistribution occurs entirely within the face class. It therefore preserves all three radial class totals as well as the total return. A direction-resolved first-transfer record detects it. The chosen fractions form an exact test case; they introduce no coefficient into the physical model.

## 4. Test of the second transfer

Use the first-transfer record to predict $P_2^{\mathrm{pred}}$, then form the residual from the independent return measurement:

$$
\delta=P_2-P_2^{\mathrm{pred}}.
$$

An exact nonzero residual rules out the recorded first-step shares together with the assumed repeated, direction-independent-of-arrival transfer rule and additive collection for that run. Possible causes can be distinguished by recording the outgoing shares at a site for different incoming directions. With measured data, the comparison also requires uncertainties in the source normalization, the channel readings, and the isolated return.

An exact zero residual establishes agreement for this aggregate observable. Different conditional routing rules can yield the same total. Testing directional memory requires preserving which incoming direction preceded each outgoing transfer.
