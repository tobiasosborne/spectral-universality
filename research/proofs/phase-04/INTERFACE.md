# Phase IV · From three cuts to a theory

**Mandate.** Give conditional, typed versions of [U1](../../dag.md#u1)
and [M1](../../dag.md#m1). Separate uniqueness among theories, construction
from numbers, local observables and the identification of extra operations.
Use the [workflow](../../WORKFLOW.md). This is a handoff, not a proof.
Until registered, P4 IDs below are targets only.

## Requested inputs

* **I.** At every fixed oriented [replica](../../glossary.md#replica) word
  and one fixed positive arc triple, first take the common size limit.
  Supply complex values after cycle, vacuum and conical metric factors,
  with additive control at zeros. For a connected genus $g$ curve $X$ use
  $Z(X,h_X)/Z(S^2,h_0)^{1-g}$, with positive reference sphere value,
  equivalently set $Z(S^2,h_0)=1$ by an Euler counterterm. Use the round
  unit sphere, flat unit-area torus and curvature $-1$ hyperbolic metrics
  (Gaussian curvature), or provide the conversion. With scalar curvature
  $R_h$ take
  $Z(e^{2u}h)=Z(h)\exp\{(c/24\pi)\int(|du|_h^2+R_h u)\,dA_h\}$
  on closed smooth surfaces, $c_L=c_R=c$. Exclude other metric factors
  or specify them. A cap of a different shape need not have norm one.
* **III.** The ket lies above the oriented line as in your interface.
  Give a dense family of **oriented unpointed** source curves in every
  genus, with the above frames and consistent values for different maps.
  Equivalently approximate the closed surfaces obtained by gluing any
  finite list of parametrized collared pieces with independent positive
  cylinder lengths and twists. No distinguished projection, puncture or
  surviving seam is needed for neutral scalar sewing. Take moduli limits
  inside the smooth locus, then any neck limits. No uniformity in $n$.
* **II.** The [circle](../../glossary.md#circle) convention with signed
  twist $e^{i\theta(h-\bar h)}$, finite joint multiplicities and heat
  traces. An absolute oriented flat trace suffices for the inverse step.
* **VI.** For construction distinguish closed reflection positivity for
  arbitrary simultaneous cuts and their finite linear combinations from
  positivity for fixed replica permutations. Specify continuity, boundary
  object types and what field or local-net axioms are independently met.
* **For markings.** Preserve the types, orientation and positions of
  defects, junctions and local generators. Request complex mixed closed
  contractions with their adjoints, including coherent sums for phase
  recovery, or vacuum moments of all mixed words in bounded local
  generators with interval, neutral versus enlarged, and time labels.
  Relative normalizations must survive gluing. A squared modulus of
  each separate experiment does not supply these data.

## Offered outputs

| Target | Output and boundary |
|---|---|
| P4-CLOSED | Smooth oriented closed scalars in the chosen Euler and Weyl convention, plus explicit ambiguities |
| P4-SEW | Degeneration coefficients, compact orbit separation and reconstruction of collared tensors, up to simultaneous graded unitary equivalence |
| P4-FIELD | Products, correlators and dimensionless dynamics under stated field hypotheses. Local nets and intrinsic sector equivalence require a specified local realization |
| P4-MW | Audit of the preprint and exact domain for a functorial construction. No automatic supply of background fields |
| P4-MARK | Obstructions and sufficient extra measurements for typed defects and an oriented inclusion. Transfer to categorical results only under their further inputs |

**VI–VIII.** Expect tests on closed contractions, finite sets of graded
invariants, the action of unitary basis changes, and reconstruction under
transport of all markings. Uniqueness up to that action does not select
an intertwiner, an error rate or a microscopic Hamiltonian. I and III
are upstream requests. There is no dependency on an open result as fact.

## Live handoff

[P4-CLOSED](closed.md) gives the scalar extension test and fixes the
order of limits. It uses [P3-relative](../../glossary.md#p3-relative)
and the geometric background SV and BR. A continuous scalar alone fails
to imply reflection positivity even at the one-state torus trace. The
next input is the full family of Gram matrices of fillings with matching
static germs, including disconnected seams.

[P4-EULER](euler.md) supplies I, III and VIII with an explicit calibration
using only spheres of degree at most the largest cycle length, conditional
on equation (1) there. It imports P3-TRIPLE. Even complex nonzero local
factors need no sign choice. An independent sphere normalization is needed
for the absolute Euler scale. The full smooth metric conversion remains
an input.

[P4-RP](positivity.md) reduces closed reflection positivity to countably
many matrices with standard collars and any number of boundary circles.
Each entry uses P4-CLOSED. For I, VI and VIII a compatible family of
finite Gram limits as in step ⟨1⟩4 suffices. Entrywise positivity or
unrelated renormalizations do not give this test.

[P4-MW](mcnamara-wang.md) is a scoped implication from P4-CLOSED,
P4-RP and the v1 theorem as an explicit external hypothesis. It records
the unitary equivalence, the weaker span of prepared states and the gap
to local algebras. An independent construction below will avoid this
external hypothesis.

[P4-HEAT](heat.md) starts the independent construction. With no
preassigned spectrum, reflection on permuted cylinder unions forces
a unique discrete heat measure with positive integer weights. No MW
import. For VI a negative signed cycle polynomial in ⟨1⟩5 is a finite
obstruction. This alone does not ensure the vacuum or spin convention.

[P4-PROJECT](projectors.md) imports P4-HEAT. Its abstract input is the
closed trace pairing of all parallel pieces, with ordinary bosonic
gluing, finite values and positive collars. P4-RP supplies the positivity
for the geometric case. For VIII see (3) for approximate filters and
(4)–(5) for absolute tails including self-gluing, after exhibiting one
shortening per leg. For VII use the indicated ordered inputs and outputs.
The coloured dimensions are $d_E$ until rotations are resolved.

[P4-ORBIT](orbit.md) gives VI–VIII a realization and uniqueness criterion
for complete coloured contractions. Inputs are dimensions, disjoint
multiplicativity, conjugation and all open-diagram reflection matrices,
including bare wires. No preassigned tensor realization. General vertex
and colour sets are allowed. The output is one simultaneous unitary orbit,
with no rate or canonical basis.

[P4-SEW](sewing.md) imports P4-HEAT, P4-PROJECT and P4-ORBIT. It
constructs one nondegenerate Hilbert sewing representation of the
collared data, with all labelled contractions and simultaneous unitary
equivalence, independently of MW. Equation (6) controls entries and
therefore trace norms. It applies also to *supplied* extra bosonic
boundary types and vertices when their complete mixed table satisfies
the same tests.

[P4-CIRCLE](circle.md) applies P4-CLOSED, P4-RP and P4-SEW to oriented
metrics. For II and VI the trace modulus is $(\theta+it)/(2\pi)$,
the rotation $e^{i\theta S}$, $D=H+c/12$, the chosen unit cap state
$\Omega$ and $J$ the antiunitary preserving $D,S$. The bilinear pairing
for VII is $\langle Jv,w\rangle$. Simplicity remains a scalar test.
VI owns P6-COLLAR and P6-NET, including bounded removal of collars on
marked local contractions, grade preparation and spectator causality.
IV supplies identification and transport after those tests.

[P4-FIELD](fields.md) constructs, from P4-CIRCLE, the normalized
geometric state insertions at every finite energy in any genus.
Equation (9) is the map from a collared tensor to an amplitude.
For V and VII it supplies complex polarized insertions in chosen
holomorphic chart germs, metric factors and an adjoint, at separated
points. It does not choose a holomorphic block decomposition or
background gauge sources.

**Spin application.** [P4-SPIN](spin-sewing.md) imports P1-CAL,
P1-RP, P3-COLLAR, P4-SEW, P4-CIRCLE and P4-FIELD. It only needs
lengths $1,2,4$ at arbitrary fixed degree. See (10) for the numerical
hypotheses. Smooth compatibility is independent. P1-RP supplies the
positive trace pairings on all finite matchings, including cylinders,
and geometry supplies collar shortening. There is no separate Hilbert
or heat-trace input, nor any use of P4-SPIN upstream.

[P4-OPE](products.md) imports P4-FIELD, P4-CIRCLE and P4-SEW.
Equations (11)–(14) give the full geometric products on finite-energy
states, their normalized sphere coefficients, and absolute tails in
any separated chart. A cutoff $M$ costs at most
$(\rho/R)^M\|b_\rho\|\|L_R\|_{\rm HS}$ at that seam. The two norms
are reflected amplitudes. Keep basis changes simultaneous over all
states, pieces and legs. The undamped answer lives in a product of
energy spaces.

[P4-MOBIUS](mobius.md) derives the global modes and $D\ge|S|$
from P4-OPE, P4-FIELD and P4-CIRCLE with no positive-energy assumption.
For VI use grades $(\delta,s)$, $H=D-c/12$, with $g_0=1$ tested by
the large-time formula after QED. No localized bounded contraction
or spectator exchange test is inferred.

[P4-CHARGE](coefficient.md) applies P4-SPIN, P3-TORUS, P3-LIFT,
P4-CIRCLE, P4-MOBIUS and P2-R. Equation (20) fixes the only possible
trial $c$ and tests vacuum simplicity from raw square lifts. This
removes $c$ as independent information while retaining all consistency
and continuity requirements. The Euler scale remains invisible.

[P4-JET](jets.md) obtains finite-jet dependence, the positive modes
in the actual product basis and their adjoints from P4-MOBIUS, P4-OPE
and P4-FIELD. Every grade cutoff $M$ needs only an integer jet order
$N>M$. No independent analytic chart hypothesis. Mixed brackets at
large indices require the sewing anomaly calculation.

[P4-ANNULUS](annulus.md) evaluates the two-sided coordinate-deformation
multiplier directly from four smooth sphere amplitudes in P4-frame.
It has no spectral or sewing imports. The normalization is equation
(23), with a trivial factor at $n=1$.

[P4-VIR](virasoro.md) uses P4-CIRCLE, P4-FIELD, P4-OPE, P4-MOBIUS,
P4-JET and P4-ANNULUS. It derives both full Virasoro algebras with
$c_L=c_R=c$ on the algebraic core, in the same basis as the product
tensors. In particular II can use P2-V without assuming an additional
unrelated action. Equation (28) exhibits the central multiplier and
its domain.

[P4-WARD](ward.md) connects the chart generators with all field
products, including negative modes by the bilinear inversion rule.
See (29)–(32). Separated amplitudes are real analytic in translation
charts. V may complexify locally in the two independent coordinates.
A choice of block subspace is extra.

[P4-STRESS](stress.md) identifies both stress states and their modes
by (33), using P4-VIR, P4-WARD, P4-OPE, P4-MOBIUS and P4-CIRCLE.
The statement is on the core and with enclosing radial damping. It
does not by itself assign smeared bounded generators to arcs.

[P4-SPAN](symmetry.md) uses P4-SEW, P4-PROJECT and P4-ORBIT
(and P4-CIRCLE for conjugate grades). The intrinsic compact stabilizer
is recovered, and actual unmarked pieces span exactly its simultaneous
invariants. One additional insertion against unmarked pieces sees
only its invariant projection. These symmetry types must be kept
distinct from localized sectors of a specified net.

[P4-PROJECTION](projection.md) gives a small M1 repair for a known
enlarged net with vacuum-preserving local conditional expectations
and a common cyclic neutral subspace. The squared projection norms
(35), including coherent pairs, identify one projection on the **enlarged**
vacuum space and hence the oriented inclusion by (36). Tests (37)
characterize its image. The neutral vacuum space alone has no such
extra information.

[P4-SMEAR](smearing.md) derives the polynomial output bound (35a)
for each fixed finite input from a reflected sphere correlator. It
constructs closable spacetime-smeared fields on the core with the
adjoint (35b). These are determined by unmarked sewing. No claim
of bounded point insertions or generation of a local net from weak
commutation alone.

[P4-WEAK](weak-locality.md) derives spacelike exchange as forms for
all core spectators and proves local density of smeared vacuum columns.
The common holomorphic germ in (39) is obtained from the exponential
chart in the **logarithmic** variable up to the angular distance.
This is the unbounded-field statement. VI's marked bounded version
remains P6-COLLAR.

[P4-GRAPH](graphs.md) gives an unmarked, intrinsic strong-locality
test (41) for the minimal net generated by the specified closed smeared
fields. It uses P4-SMEAR, P4-WEAK, P4-MOBIUS and the averaging step
of P6-NET. This route does not use P6-COLLAR. Passing (41) is separate
from the weak exchange proof. For a larger net or a different choice
of domains the generation and affiliation claims need separate input.

[P4-SECTORS](sectors.md) transports the representation category,
localization, arrows and exchange on a fixed oriented patch. Its
local inputs can come from P4-GRAPH or P6-COLLAR. P4-PROJECTION gives
a corresponding relative defect statement when the inclusion is marked.
The endomorphism description and exhaustion of any given puncture list
are separate hypotheses.

**Index obstruction for VI and the neighbouring programme.**
[P4-INDEX](index-obstruction.md) applies P4-CIRCLE and P4-MOBIUS.
For a rational comparison satisfying the separate chiral heat
asymptotics and index identity (42)–(43), the modular-invariant
full circle has two-interval index one. It cannot then be PR1's
nontrivial neutral word vacuum. An enlarged circle and a separately
measured restriction may be consistent. Formula (44) also gives an
obstruction without a chiral decomposition if both vacuum traces
are claimed scalar modular.

**Trial selection.** [P4-SELECT](selection.md) additionally imports
P1-REFINE and P1-PLANE. At a fixed trial coefficient their open tests
supply the scalar compatibility needed by P1-RP. Only downstream does
P4-CHARGE force the trial to equal (20). One may screen with raw
sequential limits first, then test the candidate. Their existence,
the Weyl scheme, and all open estimates remain explicit. Replacing
positive divisors preserves closed limits by sphere comparisons, with
no assertion about stability of an open factorization gauge.

[P4-CHANNEL](channels.md) gives the finite categorical measurement
scheme when a neutral fusion category of localized endomorphisms is
identified. Equations (45)–(48) require spanning charged lists,
two-field Gram data and the complex ordered trivalent contractions
with the neutral arrow. They determine the algebra object in the
same orientation as PR8 §4. P4-ORBIT handles the basis-free option.

**M1 extension theorem.** [P4-MARK](marked-extension.md) uses
P4-CHANNEL on the specified generated extension class. Finite trivalent
measurements determine adjoints, all mixed neutral words, the local
inclusion (49), and connected time if it implements the given neutral
action and geometry. The relative symmetry group has order at most
$\sum_x(\dim\mathcal F(x))^2$. No abstract extension existence is
assumed for arbitrary numerical inputs.

[P4-DEFECT](defects.md) recovers a specified enlarged family including
line and junction operations by P4-SEW on **joint** closed matchings.
Relations have the norm test (50). A named loop dimension and even a
background phase can vary invisibly on the unmarked theory. Coherent
cross terms and orientation are required to use norm measurements.

[P4-BLIND](blind.md) gives categorical no-go examples. In the same
braided double of $S_3$ equal-dimensional algebra marks yield six
invertible versus three representation types of modules. A second
example fixes even the equivariant graded object and changes a
rephasing-invariant product. These are categorical statements with
their respective equivalences, not existence of particular spin nets.

[P4-HEIGHT](height-mark.md) implements the P4-PROJECTION mark on the
closed path carrier of P6-PATH. The unit summand is a coherent
projection across heights, not a histogram of the incoming height.
Equation (53) checks for loss in a limit of projected Gram entries.
Haag duality on the smaller vacuum gives the required expectation
under the stated common comparison.

[P4-CATEGORY](category.md) applies P4-CHANNEL to the measured algebra.
A dominant central functor with the unit and product identification
(54) gives the original tensor order on right modules with the minus
convention. This condition is stronger than matching multiplicities.

[P4-ANYONS](anyons.md) gives the two pinned bridge contracts.
Equation (55) compares total families and marked operator matrices
on common subsequences. Keep L94's supplied-net hypotheses separate
from PR1's fixed-interaction joint tests. The direct application also
requires the enlarged vacuum, the unit projection, the D4 product
identification and the restricted class of seams in PR9.

[P4-NECK](necks.md) supplies a purely geometric bound for the
specific two near-tangent families used in the operator estimates.
By doubling and an explicit logarithmic chart, cylinder lengths
and conversion exponents cost at most $C/\sqrt\epsilon$. No scalar
estimate near arbitrary degenerations is assumed.

**Energy improvement.** [P4-WINDOW](energy.md) uses P4-NECK and
the geometric sewing results. The window bound (57a) is uniform
over all input and output vectors of energy at most $M$, with
exponent equal to the homogeneous field dimension. Equations
(60)–(61) expose the geometric constants and repeated squaring.
For VI the field exponent is at most linear at dimensions at most
one. General finite fields have polynomial growth.
