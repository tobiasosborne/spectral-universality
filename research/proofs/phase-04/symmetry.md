# P4-SPAN · Which states can unmarked pieces prepare?

**Inputs.** Use the [P4-SEW](sewing.md) representation of a
[P4-collared](../../glossary.md#p4-collared) datum with *every* allowed
piece and gluing, [P4-PROJECT](projectors.md) for wire approximations
and [P4-ORBIT](orbit.md) ⟨1⟩2 for mixed intertwiners. Formal linear
combinations of actual pieces are permitted in taking spans. No MW
theorem or additional observable algebra. Use complex Hilbert tensor
products and identify the space of Hilbert–Schmidt maps from $A$ to
$B$ with $\bar A\otimes B$ by the conjugate of the source space.

**Output.** The group $G$ of unitary automorphisms preserving every
piece and label is compact Hausdorff in its grade topology. The
closed linear span of pieces at **any fixed exterior signature** is
precisely the $G$-invariant subspace of its Hilbert tensor space.
This yields the geometric invariant-span assertion independently
of the preprint. All finite-dimensional unitary representation types
of $G$ occur as subrepresentations of finite direct sums of finite
tensor words in grades and their duals. For one geometric circle one
may use its own grades in place of the duals. These are intrinsic
global symmetry multiplets. The claim does not identify a group of
specified physical background sources or a DHR category.

**⟨1⟩1.** With $K=\prod_{b,E}U(V_{b,E})$ the product of energy-block
basis groups, $G$ is the simultaneous stabilizer of the entire family
$T=(T_{F,\alpha})$ of finite blocks.

**Proof.** An automorphism intertwines the cylinders, hence is graded.
Conversely preservation of each block gives preservation of the
assembled maps by P4-SEW. Block equalities define a closed subgroup of
the compact product. On each circle space the product topology agrees
with the strong operator topology restricted to the graded unitaries,
by truncating the tail of each tested vector. Any change of sewing
representative conjugates this group and all its actions.

**⟨1⟩2.** On a fixed finite tensor word $W$ of graded ports,
$W^G$ is spanned by the evaluations at $T$ of open wire diagrams
with output signature $W$ (dual ports are read as inputs).

**Proof.** Any such evaluation is invariant. Conversely for $w\in W^G$
define $f(kT)=kw$ on the orbit $KT$ in the product of all finite
block spaces. The definition is unambiguous and continuous since
the compact quotient $K/G$ maps homeomorphically to this orbit.
Continuous vector functions there can be uniformly approximated by
polynomials in finitely many block coordinates and their conjugates.
Indeed the scalar algebra is unital, star-closed and separates points.
For an approximating polynomial $p$ take
$$
      P(x)=\int_K k^{-1} p(kx)\,dk .
$$
Only finitely many colours and coordinates enter, and the result is
an equivariant polynomial on that finite block space, with the same
uniform error bound on the orbit. Polarize its coefficients and use
P4-ORBIT ⟨1⟩2. Every term is an open diagram, including possible
bare wires, internal traces and reflected pieces. Thus their span
contains $w$ in its closure. This is a linear subspace of the finite
space $W$, so it is already closed.

**⟨1⟩3.** Each evaluated open diagram in ⟨1⟩2 belongs to the closed
span of actual pieces of its exterior type, without extra insertions.

**Proof.** Replace every energy projector on internal and exterior
wires by the positive-length cylinder polynomials of P4-PROJECT
⟨1⟩3–4. A projected vertex means the original vertex with those
projectors on all ports. Actual composition therefore produces finite
linear combinations of actual pieces. The approximations converge
in the Hilbert tensor norm. To see this, expand the squared norm
of the difference into reflected closures. On actual pieces the
closures agree with the scalar datum. In the energy basis the polynomial
filters converge to the indicated orthogonal projections in both
Hilbert–Schmidt and trace norm, with bounded operator norms. For
components containing a vertex use (3) of P4-PROJECT on the remaining
closed network, merging serial filters first. For pure closed strings
use the trace-norm convergence. These estimates also apply to the mixed
terms with exact projectors, giving convergence of the squared difference
to zero. Every level of the approximations has exactly the original
external signature, with no free auxiliary end.

**⟨1⟩4.** The full closed span at the given signature is the invariant
space.

**Proof.** All actual pieces are invariant by definition. For an
invariant Hilbert tensor, cut every leg at increasing finite energy
cutoffs. The projections commute with $G$ and converge strongly to
identity. Each resulting finite block is invariant and belongs to
the closed span by ⟨1⟩2–3. Taking the norm limit proves the assertion.
For no incoming legs this is the statement about preparations.
Invariants on a disconnected union are taken **after** tensoring.

**⟨1⟩5.** The grade representation on tensor words detects every
finite-dimensional unitary representation type of $G$.

**Proof.** Products of matrix coefficients of the grades and their
duals form a unital star algebra separating points by ⟨1⟩1, hence
uniformly dense in $C(G)$. Each product is a matrix coefficient
of a tensor word. If some finite-dimensional irreducible unitary
representation were absent, its coefficients would be orthogonal
to this algebra in Haar $L^2$. Indeed averaging a linear map between
inequivalent irreducibles gives an intertwiner, hence zero. A nonzero
continuous coefficient cannot be orthogonal to a uniformly dense
algebra. Decompose a finite representation orthogonally into irreducibles
and take enough direct sums for multiplicities. In the geometric case
[P4-CIRCLE](circle.md) ⟨1⟩3 supplies an antiunitary $J$ on each energy
block which commutes with $G$ by naturality. It identifies the conjugate
representation with the original.

**⟨1⟩QED.** Steps ⟨1⟩1–4 give the compact stabilizer and invariant
span. Step ⟨1⟩5 gives the precise sense of charge completeness.
For example, the available overlaps with **one** additional tensor
of a fixed signature against arbitrary unmarked pieces determine
exactly its invariant projection by ⟨1⟩4. A tensor orthogonal to that
subspace has zero such overlaps. Multi-insertion contractions can still
see its norm and its relative products. Recovering a named coupling
requires keeping the new vertices in the measured table.
