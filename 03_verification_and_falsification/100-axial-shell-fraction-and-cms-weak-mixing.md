# 100. Testing the axial shell fraction against the CMS weak mixing result

[Earlier electroweak pair audit](./ELECTROWEAK_PAIR_AUDIT.md)

## Geometric result

The 26 noncentral sites of the ternary cell form three classes
under cubic rotations: 6 axial sites, 12 edge sites and 8 corner
sites. A rotation-invariant selection of sites contains either
all or none of each class. Counting each site once gives the
following exhaustive inventory.

| Selected classes | Sites | Fraction of shell |
|---|---:|---:|
| Empty selection | 0 | 0 |
| Axial | 6 | 3/13 |
| Corner | 8 | 4/13 |
| Edge | 12 | 6/13 |
| Axial and corner | 14 | 7/13 |
| Axial and edge | 18 | 9/13 |
| Edge and corner | 20 | 10/13 |
| Full shell | 26 | 1 |

Within this construction, the fraction $3/13$ uniquely identifies
the axial selection. Its interpretation as a fraction of a
transferred quantity additionally requires equal channel shares
for the transfer being measured.

## Physical hypothesis under test

Test the specific equality

$$
\sin^2\theta^\ell_{\mathrm{eff}}=\frac{3}{13}.
$$

The left side denotes the effective leptonic weak mixing parameter
extracted by CMS from Drell–Yan dilepton angular data. CMS used
proton–proton collisions at a center-of-mass energy of 13 TeV.
That beam-system energy identifies the data sample. It does not
assign a 13 TeV renormalization scale to the parameter in this test.

The proposed identification was already under discussion when
this comparison was made. The comparison is retrospective.

## Numerical check

Use the final CMS result obtained with the CT18Z parton
distribution functions. Its quoted total uncertainty includes
experimental and theoretical contributions.

$$
\begin{aligned}
s_{\rm geom} &= 3/13 = 0.2307692308\ldots,\\
s_{\rm CMS} &= 0.23152 \pm 0.00031,\\
s_{\rm CMS}-s_{\rm geom} &= 0.0007507692\ldots,\\
(s_{\rm CMS}-s_{\rm geom})/0.00031 &= 2.42
\quad\text{(rounded).}
\end{aligned}
$$

The last line treats the geometric fraction as exact, as required
by the equality under test. It reports the discrepancy for this
measurement. It is not a probability assigned to the Matrix.

## Missing derivation

The geometric inventory answers which invariant selection gives
the proposed number. A physical derivation must establish why
the measured angular response selects the axial class and why
normalization counts all 26 channels equally in that experiment.

A stronger test would derive an angular observable from a specified
Matrix preparation and readout, then compare it with the published
Drell–Yan angular data. The present shell count supplies no such
angular response. No coefficient has been fitted to the residual.

[CMS publication, SMP-22-010](https://cms-results.web.cern.ch/cms-results/public-results/publications/SMP-22-010/index.html)
