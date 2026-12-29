# P7-CALC · Which physical operations have a functorial continuation?

**Standing.** Proposed conditional construction. The objects retain
markings, norms and scalar frames. The morphisms below include changes
of experimental protocol and limits. A different question about
physical channels between realizations is treated separately. The
calculus does not postulate an auxiliary ODE for every experiment.

## Types and inputs

**Inputs.** Fix an alphabet of oriented boundary types $b$, their
duals, a collection of allowed labels and support relations, and
parameter charts with the following data.

* A chart is a connected complex manifold with a marked real open
  slice of maximal totally real dimension, a base germ, specified
  paths for continuation and a reflection to its conjugate chart.
  One may use products. A change of chart carries paths, starting
  germs and real slices to the prescribed ones. A nontrivial line
  on the chart has specified frames, transitions and evaluation or
  multiplication maps where used. A common refinement of the charts
  and path lifts is part of every comparison. The real slices are
  real analytic in this construction.
* A realization gives one separable Hilbert space $\mathcal H_b$ for
  each type and the conjugate dual convention on reversed ports.
  A list of input and output ports carries a completed projective
  tensor product of input duals and output spaces, denoted by
  $V_{\partial}$, with the scalar line as an additional factor.
  The empty list has space $\mathbb C$ in a frame. A **probe** is a
  family of actual real-slice tensors of that type. Supply holomorphic
  continuation from its germ in the specified charts in projective
  norm, or a meromorphic one after multiplication by a specified local
  scalar denominator. The denominators must give consistent meromorphic
  germs on overlaps. Identically zero tensors are allowed. The
  admissible realizations and domain of each input are fixed before
  considering a proposed operation.
* Keep all lifts to intermediate surfaces, sheet, seam, local coordinate,
  orientation, fusion multiplicity, defect and endpoint labels used by
  later protocols. Changes of frame include any prescribed vacuum, Weyl,
  Euler or local cycle factors. Supply frame isomorphisms for every
  sum and every contraction. Hypotheses about the realization of
  particular inputs by closed experiments are specified below.
  A permitted gauge is one simultaneous unitary per type, its dual
  at reversed ports, and an isomorphism of framed lines preserving
  the prescribed calibrations. Transport every marked map and vector
  with the same gauge. A gauge can be required to preserve additional
  named symmetries.

**Source.** Work in the following category of protocols, with a fixed
class of realizations. An object is a finite ordered list of typed probe
slots with charts, admissible joint inputs, and any scale variables.
An arrow from a list to another list is a finite tuple of recipes
producing admissible real-slice outputs on **every** declared input.
The generators are as follows.

1. Select, repeat or omit a slot. Pull back parameters along a specified
   map of charts. Reflect a slot with reversed ports and adjoint on
   the real slice.
2. Form a finite tensor product, permute ports, contract ordered
   opposing pairs by the Hilbert pairing, apply a specified bounded
   map on one port or contract against a marked tensor. Include
   reflected copies. An operation on several ports must itself be
   bounded on the relevant projective spaces or be given as a tensor
   with the required ports. A bare wire means routing identities.
   Do not close a bare identity loop on an infinite space.
3. Form finite linear combinations in a common frame with known
   scalar coefficients. Allow division by a supplied scalar germ
   which is not identically zero, retaining all singularities or
   making an explicit restriction of the domain. All coefficients
   and fixed tensors have the required continuation and bounds.
4. Take a certified scale coefficient as specified in ⟨1⟩3. This
   includes a scaling limit, parameter zoom and a matched crossover
   with a fixed residual parameter. Each step retains the order of
   limits. An arrow has to supply its convergence hypotheses on
   the input class.

Use tuple substitution for composition, with fresh copies of each
repeated slot, transported frames, and the indicated common path
domain. Requiring arrows to be total on their stated input class
avoids a partial composition rule. For smaller domains use a new
object with restricted inputs. Identities select the slots unchanged.
Concatenation of independent lists and parallel recipes is the monoidal
product. Use the same type gauges on all factors. The operational
quotient identifies two parallel recipes if their difference has
zero pairing with all admissible tests on every input, including mixed
tests across the two recipes. For this quotient assume **separation**:
the allowed tests separate the open tensors in their common frame.
It suffices to be able to close the difference against its own reflected
copy, using all three polarized terms and their conjugates.

**Target.** Assign to each list the simultaneous classes of its
normalized analytic tensor data. A datum consists of the continued
tensor germs on the marked paths, their frame transitions and
coefficient models at any specified ends. For scalar outputs record
the divisor and the calibrated unit or equivalent normalized germ.
At a zero record the additive germ, before any division. A target
arrow is a gauge-equivariant transformation of these data, compatible
with restriction and carrying path continuations of inputs to the
continuations of the outputs, on the indicated domains. It may
use the indicated limit quantifiers. Equal arrows agree as maps
on **jointly framed** data, tested also with spectator slots. This
last convention rules out identifying two outputs by an arbitrary
new gauge after each separate experiment. Tensor products concatenate
data with common gauges. The target need not consist only of maps
generated by protocols.

**Output.** Evaluation defines a faithful symmetric monoidal functor
on the operational quotient, intertwining reflection and all declared
limits. It includes the following inference from closed inputs, conditional
on the stated peer hypotheses.

* [P3-LIFT](../phase-03/lifts.md) and
  [P3-COLLAR](../phase-03/collar.md) supply marked geometry. Assume their
  fixed-word physical normalization where used, compatible smooth limits,
  and that one has the full closed data of
  [P4-SEW](../phase-04/sewing.md), including reflection, repetitions,
  and trace closures, in [P4-frame](../../glossary.md#p4-frame).
  For the circle and normalized chart insertions assume the hypotheses
  of [P4-CIRCLE](../phase-04/circle.md) and
  [P4-FIELD](../phase-04/fields.md). For local bounded marks on that
  same circle impose the extra joint table and tests of
  [P6-COLLAR](../phase-06/collar.md). These are proposed implications,
  used conditionally.
* From these closed inputs one can transfer **new diagrams** built
  from recovered pieces, with complex collar lengths and twists in
  the tube of ⟨1⟩5, positive collars at self-gluings and transported
  marked insertions. Beyond the tube require existence of continuation
  on the named paths. For scalar input supplied only by divisors one
  may use [P5-DIV](../phase-05/divisor.md) under its explicit growth
  and calibration assumptions. No physical sewing, normalization or
  sectors are inferred merely from the names of the labels.

## Proof

**⟨1⟩1.** Every fixed matching defines a continuous multilinear map,
of norm at most one for unit pairings and isometric line maps.

**Proof.** On elementary tensors bound each contracted evaluation by
the product of the two vector norms. For a finite sum of elementary
tensors at every vertex, expand and bound by the product of the sums
of products of norms. Take the infima over decompositions, which
define $\|\cdot\|_\pi$, and pass to completion. The same proof gives
a factor of each operator or line norm used in the network, including
a contraction between ports of the same tensor. It justifies doing
the contractions in any order by density. The canonical map from
a finite projective product of Hilbert spaces to the Hilbert tensor
product is injective here: simultaneous finite coordinate projections
converge strongly on the projective product by finite-sum approximation,
and a tensor with every projected coefficient zero must vanish.
Consequently a reflected squared Hilbert norm is separating when
available. No trace of an uncollared infinite identity was used.

**⟨1⟩2.** Substitution gives the stated analytic transformation before
taking limits.

**Proof.** The maps of ⟨1⟩1 preserve holomorphy by locally convergent
power series and bounded multilinearity. On a reflected chart use
$T^\sharp(z)=T(\bar z)^*$ in reflected coordinates, which is again
holomorphic. Composition of paths gives composition of continuation
by uniqueness. Work in a common frame and clear scalar denominators
locally for meromorphic recipes. A pullback lying entirely in a pole
locus requires a separate regularized input, since even meromorphic
pullback need not exist there. Gauge actions cancel on internal
ports and act on external ones by the stated tensor action. Coherence
of line maps for substitution is required as part of the frame data.

**⟨1⟩3.** A scale operation is functorial under a norm certificate.

**Proof.** A parameter zoom is a family of the marked pullbacks,
possibly into moving charts, followed by specified identifications
of all spaces, lines and paths on each compact target subchart.
Include any prescribed scalar counterterm in the pullback. To extract
a coefficient require a nonzero scale $r_\epsilon$ and a known
sum $B_\epsilon$ of earlier terms, possibly zero. Require a common
local denominator after which
$$
 \frac{T_\epsilon-B_\epsilon}{r_\epsilon}
       \longrightarrow T_*
 \tag{1}
$$
locally uniformly in projective norm, in each frame on every
specified path chart. For meromorphic data, the convergence here
is of the cleared tensors, with a nontrivial limiting denominator
and the indicated quotient as output. The target must include
all scales or sequences needed to justify (1), not just an
uncalibrated leading germ. A sufficient certificate is the Cauchy
condition in those norms. Completeness and Cauchy's formula give a
holomorphic limit of the numerators and derivatives, unique from its
real slice. Overlap identities pass to the limit with the transported
frames. On paths with asymptotic ends require the same estimate in
the declared weighted supremum norm after removing the end models,
if taking the end value is part of the operation.

For a matching $\mathcal C$ with $p$ occurrences and bounded
pairing cost $B$, the substitution estimate is
$$
 \|\mathcal C(T)-\mathcal C(S)\|_\pi
 \le B\sum_{j=1}^p\|T_j-S_j\|_\pi
 \prod_{l<j}\|T_l\|_\pi\prod_{l>j}\|S_l\|_\pi .
 \tag{2}
$$
It follows by replacing one occurrence at a time. Thus finite
products of expansions with a common bounded leading order and
remainders $o(r_\epsilon)$ have the expected expansion down to that
scale, retaining all products of listed terms of size at least that
order, or just retaining their full finite product. For unbounded
factors use the actual budget (2) divided by $|r_\epsilon|$.
A scalar reciprocal requires corresponding control of the two
denominators by the difference-of-reciprocals formula. These bounds
apply to $r_\epsilon=\exp(-A/\epsilon)$ as well as powers. Nested
limits compose by substitution in the stated order. A diagonal path
requires its own uniform bound on that path.

**⟨1⟩4.** This evaluation descends to a faithful symmetric monoidal
functor on the stated quotient.

**Proof.** Equality under the separating tests forces equality of the
actual open real tensors in each common gauge. It is therefore a
congruence for every substitution including (1). Holomorphic germs
agree by uniqueness on the real slice, proved in real-analytic
coordinates by successive one-variable uniqueness after applying
continuous linear functionals. Meromorphic germs follow by clearing
denominators. Conversely equality in the target implies equality
of all real restrictions and hence of all tested pairings. When
a comparison is made modulo simultaneous gauges, spectators may
include the original marked input and the two mixed closures.
This prevents using unrelated identifications on the outputs.
Composition and units follow from ⟨1⟩1–3, and disjoint concatenation
and exchange of independent lists are carried to their corresponding
products and permutations. Reflection is sent to $\sharp$. This
claim concerns faithfulness on realizable, jointly tested inputs.
No fullness for arbitrary analytic transformations is claimed.

**⟨1⟩5.** The stated closed data supply actual objects and predictive
operations.

> **⟨2⟩1.** The geometry and metric weights give the input scalars,
> under their physical hypotheses.
>
> **Proof.** P3-LIFT ⟨1⟩1–4 retains the intermediate projection,
> maps the labelled seams and supplies the unramified factor law
> with its deck multiplicities. In particular along a tower of
> degrees $m,l$ the normalized ratio is the upper ratio times the
> lower ratio to power $l$ whenever both ratios exist. This follows
> by cancelling the common intermediate amplitude. At a zero use
> the product identities of undivided sections. For the simultaneous
> closed experiments of a finite library use P3-COLLAR on all of
> its matchings, first applying the fixed-word microscopic limits
> and then smooth continuity. Only at this latter step may the
> approximation refine. Neither geometry result supplies the
> physical law for decorated probes.
>
> **⟨2⟩2.** One set of graded tensors suffices for all mixed operations.
>
> **Proof.** P4-SEW ⟨1⟩1–6 gives the tensors, their common unitary
> ambiguity and summable entries using shortened collars. Absolute
> entry summability implies projective summability by using unit
> coordinate tensors. P4-FIELD (9) fixes the cap, coordinates and
> insertion factors for each finite-energy label. P6-COLLAR (12)–(15)
> gives bounded local insertions on the same representation with their
> independent support and exchange hypotheses. A bounded operator
> on a single port acts boundedly on $\|\cdot\|_\pi$. In particular
> changing a boundary vector or inserting an allowed bounded
> boundary operator gives a new computable probe. Compatibility on
> legs used by both neutral and marked experiments is essential.
>
> **⟨2⟩3.** There is an explicit analytic tube for the complex
> cylinder parameters.
>
> **Proof.** Remove the known vacuum shift of P4-CIRCLE and write
> $D\ge|S|$ for the nonnegative energy and signed spin. The collar
> $e^{-tD+i\theta S}$ has summable entries locally uniformly for
> $\Re t>|\Im\theta|$, because its absolute diagonal entries are
> bounded by $e^{-(\Re t-|\Im\theta|)D}$. The same holds for
> derivatives on compact subtubes by a small loss in heat time.
> If a marked map is only bounded, sandwich it between positive
> collars as in P6-COLLAR. Sum the products of heat traces times its
> norm to bound the entry sum. These estimates give the needed
> analytic data on every finite product of these tubes by ⟨1⟩1.
> P5-DIV ⟨1⟩1–5 applies to any scalar in its line and growth class
> when the prescribed calibration is available.
>
> **⟨2⟩QED.** The real closed reconstruction fixes all future
> compositions of the recovered pieces and their continuations
> by ⟨2⟩1–3. New choices of marks must be supplied or defined from
> the recovered ones. They are not inferred from arbitrary unmarked
> closed data.

**⟨1⟩QED.** Steps ⟨1⟩1–4 construct the functor and establish the
precise quotient. Step ⟨1⟩5 gives the conditional application.

## Obstructions to extending the domain

* Weak matrix convergence does not license a trace closure. The projections
  onto successive basis vectors converge weakly to zero but have trace
  one. Hilbert–Schmidt convergence alone fails too for the projections
  onto the first $N$ coordinates divided by $N$.
* Divisors alone fail even for $g$ and $e^z g$. In a sum against a
  fixed reference their zeros need not match. Multiplying an input by
  $1+c e^{-1/\epsilon}$ is invisible at every power of $\epsilon$ and
  changes an exponential coefficient. Both obstructions concern the
  omitted calibration or accuracy.
* The orders of limits for $x/(x+y)$ as $x,y\downarrow0$ disagree.
  A combined crossover keeps the ratio marked. Fixed-cut convergence
  separately at all positive $y$ supplies no limit on a moving ray.
* Testing only a closed trace gives equal values for two rank-one
  projectors related by a rotation. Inserting a fixed rank-one
  spectator distinguishes them. If tests do not separate, the
  protocol must descend through every indistinguishable pair for
  the proposed quotient. Otherwise substitution is not defined.
