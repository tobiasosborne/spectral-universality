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

P5-PII will study nonlinear recovery and
its residual sign gauge. P5-FIN will test generation by finite analytic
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
