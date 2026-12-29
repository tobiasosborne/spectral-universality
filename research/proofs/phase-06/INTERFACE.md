# Phase VI · Physical realization

**Mandate.** Give existence and obstruction tests on scalar data, reverse
to recognition of a supplied theory. Distinguish an arc state, a local
positive-energy vacuum net, a marked representation or extension and an
interaction with a specified scaling limit. No phase is asked to assume a
realizing theory. Conventions follow [replica](../../glossary.md#replica),
[circle](../../glossary.md#circle) and the [research note](../../2026-12-29/programme.tex).
This is a live handoff. The register gives the standing of each proof.

## Requested types

* **I and III** · Supply raw overlaps $W_n(\sigma_A,\sigma_B,\sigma_C)$,
  in the bra-to-ket convention, separately from any division by local
  factors, or supply normalized oriented surface values with a dictionary
  for reversing each normalization. State which data survive removal of
  a cutoff. Finite tests need the three block dimensions or tail bounds.
* **II and IV** · Supply candidate joint weights $(h,\bar h)$ with finite
  multiplicities, a simple vacuum, heat bounds, and the precise scalar
  observations to match. Distinguish closed values from polarized values
  with boundary states and insertions. Indicate the support, adjoint,
  normalization and time convention on any proposed generators.
  IV asks about identification. VI asks whether a completion exists.
* **V** · Supply values of a specified scalar map on each probe, with
  real structure, branch, continuation domain, normalization and
  convergence bounds. Poles alone omit zero-free factors. Auxiliary Stokes
  matrices do not label physical charges without another map.
* **VII** · Specify a transformation on the observations, its domain,
  support and adjoint actions, and whether scalar positivity or positivity
  for arbitrary spectator insertions is required. A transformation of
  traces has no implicit action on local operators.

## Outputs sought

| Reserved ID | Scalar test and intended target |
|---|---|
| P6-ARC | Positivity and finite-index relations for the full replica table, a pure tensor realization and counterexamples to weaker conditions |
| P6-NET | Existence of a local positive-energy vacuum net by completing finite systems of scalar constraints, with an obstruction on failure |
| P6-MARK | Extra polarized tests for oriented inclusions and sectors, including arbitrary unitary fusion data |
| P6-MIC | Fixed interaction versus unrelated realizations at each size, including a test for a common scaling limit |

These are requests and targets until a proof appears. Each limit fixes the
observation before cutoff removal unless a stronger quantifier is given.
The [neighbouring programme](../../neighbours.md) supplies context. L94
starts with a net, PR1 is conditional, PR0 and UR0 are open. Realizing a
particular table, or testing all finite truncations for a specified class,
does not establish feasibility for every category.

## Current results and outstanding interfaces

* [P6-ARC](arc.md) gives a proposed exact raw-table test. The only external
  estimate is finite bosonic de Finetti. For each arc of dimension $d$
  one extra alternating average at $d+1$ suffices. Pointwise limits can
  escape all vector states. The proof does not identify a local interaction.
* **IV and V** · In the absence of the full closed sewing axioms, send
  mixed words of compactly localized bounded insertions, their reflected
  adjoints and independent positive cylinder lengths. Use
  $\exp[-t(L_0+\bar L_0)]$, $t>0$, after removing the Casimir factor.
  We need products on the same Hilbert space, with $t\downarrow0$ limits
  tested from positive times, and the space rotation convention
  $\exp[i\theta(L_0-\bar L_0)]$. Supply continuation paths for any
  nontrivial local system. Pure closed values will have a separate
  extension test. No value of a metric amplitude is interpreted as a
  matrix element without specifying the gluing map.

* [P6-SEP](separable.md) removes finite block bounds. The alternating tests
  are replaced by vanishing binomial tails for the single-cycle entries
  of **two** arcs. The finite approximants have error at most $2n\eta$,
  with $\eta$ a sum of two spectral tails. The conclusion concerns
  separable tensor products and raw scalars. No positivity assertion
  about a ratio of overlaps is implied.
* **VII** · For a vector realization transfer all three leg labels by
  specified isometries. These intertwine the permutation actions. Preserve
  distinguished vectors, charges, time generators and local actions
  separately if present. For nets the intended stronger map will act on
  polarized words with spectator insertions. Equality of scalar traces
  is insufficient for this map.

* [P6-CONE](cone.md) tests vanishing on the entire spacelike time interval
  by two Gaussian multipliers on spectral coefficients. It includes a
  finite frequency error bound and needs both the even and odd parts.
  The input is a finite complex spectral measure for each ordered pair
  and pair of external states. It may also be continuous.

* [P6-NET](net.md) gives exact necessary and sufficient scalar tests for
  an irreducible generated cylinder net with a locally cyclic vacuum.
  It imports P6-CONE and uses the joint weights and shifts of P2-trace.
  **IV, V and VII** · The needed observations are two- and three-insertion
  vacuum coefficients with grade resolution on each intervening collar.
  Include arbitrarily small supports and the prescribed adjoints and
  rotations. The local generators are contractions. With coincident
  coefficients the constructed intertwiner preserves support, charge
  tags if acted on by the labels, all translated products and the given
  time scale. Conformal covariance and sector exhaustion are additional.

* [P6-EXT](completion.md) supplies a simultaneous completion test for any
  countable list of coefficients, collar values and polynomial queries.
  Fix a preparation profile for a finite obstruction on failure. Otherwise
  use the branch criterion in ⟨1⟩5. **VIII** · For each inverse Gram
  block one needs the determinant floor, the bandwidth error (6) and
  the two earlier-time heat bounds of ⟨1⟩2. There is no uniform precision
  conclusion without such input.

## Interface with IV after the collared construction

The following are typed comparisons with **proposed** implications,
not imports into P6-ARC, P6-SEP, P6-NET or P6-EXT.

| Input | What it would supply | Extra test in VI |
|---|---|---|
| [P4-EULER](../phase-04/euler.md), equation (1) | Sphere-normalized oriented values after a common cycle model and a known change of metric | Raw Gram positivity precedes calibration. Undo all entrywise factors for P6-ARC, and supply the absolute Euler scale for unnormalized caps. |
| [P4-CLOSED](../phase-04/closed.md) and [P4-RP](../phase-04/positivity.md) | Smooth finite continuous scalar with positive matrices for all simultaneous cuts and their disjoint lists | No assumption that the fixed-replica Gram test supplies these matrices. Positive time and twists in (5) of P6-EXT must have marked insertions and one common time scale. |
| [P4-SEW](../phase-04/sewing.md) | A Hilbert space per circle, trace-class collared tensors, energies and all contractions up to simultaneous graded change of bases | Check a simple vacuum, signed spatial rotations, bounded removal of collars on a labelled local family, grade preparation and P6-CONE with spectators. A one-circle operator has no intrinsic interval tag from this construction alone. |

Conversely, cylinder data passing P6-NET supply strong real-time dynamics,
ordinary mixed products and Hilbert positivity, without assigning a
partition function to every higher-genus metric. For a common realization
test the **same** graded matrix entries and all closed contractions,
including the changes of frame. An extension result for labelled
collared data will use these as explicit hypotheses.

## Microscopic constraints

* [P6-FIVE](five.md) deduces an independent-pair decomposition from six
  separated marginal products on five pure blocks. It addresses
  infinite-dimensional supports with finite entropies and uses the
  faithful equality theorem for strong subadditivity after a reversible
  linear regularization. It has no premise about a field theory.

* [P6-GAP](gap.md) gives an obstruction for I and VIII. On bounded
  finite-range spin rings with a unique, uniformly gapped ground line,
  every limiting table has the pair form (10). All fixed rectangular
  ratios tend to one. With uniqueness and a nontrivial limiting purity,
  the unscaled gaps must tend to zero. The same ratio obstruction holds
  for a five-block entropy bound plus (9). The convergence is qualitative.
* **I and IV** · A common-seam Gram limit supplies positivity on its
  tested labels. For the joint test VI additionally needs all mixed
  trace closures for each vertex tagged by $K_x$, with independent
  positive collars $s,t$ on its two sides, and signed grade projections
  with a simple vacuum. The intended vertex is
  $T_x(s,t)=e^{-s H}X_x e^{-t H}$ where $\|X_x\|\le1$. The tests will
  decide this assertion from closed numbers. The scalar extension and
  continuity hypotheses remain separate. No density of local preparers
  or propagation law follows from positivity on the common seam.

## Joint handoff for I, IV, V and VII

[P6-COLLAR](collar.md) uses the **conditional** outputs of P4-SEW on
the enlarged mixed table and P4-CIRCLE on its neutral restriction.
It imports P6-NET and P6-CONE. There is no loop back to the neutral
arguments. Fixed positive collars on both sides are enough if they
can be shortened cofinally with all mixed matchings. The trace-power
test (13) checks boundedness after the vacuum factor is removed.
Equations (14) supply independent signed grades on each intervening leg.

* **I** · [P1-RP](../phase-01/positivity.md) would supply the neutral
  Gram condition given its calibration and smooth limits. For marks
  need joint trace pairings, collar compatibility, contraction bounds,
  local preparation and spectator exchange. Even the full marked Gram
  test can fail to ensure spacelike exchange, as the final example shows.
* **IV** · Once (12)–(14) and test 4 pass, there is one representation of
  both the sewing maps and the generated net, with exactly the same
  cap and time. No claim is made for removing a point field as a bounded
  operator.
* **V and VII** · Equation (16) gives the analytic exchange domain.
  Request one common germ on the disk of radius the base separation,
  in the scalar normalization there, with both restrictions. Moving
  between frames or transferring a probe must preserve the mixed
  spectators as well as adjoints and the two real branches.

## Arbitrary unitary fusion input

[P6-PATH](paths.md) fixes the regular path spin at a site. Each spin
carries both endpoint heights and a multiplicity index. The adjacent
labels must agree before and after the bra permutation. Formula (19)
is the exact spin density of any arc in the neutral embedding (17).
Its scaled version intertwines the full left action (23). These are
finite identities. The pinned annulus and closed-path texts supply
conventions only.

* [P6-SPIN](spin.md) realizes any fixed endpoint-preserving regular
  height interaction in an ordinary spin ring by one fixed mismatch
  penalty. It proves exact ground preservation, a per-defect gap,
  the same-size heat estimate (24) and equality of compressed local
  unit balls. Its sole import is P6-PATH. This is the closed regular
  path space, with its own energy subtraction. It does not impose
  the joint puncture tests of PR1.

* [P6-CUT](cut.md) takes a neutral path sequence with a norm limit
  made of three independent pairs, or the state input to P6-GAP.
  The left spectator actions of P6-PATH survive on the limiting supports
  as **unitary** maps. Inserting the intermediate pair gives (25), with
  the full tensor coherence. No limiting local dynamics is assumed.

* [P6-FIBER](fiber.md) uses (25) to build a unitary fiber functor.
  The proof factors a unitary with one output algebra independent of
  the opposite input and checks the tensorator, including associativity.
  By P6-SPIN, P6-GAP and P6-CUT this excludes a unique uniformly
  gapped neutral ground on the **whole closed height ring** whenever
  the category lacks a fiber functor. The physical gap is unscaled.
  This is compatible with PR0 and does not resolve its critical estimates.

* **[P6-GAPPED](pair-model.md)** closes the converse of P6-FIBER.
  For every unitary fusion category there is a finite coherence test.
  It is equivalent to existence of a unique uniformly gapped neutral
  ground model on closed heights and constructs a fixed, commuting,
  range-two word interaction on success. A twisted pointed category
  shows why testing only integer dimensions would fail. This result
  settles a **gapped** question. It supplies neither the critical gap
  scale and joint punctures of PR0 nor the chiral net of UR0.

* [P6-SECT](sectors.md) passes a simple joint unit ground and its gap
  on all central punctures to the regular path reading and **each**
  spin reading through a unitary fiber functor. It uses P6-PATH and
  the dimension argument of P6-GAPPED. The comparison of bends and
  the unit multiplicity are proved at finite size. The reverse gap
  implication is not assumed.

* [P6-ALIGN](align.md) proves that the four limiting arc supports can
  use one common fiber functor on the three internal joins. It strengthens
  the two-arc factorization by a faithful slice argument, without
  imposing a monodromy condition at the remaining seam. Inputs are
  P6-PATH, P6-FIVE, P6-CUT and P6-FIBER.

* [P6-NORMAL](normal.md) identifies the spin reading of the same
  limiting state, for the functor chosen by P6-ALIGN. The four arc
  embeddings act independently. The limiting tensor in (34) contains
  a fixed four-site factor dictated by the category and four ancillary
  pairs. This uses the inverse recouplings of P6-CUT and P6-PATH, the
  tensor law of P6-FIBER and the special site of P6-GAPPED.

* **[P6-JOINTGAP](joint.md)** uses the four-block form P6-NORMAL in
  the two readings of P6-SECT. For **every nontrivial** unitary fusion
  category, if the unit ground is simple and lowest on all central
  punctures, the unscaled joint gap tends to zero. No heat hypothesis.
  Under the five-block compactness and clustering input there is the
  inverse-length estimate (35a). In particular uniform gap on the
  regular heights alone forces a low **nonunit** puncture. No lower
  bound at conformal scale is claimed.

**Full and neutral roles.** The word action in P6-PATH is a marked
subalgebra of the closed height algebra. Its unit representation is on
the neutral subspace (17). P6-COLLAR acts on the entire supplied sewing
circle. Applying it to a modular-invariant scalar does not identify that
circle with a PR1 neutral word vacuum. The height theory is one candidate
for a full circle, still requiring a common realization. Any restriction
must specify its generating labels and take their cyclic vacuum subspace.
Phase IV owns the separate conditional index obstruction.

## Countable tests for chiral data

[P6-SCALAR](scalar.md) reduces bounded products, strong limits, generated
von Neumann algebras and commutant equalities to a branch of finite
scalar tests. Formula (38) tests a universal linear bound without
choosing in advance a complete commutant. This is inference from
finite feasibility at a common discrete profile. It does not give a
finite termination guarantee over all profiles.

* [P6-CHIRAL](chiral.md) is a scalar branch criterion for a chiral
  conformal net. Positive integral rotation grades, projective continuity
  on a countable dense group, compact tags and cyclicity construct the
  net, including local diffeomorphism implementers and split. It allows
  infinite multiplicities when the heat assumption is omitted. Strong
  additivity has a separate one-triple test. It uses P6-SCALAR and
  Morinelli–Tanimoto–Weiner. No DHR category is prescribed by these
  vacuum conditions alone.

* [P6-INDEX](index.md) gives the two-interval index ceiling by
  equations (40a), including a spatial realization of the conjugate
  homomorphism. It uses P6-CHIRAL and P6-SCALAR with the cited
  conjugate-index and KLM theorems. Charged labels that saturate the
  ceiling leave no hidden irreducible sector.

* [P6-MARK](marked.md) turns the center of **any** input category into
  a scalar existence test, using P6-CHIRAL, P6-INDEX and P6-SCALAR.
  Equations (41)–(44) use local transporter unitaries, fusion bases
  and a chosen direction of exchange. Full faithfulness is derived by
  closing the double braiding in ⟨1⟩3. Sector completeness then follows
  by index saturation. The quantified branch is not known to exist for
  every category. This distinction keeps UR0 open.

* [P6-QTEST](qtest.md) gives the finite inverse test for a chiral
  irreducible finite-index local extension on a P6-MARK branch or a
  supplied completely rational chiral base. In (46a) one must multiply
  the physically orthonormal coefficients of P4-CHANNEL (46) by
  $\sqrt{d_xd_y/d_z}$ before testing the standard dagger Frobenius
  equations in categorical isometry bases. Step ⟨1⟩5 proves the
  algebraic marking stays isomorphic. The ordered inclusion recovers
  its index and the extension's two-interval index.

* [P6-ORIENT](orientation.md) compares the chiral center target and
  the irreducible holomorphic extension target in the stated separable
  class. The right adjoint of the central forgetful functor produces
  the special dagger Frobenius multiplication and the physical ordered
  coefficients (50a). The minus right-module tensor order agrees with
  IV. This uses P6-MARK, P6-QTEST and the indicated published category
  and index results. It does not import unproved directions from
  cft-anyons or identify a full modular trace with a chiral character.
