# Electroweak Quantities and the Test for an Opposite Pair

[Cell axioms](../01_theory_core/AXIOMS_AND_POSTULATES.md) · [Intrinsic site identity](../01_theory_core/derivations/INTRINSIC_SITE_IDENTITY.md)

The manuscript compares the fraction of axial shell channels, $6/26$, with the weak mixing quantity $\sin^2\theta_W$. This comparison raises two questions. Is the fraction a consequence of the ternary cell? Does it identify a physical pair on opposite shell sites? The questions have different answers.

## 1. What the ternary cell establishes

Let $v=(x,y,z)$ be a noncentral site with coordinates in $\{-1,0,+1\}$. Polarity reversal sends $v$ to $-v$. The radial class is determined by $k(v)=x^2+y^2+z^2$, so $k(-v)=k(v)$.

| Shell class | Sites | Opposite partner belongs to | Opposite pairs |
|---|---:|---|---:|
| Face centers | 6 | Face centers | 3 |
| Edge midpoints | 12 | Edge midpoints | 6 |
| Vertices | 8 | Vertices | 4 |

With equal transfer to all 26 destinations, the six face centers receive exactly $6/26=3/13$ of one outward transfer. Those six sites already contain both ends of three axes. Their complement contains both ends of the other ten. Reversing every polarity leaves the partition unchanged.

This supplies a general test. A quantity claimed to identify the **orientation** of a pair must distinguish $v$ from $-v$. A class share answers a different question: how much lies in a set that contains both orientations?

## 2. What the physical inventory establishes

Write $g$ for the weak $SU(2)$ coupling and define $\alpha_2=g^2/(4\pi)$. With the electromagnetic coupling and the weak mixing angle defined consistently through $e=g\sin\theta_W$, their dimensionless values satisfy

$$
\alpha_{\rm em}=\alpha_2\sin^2\theta_W.
$$

Thus if the manuscript's weak coupling denotes $\alpha_2$ under this convention, the three entries encode at most two independent numbers at a specified scale. A derived observable can still have a distinct role in the Matrix. Counting it as an independent numerical input requires separate justification.

The manuscript lists $0.00729735256$, $0.0338$, and $0.2312$ for the three quantities. Direct multiplication of the latter two gives $0.00781456$. The printed decimals therefore cannot be used together as one consistent numerical evaluation of the identity at their stated precision. To complete the physical comparison, record the definition, scale, and prescription attached to each entry. Definitions of the weak mixing angle used for different measurements need not give the same numerical value.

Source: [Particle Data Group, Electroweak Model and Constraints on New Physics, section on the weak mixing angle](https://pdg.lbl.gov/2023/reviews/rpp2023-rev-standard-model.pdf).

## 3. What would promote the comparison to a prediction?

The geometric value $3/13=0.230769\ldots$ and the manuscript value $0.2312$ differ by approximately $0.000431$. Converting both to balanced ternary preserves this difference. Its physical interpretation depends first on identifying which measured quantity and which scale the Matrix predicts.

For a prediction, the cell law must explain why a specified measurement samples the face-center channels, why its normalization samples the entire shell, and why the contributions have equal weight under that preparation. These conditions must be stated before comparison with the measured value. The present derivation supplies the geometric fraction and leaves the measurement correspondence open.

## 4. A test for a genuine polarity observable

Suppose a physical preparation yields a comparable scalar reading $A(v)$ for each directed channel. The difference within an opposite pair is

$$
\Delta(v)=A(v)-A(-v),\qquad \Delta(-v)=-\Delta(v).
$$

Its sign has the three values $-,0,+$. A zero reading means the two responses balance; both sites remain present. Moreover, two nonzero equal responses can change together while their difference stays zero. Recording the two individual responses preserves information lost in the difference.

This construction gives a precise place for the manuscript's distinction between **persistent poles** and **changing relations**. Applying it to a specific physical pair requires identifying the preparation, the two readings, and an operation that exchanges the poles. The electroweak comparison provides a dependency among entries and a candidate class fraction. It does not yet provide that exchange operation or select an opposite pair.
