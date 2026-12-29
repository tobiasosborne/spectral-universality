# Phase VII · Transfer of marked physical probes

**Mandate.** Give composition laws for scaling and crossover, change of
boundary, replica sewing and fusion on normalized analytic data. Look for
predictions at a new probe, including a coefficient beyond leading order.
Test [X1](../../dag.md#x1) independently of a free-state assumption and
compare with nonlinear waves. The [dated note, pp. 8–9](../../2026-12-29/universality.pdf#page=8)
poses these questions. The [register](../../dag.md) records the standing of
arguments. This handoff supplies no premise by itself.

## Inputs requested and conventions

* **I and III** · Retain the **projection to the base**, ordered oriented
  junctions, intermediate projections for towers, local coordinates,
  sheet and boundary labels, metric factors and multiplicities of lifts.
  Use [replica](../../glossary.md#replica) and the
  [III convention](../phase-03/INTERFACE.md). A lift needs a separate
  microscopic sewing law. Use additive errors near zeros.
* **IV** · Specify the spaces on oriented circles, polarized insertions,
  pairing for the two orientations, operator norms after collars, identity
  and fusion intertwiners including multiplicity indices. Identify which
  operations the measurement protocol can actually perform.
* **V** · In [charge](../../glossary.md#charge), the weight in the Airy
  integral is $1_{r\ge0}e^{-4\kappa^2 r}$ with $\kappa>0$. Use every fixed
  real cut $s$, $|\zeta|\le1$ for the physical counting limit, entire
  continuation only of the proposed limiting determinants. Higher probes
  need separate input. For connections retain sectors, local frames,
  continuation paths, scalar normalization and any invisible factors.
* **VI** · Specify which positive realizations preserve the twist,
  charge, boundary vectors and scale, and which local maps implement
  changes of realization. Unmarked scalar equality is insufficient.
* **VIII** · Specify a common norm budget, distance from poles and
  denominators, and whether an absolute remainder can resolve a given
  exponential scale.

## Intended exports

| ID | Input | Output sought |
|---|---|---|
| P7-X | Number conservation and a one-copy counting limit | Necessary and sufficient extra data for the full charged lift, plus a parity test |
| P7-EDGE | Off-diagonal information on the right tail | A quantitative criterion for the XXZ limit or a discrepancy |
| P7-CALC | Marked realizations, analytic continuations and allowed contractions | A functor, its equivalences, domain of composition and descent obstructions |
| P7-CONF | Rescaled auxiliary systems with matching across sectors | Controlled confluence, normalization and a test of the claimed renormalization rule |
| P7-NLS | A wave scaling map and marked monodromy | Predictions at a second realization with error and domain of validity |

[P7-X](sector-lift.md) is proposed. It gives the extra block-spectral
condition, the closed-disc bound and two independent obstructions. [P7-REM](removal.md)
retains both spin configurations with positive trace-class remainders.
[P7-TRUNC](triangular.md) controls every charge by one total removal
order using an exact diagonal cancellation. [P7-SAD](saddle.md) gives growing-order trace bounds
assuming the static identity (4.40) of P7-KRS. [P7-EDGE](edge.md)
then gives trace-norm convergence of the XXZ spin tail and a simultaneous
$O(\ell^{-1})$ charged error for all integer orders at filling one.
This is a proposed route to X1 using the static reservoir identity,
independent of the counting limit. The historical X1 row is unchanged.
[P7-PAIR](connected.md) computes the first interaction correction to
the state. [P7-PAR](parity.md) yields a negative $\ell^{-1}$ parity
difference at $\|K\|<1/2$, although the limiting equality holds.
[P7-FR](freezing.md) supplies the finite auxiliary calculation and
pole control for the mixed static input, following Krajnik. [P7-STAT](static.md)
derives the exact static input of P7-SAD for all Bernoulli fillings.
[P7-X1](xxz.md) combines the inputs and predicts all charged
limits and the finite-time parity coefficient directly from ordinary
counts at a different, freely evolving, inhomogeneous front. This is
the proposed physical answer to X1 and the starting point for auxiliary
confluence and normalized analytic transfer. [P7-RARE](rare.md)
resolves the exponentially small difference, including its prefactor
and two relative corrections, in a joint moving-cut limit.
[P7-SECT](rare-sectors.md) identifies the conditional quantum state
and its charged powers on the rare side, uniformly also at fixed
positive anisotropy in a bounded interval.
[P7-RPAR](rare-parity.md) proves a signed parity discrepancy with
relative error uniform even as the interaction factor tends to zero
on that side of the crossover.
[P7-UB](uniform-saddle.md) removes the singular normalization of
the scattering factors near $\Delta\ell=O(1)$ by Cauchy minors.
The estimates apply without prescribing a positive lower bound
on $\Delta^2\ell$.
For VI the local version of transfer will require positivity with arbitrary
spectators and support-preserving adjoints. A trace prediction alone
requires only a positive realization of the measured state.

[P7-KDV](kdv.md) supplies a normalized nonlinear wave and composable
linear transformations for lower-bounded Airy measures, including the
decreasing XXZ profile outside the monotonicity hypotheses of P5-CCR.
[P7-FLOW](crossover.md) identifies the continuum crossover scale with
KdV time. With P5-AIRY, a single calibrated wave divisor predicts the
pure-wall charged limits and the subleading coefficient. Alternatively
the free endpoint and its exponentially normalized linear hierarchy
recover the crossover.

[P7-CALC](calculus.md) defines the marked protocol functor, shared
gauges, limit certificates and obstructions, using P3-LIFT, P3-COLLAR,
P4-SEW, P4-CIRCLE, P4-FIELD, P5-DIV and P6-COLLAR conditionally.
[P7-CP](channels.md) characterizes normal unital boundary channels in
these bases from an additional polarized table, with a precise test
for multiplicative transfer, composition and normalized limits.
[P7-FUSE](fusion.md) resolves graded sewing and physical product
coefficients by iterated residues, adding P4-OPE and stating the
extra tests for finite associators.
[P7-CONF](confluence.md) gives an equivalence on all normalized
subpath transports with bounded integrated residual. It supplies
all-sector approximants by coalescing regular poles under P5-SECTOR,
using open ports with specified independent normalizations.
[P7-PULSE](pulse.md) tests that condition physically on two quantum
evolutions. It gives the end-phase counterterm, complex limiting
connection and a separate exponentially small probability term.

[P7-RINGS](rings.md) recovers the interior poles and cubic oscillator
coefficients of Painlevé I from two real angular traces. It uses
P5-CUBIC with the explicit change of deformation sign. [P7-NLS](waves.md)
gives the NLS cross-realization prediction with calibrated scattering
coordinates, separate inner and outer error windows and the precision
needed to reach sub-width accuracy.

[P7-JUMP](jump.md) gives an explicit rank-two spectral connection
for a bounded variation Airy profile. Step endpoints have logarithmic
frames. Their Stieltjes limit retains the moving-cut normalization.
[P7-DIL](dilation.md) proves the dilation law, exact finite-pole
motion, KdV compatibility and an $O_n(N^{-1}+\ell^{-1})$ transfer from
physical step approximants to the interacting front. It distinguishes
endpoint confluence, disappearance of the cluster and pole condensation.
[P7-RANK](rank.md) classifies finite separated Cauchy numerators
in every rational coordinate for P5-weight. The result excludes that
direct ansatz at positive XXZ interaction and filling, and excludes a
rational dual-pair ansatz for the pure dual kernel. It imposes no
general lower bound on all representations of a scalar.

Other IDs are reservations until registered. Work fixes the probe before removing
the regulator unless a simultaneous limit is stated. The split between
observable and analytic data, and any independently needed input for a new
realization, must remain visible. In particular a determinantal counting
law does not supply a quasifree state. No independent review is claimed.
