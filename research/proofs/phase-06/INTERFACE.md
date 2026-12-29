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
