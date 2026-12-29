# Phase I · Microscopic sewing

**Mandate.** Give sufficient, separately testable conditions on a sequence of
finite spin vacua for [T0](../../dag.md#t0) and [T1](../../dag.md#t1).
Distinguish a general implication, a construction, and verification for
an independently specified Hamiltonian. This interface is a request and
a specification. Only registered P1 results supply proof steps.

## Conventions and requests

Use [replica](../../glossary.md#replica), rightmost permutations first,
indexed by bra copies. The three junctions in cyclic order are AB, BC, CA.
Their relative permutations are $\sigma_A^{-1}\sigma_B$,
$\sigma_B^{-1}\sigma_C$, $\sigma_C^{-1}\sigma_A$.
Every experiment fixes $n$ and the word before taking $N\to\infty$.
Cuts use the same local prescription throughout a comparison.
Connected components multiply. Use [circle](../../glossary.md#circle)
with a scalar, oriented, anomaly-controlled Euclidean sewing theory as
additional input whenever surfaces are used.

- **III.** Please specify the orientation of ket and bra hemispheres,
  loop and sublattice markings for skew tori, reference metrics and
  uniformity needed on Belyi covers. Inversion of all gluing permutations
  conjugates the finite scalar. Do not silently identify the two orientations.
- **IV.** Please specify which closed metric amplitudes, normalization of
  the two-sphere, anomalous Weyl factors, and additional boundary or
  decorated operations enter reconstruction. Closed scalars alone have
  no supplied boundary marking.
- **II and VIII.** Specify the moment orders, desired rate and required
  absolute or relative tolerances. No growing replica range is automatic.

## Intended exports

| ID | Input beyond finite spin algebra | Output |
|---|---|---|
| P1-SEW | Local adequacy of cut tensors, vacuum selection and ordinary sewing with a chosen metric convention | Complex renormalized overlap for any fixed triple, error in absolute value and relative error away from zeros |
| P1-LIFT | Compatible local data under unbranched lifts, scalar Weyl law and nonzero base amplitude | Cancellation and quotient of amplitudes in lifted smooth metrics |
| P1-THERM | P1-LIFT on the square and rectangular words, [R1](../replicas.md), [G1](../cover.md), circle trace law | [moments](../../glossary.md#moments) and bounds for finite orders |
| P1-CAL | Local cycle factors, normalization and anomaly data | Conditions for comparing different covers of the same curve and for calibrating from extra experiments |

The task includes testing the hypotheses, counterexamples, short-distance
collisions and construction of non-Gaussian families. Quantitative statements
will retain dependence on local errors, sewing norms and denominators.
No identification of a particular chain follows just from its energy
spectrum. The open baseline rows and the frozen record stay unchanged.

## Live handoff

The accepted convention for this work is the [III marking](../phase-03/INTERFACE.md)
with ket above the ordered real line and the [IV frames](../phase-04/INTERFACE.md)
with scalar curvature in the Weyl law. We keep the projection, local
coordinates and artificial boundary labels until cancellation. For VIII
a finite list will use a common lower bound for the four-sheet denominator.

- [P1-LOCAL](local.md) gives exact junction operators and (3), a normalized
  error bound. Inputs are a single-copy vector and mixed traces at one
  pair of ends at a time. No import. It still needs a continuum identification.

- [P1-FRAME](frame.md) converts a normalized exterior with unit vacuum
  caps to the IV frame using only smooth closed Weyl data and ordinary
  cylindrical sewing. It imports P3-TRIPLE. The cap phase is fixed by
  its positive mixed doubles. The end dimensions follow from changing
  the radii, even at a zero of a closed amplitude.

- [P1-RADIAL](radial.md) proves a sufficient microscopic test for
  P1-LOCAL using gapped blocks at one end. The vacuum direction can
  converge even when the accumulated scalar drifts. A positive diagonal
  entry detects the overall phase. The exponent in (4) requires the
  stated growth rates as separate layer tests.

- [P1-HOLES](holes.md) controls vacuum projection of ordinary collar
  states, including additional regular holes and zero amplitudes,
  under P1-FRAME. It separates a power per cycle from an additive
  normalized error and keeps the exterior norm visible.

- **[P1-SEW](sewing.md)** gives the conditional T0 criterion, equation
  (1), from P1-LOCAL, P1-FRAME, P1-HOLES and P3-TRIPLE. P1-RADIAL
  supplies an optional route to local tests and explicit powers.
  The data required are a one-copy cut tensor and one mixed cyclic
  operator per junction and length. An ordinary continuum boundary
  and interval sewing are extra assumptions. No verification for a
  fixed microscopic interaction is claimed.

- **[P1-CAL](calibrate.md)** gives positive calibrations and bias
  bounds from three inverse-pair sphere values per length. Even under
  complex cycle factors, positive spin contractions force all phases
  to cancel asymptotically on closed words. Lengths 1, 2 and 4 suffice
  for its restricted version. It imports P3-TRIPLE and takes (1)
  there as a hypothesis, supplied by P1-SEW in its positive case.

### Input boundary for Phase IV

[P4-CLOSED](../phase-04/closed.md) needs the same frame and a
continuity test across maps. P1-SEW gives the former and consistency
with the supplied scalar. Smooth continuity still needs a hypothesis
or data test. [P4-EULER](../phase-04/euler.md) describes the
unobservable Euler scale. Set the sphere to one in its equation (1)
and take the known $K$ there to be $G_w$. An independent sphere
normalization is needed to restore another convention.
Closed Hilbert sewing in P1-SEW applies to the specified pieces.
It does not derive [P4-RP](../phase-04/positivity.md) for all
arbitrarily matched fillings from the permutation Gram test alone.
**[P1-RP](positivity.md)** proves the *standard-collar Gram
inequalities* by the following one-way argument. Here 1, 2 and 4
are the allowed **cycle lengths of the three relative permutations**,
including fixed points. The replica order is unbounded across probes.

1. P3-TRIPLE, P3-NET and P3-COLLAR give the gluing, density and
   simultaneous approximation of any finite library with identical
   labelled seams. P1-CAL supplies a positive common calibration if
   needed. Fix real $c$, the P4-frame scalar curvature density with
   no other counterterms, symmetric target coordinates, metric and
   cap profile. Equation (1) of P1-RP defines a geometric multiplier.
   No continuum cap state or Hilbert sewing is imported on this route.
2. Require finite complex calibrated limits at fixed words, sphere
   normalization, agreement on equal oriented sources, conjugation
   and the Cauchy property along all smoothly converging sequences
   of transported metrics in the smooth locus. **P4-CLOSED steps 2–5**
   supply only the implication from those scalar tests to continuous
   extension. Alternatively start with their scalar conclusion and
   agreement on the words. These conditions do not include positivity.
3. **P1-RP steps 2–5** prove positive semidefiniteness on arbitrary
   finite sets of standard fillings. First take $N\to\infty$ at
   the finite list of words for a given approximation. Then take the
   smooth geometric limit. There is no uniform lattice limit over
   degrees, moduli, collar lengths or simultaneous probe lists.
4. **P4-RP steps 1 and 3** carry this newly proved standard test to
   static collars and parallel trace closures. Its definition of the
   tests and these conditional reductions are the only imports from
   P4-RP. [P4-SEW](../phase-04/sewing.md) is a downstream consumer.
   No reconstruction premise is fed back into steps 1–3.

No local observable, defect or extra boundary space is inferred.

## Lift and calibration handoff

- **[P1-LIFT](lifts.md)** gives the dictionary to P3-LIFT, explicit
  normalized quotient errors and exact cancellation on unbranched
  towers. Independent gapped qubit bonds test necessity for all
  ordered nontrivial cycle counts. Imports P1-SEW, P1-FRAME and
  P3-LIFT. Equal local counts do not supply metric conversion.

- **[P1-THERM](thermal.md)** supplies (1)–(2) for II and III at
  every fixed positive order and (3) for VIII. It imports P1-SEW,
  P1-LIFT, P1-RADIAL, P1-CAL, R1, G1 and P3-TORUS. The positive
  heat trace needs the stated flat cylinder sewing. The sign of
  the angular insertion is specified separately. The rotated square
  and moments give $c$ before any higher-genus metric conversion.

- [P1-SHAPE](collisions.md) gives the full chord-distance formula
  for any three cuts, a sharp lower bound for a nonzero collision
  singularity and the rank bound from the shortest arc, including
  the traced arc. Imports P1-FRAME, P1-SEW, P3-TRIPLE and R1.
  Joint collision limits still require the moving error test.

## Finite-spin construction

- [P1-BLOCK](compression.md) uses P1-FRAME, P1-HOLES and the
  interval cutting assumptions of P1-SEW. An annulus estimate plus
  ordinary boundary Weyl covariance and bounded genus-zero exteriors
  gives a simultaneous strip truncation to $O_q(\log^{3/2}(1/\epsilon))$
  qubits per cell with error smaller than any power for fixed $q$.
  No microscopic overlap comparison is an input to this estimate.

- **[P1-GRID](grid.md)** builds one sequence of $N$-qubit states
  from any boundary theory passing the ordinary tests. It imports
  P1-BLOCK, P1-FRAME, P1-HOLES, P1-SHAPE, P3-TRIPLE, P1-LIFT
  and P1-THERM. Equation (1) gives normalized bias
  $N^{-\Delta_*/k_w+o(1)}$ on a common increasing grid, with
  $k_w$ the longest cycle. The construction permits any preassigned
  countable set and almost every literal fixed cut, and arbitrary
  limiting cuts by rounding. It leaves local dynamics open.

## Exclusion and uniformity

- [P1-TEST](witness.md) addresses [P2-H](../phase-02/parents.md)
  and P2-K directly. Already at degree four, anchoring the scales on
  inverse pairs forces the product norm and residual bound (2) in
  that lemma to diverge. P1-SEW excludes this through its bounded
  weak tests at fixed auxiliary stage or its full quantitative
  moving-stage test. A sphere witness alone fails too. The optional
  ultraviolet exponents fail on two inverse pairs. This is a
  size-dependent growing-range example only.
- [P2-T](../phase-02/rows.md) (2) permits the sharper finite bound
  one on every skew ratio in P1-THERM (3), independently of any
  continuum input.

- **[P1-UNIFORM](uniform.md)** uses P2-T, R1 and the fixed-word
  output of P1-THERM to obtain weighted absolute convergence over
  all marked sublattices, counting multiplicities. One rectangular
  bound controls the high-index tail. Relative convergence through
  order $M_N$ requires and, for simple thermal top weight $p$,
  is implied by $M_N|\log(\|\Omega_N\|/p)|\to0$.

## Toward a spin-only continuity criterion

- [P1-REFINE](refine.md) imports P1-LOCAL, P3-TRIPLE, P3-TORUS
  and P3-NET. It compares one open nine-face substitution locally,
  including the numerical Weyl changes and one sphere norm. This
  suffices for arbitrary **fixed** levels of subdivision without
  assuming a continuum assignment or closed comparisons at positive
  genus. It still needs control on planar patches as the mesh shrinks.

- **[P1-PLANE](planar.md)** imports only P1-REFINE and P3-TRIPLE
  as results, with the geometric convention of P1-RP used by
  definition. Local finite tensor calculations on discs, annuli
  and pairs of pants, tightness and convergence of compressed
  entries under smooth changes suffice for all the closed limits
  and Cauchy tests needed by P1-RP. These are sufficient assumptions
  on a growing mesh, stronger than existence of a closed scalar.
  They are distinct from the ordinary boundary theory route.
  A trial $c$, the symmetric target and the local Weyl integrals
  are specified before the tests. No spin-chain proof of the
  open estimates is assumed.

## States and sectors

The microscopic state is a **pure spin vector** in the ordinary
site tensor product. The cut isometries of P1-LOCAL and the
interval spaces of the construction are not a projection onto a
chiral charge. Under the circle hypotheses the trace in P1-THERM
is on the **full bosonic circle Hilbert space of the supplied
sewing assignment**, with all its sectors at their actual
multiplicities. P1-RP instead constructs closed numerical data
for neutral undecorated surfaces, with no prior sector assignment.
“Neutral” here describes the absence of insertions or defect
labels. It does not impose projection of a torus trace to the
vacuum representation of a chiral subnet. In particular there
is no identification with a PR1 neutral word-net vacuum,
a chosen extension or a marked inclusion. A claim about those
states requires extra input specifying their local actions,
sector projections, metric response and trace law.

- [P1-MOVE](move.md) gives a cap formula using disjoint **source**
  discs whose target images may overlap. It extends P1-GRID to
  interval-by-interval words at fixed grid and proves smooth
  coalescence for independently displaced disjoint cycles. It
  imports P1-GRID, P1-BLOCK, P1-FRAME, P1-SHAPE, P3-TRIPLE and
  P3-NET, with continuous smooth closed amplitudes.

- **[P1-SLOTS](slots.md)** strengthens the finite-qubit realization
  to every literal cut, uniformly over positive macroscopic fractions
  bounded away from zero. It uses P1-GRID, P1-MOVE, P1-BLOCK,
  P1-LOCAL, P1-SHAPE, P1-THERM and P1-CAL. Entangled pairs around
  two possible payload locations suppress partial cuts exactly
  as in (2). The additional positive cycle factors are bounded,
  explicit and cancel on lifts. Equation (3) retains the geometric
  modulus, so the grid exponent alone is not claimed on all cuts.

## Bounded-range Hamiltonian construction

- [P1-CLOCK](clock.md) gives a finite library of nearest-neighbour
  projectors with a unique history ground state. The terminal spin
  vector is accurate to $2^{1-b}$ times a clock supported up to
  product factors on the last $b$ sites. The proof also gives
  exponentially many near-zero eigenvalues. No imported result IDs.

- [P1-PROGRAM](program.md) imports P1-CLOCK. A fixed alphabet
  prepares sparse quantum data and a separate product of pairs
  matching a prescribed log slope times $k-1/k$ simultaneously
  at every fixed cycle length $k$, uniformly across macroscopic
  cut positions. The physical arrangement of the program varies.

- **[P1-GROUND](ground.md)** imports P1-BLOCK, P1-GRID, P1-MOVE,
  P1-SLOTS, P1-CLOCK, P1-PROGRAM, P1-SHAPE, P1-CAL, P1-LIFT and
  P1-THERM. Under the ordinary boundary theory hypotheses, the
  calibrated amplitudes at all macroscopic cuts occur in unique
  ground states of bounded-range qubit Hamiltonians, from a finite
  library with site- and size-dependent programs. Raw powers can
  be canonical or independently chosen. Exponentially many
  near-zero levels obstruct identification with that target's
  dynamics. This is distinct from a single translation-invariant
  critical Hamiltonian.
