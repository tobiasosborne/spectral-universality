# P4-MW · Exactly which theory would the preprint reconstruct?

**Inputs.** Take [P4-CLOSED](closed.md) with its compatibility tests and
the positive cases of [P4-RP](positivity.md). Import **as a hypothesis**
[McNamara and Wang, v1, 1 July 2026](https://arxiv.org/abs/2607.01322v1)
(MW), Theorem 1.1 in its stated category. This is a source audit and a
conditional application. No validation of the proof of that preprint is
presupposed. Locators below give PDF page numbers, two higher than the
printed numbers from §1 onward.

**Output.** On the oriented Riemannian source specified below the numbers
give one isomorphism class of unitary nondegenerate symmetric monoidal
bordism functors. Equivalence means unitaries $U_B$ on every object,
natural for all bordisms and source isomorphisms, with
$U_\varnothing=1$, $U_{B\sqcup D}=U_B\otimes U_D$ under the monoidal
identifications and compatible with the conjugations. The Hilbert
spaces on disjoint circles are completed Hilbert tensor products. The
closed span of states made by the admitted fillings is the simultaneous
invariant subspace for the maximal source-preserving symmetry. This is
a separate assertion from identification of the entire functor.

**⟨1⟩1.** The appropriate source keeps the metric and orientation on
every compact surface. Cuts carry cooriented static ambient germs.

**Proof.** Orientations and metrics are local and glue under the germ
identifications of [MW §3.1, pp. 16–20](https://arxiv.org/pdf/2607.01322v1#page=16).
Their smooth topology on a fixed compact manifold is separable. Use
the oriented Riemannian unitary structure of §3.2, in particular
(3.17)–(3.22), pp. 24–27. Reflection in static time fixes the cut
pointwise and exchanges its sides, and conjugation reverses the ambient
orientation. The resulting full-turn twist is trivial. Lapse functions
are allowed as in P4-RP. Include positive-length cylinders, with no
assumption of a geometric cylinder of length zero. The only required
sources here are metric and orientation. Neither a projection to the
replica sphere nor a choice of internal charge is kept.

**⟨1⟩2.** All five scalar axioms hold on this source under the inputs.

**Proof.** For [MW §4.1, pp. 30–33](https://arxiv.org/pdf/2607.01322v1#page=30),
use P4-CLOSED ⟨1⟩4–5 for (4.1)–(4.4) **in the numbering of the axioms**,
namely finiteness and isometry invariance, conjugation, the unital disjoint
product, and continuity in the chosen source topology. No convergence
on the boundary of moduli is demanded. Axiom 4.5, equation (4.4), is
exactly test 1 of P4-RP. It includes complex cross terms and circles
in disconnected unions. Positivity on only one chosen transfer or on
single doubles would leave this step unjustified.

**⟨1⟩3.** MW gives the claimed functor and equivalence in the stated
normalization.

**Proof.** Apply [Theorem 1.1(a,b), PDF p. 7](https://arxiv.org/pdf/2607.01322v1#page=7)
to ⟨1⟩1–2. In [Definition 4.6 and (4.5)–(4.11), pp. 33–35](https://arxiv.org/pdf/2607.01322v1#page=33)
the target permits super Hilbert spaces, but the bosonic case lands in
ordinary Hilbert spaces. Positive cylinders converge strongly to identity
as their length decreases to zero. This condition excludes enlarging a
nonempty boundary by infinite-energy states killed by every genuine
bordism. Evolution maps are bounded, compose and respect adjoints, and
the conjugate space carries the antiunitary identification. The proof
route in the paper goes via Proposition C.2 and Theorems 9.2–9.5,
PDF pp. 78–81. Equation (9.12) gives the coherent rather than separately
chosen basis changes. Theorem 1.1 takes the closed numbers in a fixed
scheme. The discussion of stacking in §10.1, in particular (10.9)–(10.11),
concerns a category and does not identify two scalar functors with
different sphere numbers. Compare [P4-EULER](euler.md) ⟨1⟩5.

**⟨1⟩4.** The claimed preparable subspace follows also for disconnected
objects.

**Proof.** Use MW Theorem 1.1(c), (9.13), and
[Theorem 9.7, (9.19), p. 83](https://arxiv.org/pdf/2607.01322v1#page=83).
The maximal group is compact Hausdorff. Invariants are taken after tensor
product. For example, an invariant pairing can couple a nontrivial
representation and its dual although neither factor has an invariant
vector. Thus just completing the scalar Gram spaces of individual
fillings and tensoring those completions need not give the required
functor. Knowing the isomorphism class does not canonically select an
isomorphism, a basis in a charge multiplet or a named subgroup.

**⟨1⟩QED.** The source and five hypotheses verified in ⟨1⟩1–2 permit
exactly the outputs of ⟨1⟩3–4. This uses all fixed-word limits before
evaluating each smooth metric. There is no growing-degree estimate.

## Boundaries of this application

* **Continuity.** The paragraph after MW (4.12) explicitly separates
  source continuity from the strong zero-length limit in Definition
  4.6. For the dense-sample inference it is essential to retain a
  continuity input or test even if a different abstract reconstruction
  proof could weaken this requirement.
* **CFT.** The passage from p. 7 to p. 8 invokes state–operator
  correspondence. Definition 4.6 alone does not stipulate a simple
  vacuum of the required energy, Virasoro fields, a normalized local
  state–field map with convergent domains, or a Lorentzian theory of
  smeared operators. Footnote 5 excludes the gravitationally anomalous
  scalar problem. Infinite closed traces also fail the input test.
* **Local algebras.** The spatial locality discussion on p. 19 explicitly
  restricts the cut under consideration. Tensoring across disjoint
  spatial components supplies no algebra for an interval of a circle.
  The symmetry sectors in ⟨1⟩4 do not by themselves identify the
  localized transportable sectors of a local observable net.
* **Extra sources.** Enlarging the bordism category changes both the
  required closed table and its positivity tests. The examples on
  p. 7 and restrictions of §3.2.1 matter for background fields,
  tangential structures, defects and fermionic insertions. In particular
  the theorem on the small source cannot be applied to an unknown
  response to a background gauge field. The bare scalar supplies
  neither that response nor a distinguished inclusion.
