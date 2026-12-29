# Phase II · Inverse circle spectrum

**Mandate.** Identify the circle trace and its spectral multiplicities from
vacuum overlaps on three fixed positive arcs. Separate exact identifiability,
conditioning and the physical realization of the data. Work on
$\mathrm{Vir}_L\times\mathrm{Vir}_R$ primaries requires its own representation
hypotheses. The unlabelled trace alone supplies neither field products nor
a choice of internal symmetry.

## Requested inputs

* **I** · For each *fixed* word below, a complex limit of $W/W_4^m$
  as the common size $N\to\infty$ at fixed positive arc fractions.
  The desired value is $Z(x+iy)/Z(i)^m$ in the same normalization on
  every cover. Zeros require additive control. It suffices to assume this
  identification conditionally. There is no growing-word limit here.
* **III** · A word and a marking for the sublattice
  $\langle d,b+ai\rangle$, $a,d\in\mathbb N_{>0}$, $b\in\mathbb Z$,
  with $m=ad$, $4m$ copies, $x=b/d$, $y=a/d$ and consistent sign of $x$.
  One especially small family uses $b=1$, $a=d^2$ along any unbounded
  sequence of positive integers $d$. Identify any ambiguity in orientation
  or scalar multiplier. An anomalous theory would need a lift and a
  consistent trivialization.
* **Trace convention** · In the ordinary case use
  [circle](../../glossary.md#circle), $h,\bar h\ge0$,
  $\Delta=h+\bar h$, signed $s=h-\bar h\in\mathbb Z$,
  $Z(x+iy)=\sum e^{-2\pi y(\Delta-c/12)}e^{2\pi ixs}$, counting all states.
  Other vacuum energies and phases will be separate hypotheses.
  No conclusion about a microscopic family follows from these conventions.

## Offered outputs and handoff

Only linked results are offered as proposed arguments. The other IDs are reserved.

* **[P2-R](rectangles.md)** · Exact inversion from any unbounded
  subsequence of rectangular orders. The scalar modular turn gives
  $\kappa=\sum_{\alpha}\Delta_\alpha g_\alpha e^{-2\pi\Delta_\alpha}/B(1)$
  for $B(t)=\sum_\alpha g_\alpha e^{-2\pi t\Delta_\alpha}$.
  The largest weight is $1/B(1)$. VIII needs separate finite bounds on
  these sums and gaps.
* **[P2-S](sparse.md)** · For IV and VI, recover the oriented multiset of
  $(h,\bar h)$ with finite integer multiplicities, vacuum offsets, central
  charges in cylinder normalization and the absolute torus trace. Even
  $\operatorname{Re}+\operatorname{Im}$ of each selected ratio suffices.
  Use $Z(x+iy)$ with $\theta=2\pi x$ as requested by IV.
* **[P2-C](indices.md)** · For I and III, the requested sign and period
  order agree with [III's convention](../phase-03/INTERFACE.md).
  With a scalar modular turn, one cyclic skew word at each of *any*
  unbounded set of indices suffices. The exact theorem needs no rate.
  For finite precision use VIII's requested independent grid or the
  bounds below when registered.
* **[P2-J](jacobian.md)** and **[P2-F](finite.md)** · For VIII, the
  exact local query count is the parameter dimension on full-rank
  smooth families. It is $D^2$ generically for $D$ compact bosons.
  This gives the finite-budget obstruction complementary to P2-C even
  with smooth calibrated closed surfaces in the measurement menu.
* **[P2-V](virasoro.md)** · For IV and VI, test existence and recover the
  full graded unitary Virasoro pair by splitting off primaries and
  computing null relations at each grade. No field products are supplied.
* **P2-Q** · For VIII, bounds for spin separation, thermal tails and
  precision at fixed cutoff. Use an earlier heat bound, spectral gaps and
  a specified additive or relative tolerance on calibrated ratios.
* Further modules will distinguish finite data, lost phases, symmetry
  labels and vacuum conventions, and compare positive moments with
  determinant inversion.

No open physical step is used as a proved premise. Background and inherited
conventions are in [S1](../spectrum.md), [R1](../replicas.md),
[G1](../cover.md) and the [dated note, pp. 3–5 and 8](../../2026-12-29/universality.pdf#page=3).
No independent review is claimed.
