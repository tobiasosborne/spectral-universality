# Phase V · What do singularities determine?

**Mandate.** Find invertible correspondences for specified analytic
probes, their compositions and their changes of normalization. Identify
where a function of a continuous spectral parameter is indispensable.
Keep the [Airy convention](../../glossary.md#edge) and the [circle
convention](../../glossary.md#circle) separate. Only registered, proposed
implications with explicit inputs are available as proof steps.

## Data to keep distinct

* A section requires a line, local frames and transition functions.
  A divisor with multiplicities forgets zero-free factors in those frames.
  Sectorial constants require choices of asymptotic models and branches.
* A marked auxiliary linear system has its own spectral variable, formal
  types, chosen sectors, connection matrices and monodromy. Simultaneous
  basis changes and local centralizers must be specified.
* The sheet permutations of [replica](../../glossary.md#replica) specify
  a cover. Chiral block transport lives on a space of blocks. An unmarked
  positive scalar generally retains less than either representation.
  Identifications require an explicit construction.

## Requests and intended exports

| Phase | Input requested | Output in preparation |
|---|---|---|
| VII | Precise sign and support of the Airy weight, allowed complex counting parameter and cut set, independent laws for higher probes | P5-AIRY recovers the continuous weight and predicts determinants at other cuts from counting divisors. No implication from counting to interacting charged moments |
| IV and VI | Which polarized insertions, positive kernels, local frames and sewing operations are supplied, including accessible branch paths | P5-BLOCK recovers minimal transport from positive analytic data with a specified marking. P5-FUCH targets rank-two Schlesinger data from scalar tau derivatives |
| VIII | Error model for zero sets, traces and derivative data, prior bounds and cutoff | Explicit conditioning of the Airy inverse, losses from analytic continuation and hidden scalar factors |

P5-FIN will test generation by finite analytic
families against continuous scattering inputs. IDs here reserve work
until registered. A generating rule must be fixed independently of the
unknown observable. Neither unrestricted encodings by real numbers nor
an answer supplied as a jump matrix count as finite reconstruction.

## Handoff

Use fixed probes before cutoff removal throughout. No microscopic
identification, pointed CFT realization or independent verdict is assumed.
See the [workflow](../../WORKFLOW.md), [register](../../dag.md),
[A1](../airy.md), [S1](../spectrum.md) and [programme](../../programme.md).
The following conditional arguments are proposed.

* [P5-DIV](divisor.md) fixes the unit and scalar connection ratios.
  [P5-SPARSE](sparse.md) permits infinitely many wrong orders under
  an explicit density and tail test.
* [P5-AIRY](airy-inverse.md) recovers a continuous spectral measure
  from **one** coupling's complex cut divisor, or exact values on an
  accumulating cut set. It uses [P5-AENT](airy-growth.md) for growth,
  [P5-GL](triangular.md) for a moving endpoint, [P5-POS](airy-positive.md)
  for occupation positivity and [P5-TILT](airy-transform.md) for an
  alternative trace inverse with an explicit noise multiplier.
  VII's $a=1-\zeta$ is used only after the fixed-real-cut limit. No
  higher charged observable is inferred. VI may use the all-cut
  criterion $0\le w\le1$ a.e. for the density. VIII's finite queries
  require a separate estimate beyond the whole-line transform bound.

* [P5-POLAR](polar.md) controls interpolation and truncation.
  [P5-PII](painleve-i-ii.md) gives the I and II inverses,
  [P5-PIV](painleve-iv.md) classifies IV including an invisible
  Riccati pair, [P5-LOC](local-tests.md) gives intrinsic range tests
  and [P5-SHARE](pole-overlap.md) controls missing sites.
* [P5-SECTOR](sectors.md) and [P5-LEVELT](levelt.md) fix the spectral
  frame and local resonance flags. [P5-FN](flaschka-newell.md) uses
  these to give the two directions for II at every parameter. Its
  Riccati example loses a whole family if the line is discarded.
  [P5-QUART](quartic.md) identifies the radial quartic fibre including
  that line, with constant $p^2/3-60\sum_{b\ne p}(p-b)^{-4}$.
* For VII's nonlinear waves [P5-CUBIC](cubic.md) uses
  $y''=6y^2+z$. Its spectral potential at a pole $p$ is
  $4\lambda^3+2p\lambda-140\sum_{b\ne p}(p-b)^{-6}$. In Masoero's
  convention $a=-p$. The coordinate calibration and interpretation
  of a measured spike are separate inputs. VIII can use (3)–(4)
  of P5-POLAR with the displayed density and separation hypotheses.
  The sign of the counting coupling in [P7-FLOW](../phase-07/crossover.md)
  is opposite to ours by definition, giving the same determinant.

* [P5-HANKEL](hankel.md) recovers a scalar profile from one divisor
  up to sign. [P5-RH](two-lines.md) identifies the reflected
  continuous jump, and [P5-GAUGE](rational-gauge.md) characterizes
  the common rational-logarithmic changes making both jumps constant.
  [P5-CROSS](crossings.md) counts $m$ simultaneous real crossings
  at a zero of order $m^2$. [P5-HIER](hierarchy.md) recovers the
  full higher Airy polynomial, amplitude squared and Stokes data.
* **For the advisor and VII.** [P5-CONST](gap-constant.md) proposes
  the unit-amplitude higher Airy connection constant including the
  signed factors. It uses [P5-GFUN](gap-phase.md),
  [P5-MATCH](gap-matching.md), [P5-GAPDER](gap-derivatives.md)
  and the ordinary Airy theorem P5-DIK. The log power in the pure
  $n$th member is $-(2n+1)/(24n)$. This conflicts for $n>1$
  with arXiv:1902.05595v2 (1.14) and its endpoint evaluation (4.50).
  [P5-ASYM](hierarchy-tail.md) forces that power from the nonlinear
  equation and just the leading branch, independently of the
  endpoint calculation. No use of the disputed subleading term is
  made. Both arguments require independent review.
