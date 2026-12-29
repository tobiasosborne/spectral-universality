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

* **[P2-L](agreement.md)** · Compatibility checkpoint for I, III and IV.
  [P1-THERM](../phase-01/thermal.md) or the
  [P4-SPIN](../phase-04/spin-sewing.md) construction supplies the
  oriented torus law. Equation (1) agrees with
  [P4-CHARGE](../phase-04/coefficient.md) including multiple vacua.
  The torus-only criterion is independent of smooth sewing.
* **[P2-I](first-orientation.md)**, **[P2-NINE](nine.md)** and
  **[P2-UNIFORM](uniform.md)** · The first possible nonreal unmarked
  continuum signals occur at 6 copies overall, 9 with relative
  lengths $1,2,4$, 18 on uniform triangular lifts and 24 on square
  lifts. Raw finite signals can occur earlier. **[P2-PL](period-bounds.md)**
  supplies exact period enclosures from trial edge cochains. The two
  integer checks are [orientation](verify_orientation.py) and
  [row signs](verify_rows.py).
* **[P2-Y](symmetry.md)** and **[P2-Z](sectors.md)** · Marked temporal
  traces recover internal representations. The scalar modular
  calibration uses the full circle trace. For a neutral vacuum sector
  supply its actual turn law and relative normalization. P2-Z (3)
  covers a known mixing matrix. A single projected trace can give a
  strictly wrong charge if used in the full-trace formula.
* **[P2-G](multipliers.md)** · One path removes an analytic unknown
  twist factor. Two heights remove an arbitrary factor common to them.
  A smooth phase can mask orientation on a single path.
* **[P2-B](menu.md)** · The full torus recognition input can be
  recovered from one mixed real number per chosen height and width
  with the stated recurrence of twist residues.
* **[P2-E](frames.md)** · Lifted cylinder energies and momenta without
  vacuum assumptions, exact scalar calibration freedoms, and constant
  modular multipliers. A full-turn phase alone gives only the charge
  difference modulo $24$.
* **[P2-T](rows.md)** · For I, III and VIII, every square lift has
  an exact finite positive row and cyclic shift. Equations (1)–(2)
  give $|W_N(L)|\le W_4^{ad}$ for all sizes and all states. Equation
  (6) gives actual nonnegative power sums in the twist Fourier sectors.
  This strengthens the finite skew raw bound to one without a heat input.
* **[P2-P](tower.md)** and **[P2-U](circle.md)** · For IV and VI, the
  square-lift ratios themselves admit necessary and sufficient spectral
  recognition tests. Fixed-height limits at sparse heights per width,
  positive scale and integer dilations give a discrete heat list and
  compatible residues. Sector radii test nonnegative chiral weights.
  One sequence of rational turns tests full modular invariance. No
  higher genus, preassigned trace, or continuum Hilbert space is needed
  on this route. This is spectral recognition only.
* **[P2-K](qubits.md)** and **[P2-H](parents.md)** · All macroscopic
  cuts and rectangular limits can coexist with a strictly wrong rotated
  square even for unique translation-invariant qubit ground states at
  each size. The constructed parents have growing range and tiny gaps.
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
* **[P2-N](null-walls.md)** · For VIII, primary counts additionally need
  rank and descendant-assignment certificates. A uniform dimension gap
  does not prevent a rank jump.
* **[P2-A](angles.md)** and **[P2-Q](precision.md)** · For I and VIII,
  one odd prime twist $1/d$ with $d>2\lfloor E\rfloor$ plus its
  same-index zero-twist reference suffices at each of $r$ heights
  $T,\ldots,T+r-1$ for $r$ isolated levels. Use $a=dy$, $b=0,1$,
  $m=d^2y$. Equations (2)–(4) give tolerances, including the thermal
  tail. A positive measured lower bound $M_m^-$ gives
  $B(1)\le(M_m^-)^{-1/(m-1)}$. Neither $Z_\square$ nor $c$ is needed
  for this spin step.
* **[P2-O](orientation.md)** · Independent conjugations leave one
  global reflection. Magnitudes give a reflected convolution. Compact
  bosons distinguish these data even at equal central charges.
* **[P2-M](continuation.md)** · Arbitrarily sparse integral orders
  distinguish thermal lists. General measures and bounded analytic
  interpolation instead need a divergent reciprocal sum.
* **[P2-D](determinants.md)** · For V, the positive determinant acquires
  a zero-free exponential if mass escapes. A complex determinant from
  $a=dk,b=k$ at fixed $d>1$ gives the absolute scale and signed spin
  classes modulo $d$ from zeros with their orders.

No open physical step is used as a proved premise. Background and inherited
conventions are in [S1](../spectrum.md), [R1](../replicas.md),
[G1](../cover.md) and the [dated note, pp. 3–5 and 8](../../2026-12-29/universality.pdf#page=3).
No independent review is claimed.
