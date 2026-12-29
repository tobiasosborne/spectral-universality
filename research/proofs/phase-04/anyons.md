# P4-ANYONS · How can the two neighbouring theorems be used?

**Inputs.** This is a conditional comparison to
[cft-anyons at the pinned revision](../../neighbours.md).
Use [P4-GRAPH](graphs.md) after (41), or
[P6-COLLAR](../phase-06/collar.md) after its marked tests, for a
specific generated vacuum net. For an inclusion use
[P4-HEIGHT](height-mark.md) or [P4-MARK](marked-extension.md).
Use [P4-SECTORS](sectors.md) for oriented sector transport,
[P4-CATEGORY](category.md) for the right-module reconstruction and
[P4-INDEX](index-obstruction.md) for the scalar-modularity restriction.
The external mathematical statements below are **conditional imports**
at commit $6765e25$ under their respective full hypotheses, without
a local review verdict.

**Matching experiment.** To identify a *second* vacuum system with a
local output here, specify the same labels on two total families
$\xi_i^{(a)}$, $a=1,2$, including the two vacua. For every label
$X$ for a bounded operator on both systems require
$$
 \langle\xi_i^{(1)},\xi_j^{(1)}\rangle
  =\langle\xi_i^{(2)},\xi_j^{(2)}\rangle,\qquad
 \langle\xi_i^{(1)},X^{(1)}\xi_j^{(1)}\rangle
  =\langle\xi_i^{(2)},X^{(2)}\xi_j^{(2)}\rangle                 \tag{55}
$$
for all $i,j$. Include generators of every indicated local algebra,
matching their support labels and generation on both sides. Include
translations on a dense parameter subgroup and the neutral projection
when using that marking. Alternatively include positive heats at
one specified nonzero length and dense spatial rotations for the
dynamics, in common vacuum-subtracted units. All mixed moments and
limits must be on the same sequences or common subsequences.

**Output.** Equation (55) is an exact bridge at the level of vacuum
systems with the stated labels. Under the additional hypotheses below:

* the *supplied-net* theorem L94 gives lattice realizations of the
  identified vacuum net with its time and products in L94's sense,
* the *direct* implication PR1 identifies the oriented inclusion with
  the category and its specified relative defects when its enlarged
  comparison passes (55) and the unit projection agrees.

Neither implication proves that any L94 or PR1 sequence supplies the
scalar Belyi input here. Conversely no such lattice hypotheses follow
merely from these reconstructed continuum data.

**⟨1⟩1.** The matching experiment gives a single vacuum unitary, and
its equations are necessary for an equivalence carrying the labels.

**Proof.** The first equality defines the isometry of dense spans
sending each labelled vector to the corresponding one. It is onto
after completion. The second equality intertwines each bounded
operator by testing on those spans. This takes every generated
algebra onto its counterpart. Extend the translations by strong
continuity. Alternatively recover $D$ and its domain by the spectral
logarithm of $e^{-tD}$ with $t>0$. Equal projection entries give
the unitary on the neutral subspaces and (36) then identifies the
inclusion under the hypotheses of P4-HEIGHT. Conversely an equivalence
transporting all labels preserves both equations. A common microscopic
realization giving the two limits of each of these *same* finite
numbers therefore suffices. Agreement of lists of energy levels
without the second equality would not prove it.

**⟨1⟩2.** For the supplied direction the additional inputs are
those of [P4-L94](../../glossary.md#p4-l94) §1.

**Proof.** In particular one needs a nontrivial irreducible chiral
or full conformal vacuum net, the indicated complete rationality,
interval factor, duality, inner continuity, split, strong additivity,
finite two-interval index, local spatial diffeomorphism and rotation
hypotheses and the required dynamics. The full case includes the
specific two-ray covariance and half-sided wedge assumptions referenced
there in L76 §1. To attach the specified category, supply a unitary
braided identification of the relevant DHR category with its centre,
in the stated orientation. The simple-vacuum test here and the
positive heat result supply the corresponding spectral conditions on
the actual vacuum space when already identified. The remaining net
hypotheses must be checked. A single chiral anomalous theory is not
the scalar source of P4-SPIN. A separate compatible chiral input
would be needed for that branch.

Under these conditions L94 applies to the identified net. Its isometry
from the continuum vacuum may be composed with ⟨1⟩1, preserving the
trace-norm heat limit, compressed interval algebras and real evolution
on the physical space. Products in its vacuum conclusion use the
reducing representatives specified there. Its carriers and size
schedule allow growing coefficients, sparse sizes and logarithmic
range in sites. In particular it does not give a predetermined
fixed interaction, a regulator for (10), or charged full-theory
puncture assignments. Its §2 distinguishes the neutral carrier
construction from additional sector identifications.

**⟨1⟩3.** For the direct direction keep the two vacuum spaces and the
common subsequence explicit.

**Proof.** Start separately with [P6-PR1](../../glossary.md#p6-pr1)
§§1–2. The given unitary fusion category, generating site with unit,
one Hermitian word interaction and its common seam convention act
on **all** the central punctures with a common ground subtraction.
The four hypotheses concern joint spectral bounds including survival
of the prescribed generators, local preparation with size before
the small power in (I), the compressed energy modes (II) and the
one-speed propagation (III). Retain the exceptional input for trivial
centre in the spectral test. These are inputs to PR1, which gives
common subsequences. Identify its scaled time $D_n/v$ with the
vacuum-subtracted time here and one spatial turn with $2\pi$.
Equal left and right charges are additional to the general PR1
assertion if scalar sewing is to be identified. No independent choice
of speed on individual punctures is permitted.

Use the actual regular-height vacuum on the enlarged space in (55).
Use (51)–(53) with the common summand comparison to identify the
neutral vacuum projection. The represented neutral word algebra
on the enlarged space and its own vacuum algebra live on different
spaces in general. PR1's duality and vacuum hypotheses in PR8 D1
are exactly of the type used in P4-HEIGHT ⟨1⟩5. Under (55) the
oriented inclusion therefore transfers. If (42)–(43) apply to the
measured scalar theory, P4-INDEX rules out assigning it to the
smaller PR1 vacuum for nontrivial categorical input. The supplied
correspondence must respect this distinction.

**⟨1⟩4.** In this direct comparison the categorical identification
and the scope of the defects transport.

**Proof.** Under the conditional PR1 conclusions, the relevant
localized category is the centre on the specified line or Minkowski
patch. [P4-PR8](../../glossary.md#p4-pr8) D4 identifies the
**multiplicative** field functor of the represented inclusion with
(54) for the central forgetful functor. Use D5's dominance and the
chosen exchange with the first charge on the right. P4-CATEGORY
then returns the original monoidal order. P4-SECTORS carries the
endomorphisms and all the field-space equations by the same comparison.
For [P4-PR9](../../glossary.md#p4-pr9) the one-sided endomorphism
description uses the stated dual-seam assignment. Its exhaustion is
of locally normal cut representations whose restrictions are direct
sums of the specified word sectors, allowing multiplicities in that
restriction. The fusion-category claim concerns finite sums of the
simple seams. There is no identification of every representation
of an arbitrary cut algebra or of the sector category of a separate
chiral factor.

**⟨1⟩QED.** The labelled equivalence in ⟨1⟩1 transports the separate
consequences in ⟨1⟩2–4 when their hypotheses hold. In particular no
existence for every category (PR0 or UR0), no full-sequence limit in
place of a PR1 subsequence and no automatic agreement between two
different microscopic Hamiltonians is being asserted.
