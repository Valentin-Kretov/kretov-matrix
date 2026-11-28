# Recovering Channel Shares from Three Triangle Returns

[Three-transfer return times](../01_theory_core/derivations/THREE_TRANSFER_RETURN_TIMES.md) · [Return-time identifiability](../01_theory_core/derivations/RETURN_TIME_IDENTIFIABILITY.md) · [Verification protocols](./VERIFICATION_PROTOCOLS.md)

Equal division among 26 channels predicts the ratio $3:6:2$ for the amounts returning along the three triangle classes. Does measuring this ratio recover equal division uniquely? Within the transfer law specified below, it does.

## 1. Conditions of the test

Launch one unit at the origin. Assume that each transfer obeys the following conditions:

1. Every face-class channel receives the same share $a$, every edge-class channel the same share $b$, and every vertex-class channel the same share $c$.
2. These shares are positive and remain the same at every site and transfer, regardless of the incoming direction or earlier transfers.
3. The full incoming amount is distributed among the outgoing channels. Contributions add when they meet.

There are 6 face, 12 edge, and 8 vertex channels. Conservation at a transfer gives

$$
6a+12b+8c=1.
$$

The symbols $a,b,c$ denote quantities to be recovered. The test does not assume their equality. A record must distinguish the three triangle classes, either by counting link types directly or by resolving arrival times under the stated timing hypothesis.

## 2. Forward calculation

Let $X,Y,Z$ be the amounts returned to the origin after three transfers in the classes below. The signature lists the **squared** link lengths in axial step units. Since each step acts on the portion received, the share carried by a route is the product of its three channel shares.

| Return class | Signature | Ordered routes | Share per route | Returned amount |
|---|---|---:|---:|---:|
| $X$ | $(1,1,2)$ | 72 | $a^2b$ | $72a^2b$ |
| $Y$ | $(1,2,3)$ | 144 | $abc$ | $144abc$ |
| $Z$ | $(2,2,2)$ | 48 | $b^3$ | $48b^3$ |

The route counts follow from the ternary shell geometry. They stay fixed as the shares vary within the conditions of this test.

## 3. Inverse calculation

Taking ratios cancels the common launch amount. The first two classes give the vertex-to-face share ratio. The first and third give the edge-to-face share ratio:

$$
\frac{c}{a}=\frac{Y}{2X},
\qquad
\frac{b}{a}=\sqrt{\frac{3Z}{2X}}.
$$

The positive square root is fixed by the positivity of transferred amounts. Write $r=b/a$ and $s=c/a$. Conservation then sets the absolute shares:

$$
a=\frac{1}{6+12r+8s},\qquad b=ra,\qquad c=sa.
$$

For $X:Y:Z=3:6:2$, these formulas give $s=1$ and $r=1$. Consequently,

$$
a=b=c=\frac{1}{26}.
$$

Thus, under the stated conditions, the return ratio $3:6:2$ is both necessary and sufficient for equal division among the 26 channels.

## 4. An independent check using the source amount

The ratios supply two independent numbers, exactly enough to recover the two independent share ratios. A positive measured ratio by itself therefore cannot verify the assumed transfer law: the inverse formulas can assign class shares to any positive ratio.

An independently measured launch amount supplies an additional check. Recover $a,b,c$ from the ratios, then calculate the predicted fraction returning on the third transfer:

$$
P_3=72a^2b+144abc+48b^3.
$$

For equal channels, $P_3=264/26^3=33/2197$. Compare this value with the combined three-transfer return divided by the independently measured source amount. For example, uniform attenuation at the detector can leave the ratio exactly $3:6:2$ while reducing the recorded total. The absolute check detects that discrepancy, although its cause still requires investigation.

## 5. Boundary of the inference

If routing depends on the incoming direction, the share sent along the second link of a triangle can depend on its first link. The three route products in the table then require transition-specific factors. Likewise, unequal shares within a radial class invalidate the use of one common product for all routes in that class.

For the proposed circulation mechanism, this boundary matters: an orientation-dependent interaction could change which routes persist. The three-return test gives an exact reference for a cell that redistributes each arrival without directional memory. A departure identifies a failure of at least one test condition. Establishing directional memory specifically requires a record that preserves incoming and outgoing directions at the same site.
