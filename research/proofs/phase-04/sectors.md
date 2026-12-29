# P4-SECTORS · Which sector data follow from a recovered local net?

**Inputs.** Fix an oriented line or Minkowski patch with its directed
bounded region family, exterior relation and chosen side for exchange.
For two local vacuum nets suppose a unitary $U$ takes every labelled
local algebra onto its counterpart, carries the vacuum and intertwines
the given translations. Write $\mathfrak A$ for the norm closure of the
union of local algebras on the patch. This hypothesis can be supplied by
[P4-GRAPH](graphs.md) for its minimal net when (41) holds, or by
[P6-COLLAR](../phase-06/collar.md) with its additional marked tests.
Use the same patch and the same orientation in either case.

For precision, take the following intrinsic data of such a net.

* Locally normal representations on Hilbert spaces, with bounded
  intertwiners. The DHR selection condition considered here asks for
  equivalence to the vacuum on the exterior algebra of *each* chosen
  localization region, implemented there by a unitary to the vacuum space.
* In the endomorphism description use locally normal unital
  endomorphisms of $\mathfrak A$ equal to identity on a region's exterior,
  transportable by unitaries of $\mathfrak A$ to every such region.
  Use arrows $T\in\mathfrak A$ satisfying $T\rho(a)=\sigma(a)T$.
  Require the usual endomorphism description and transporter braiding
  to be valid when interpreting this as the braided category of all
  selected sectors. For instance one needs appropriate duality and
  localization hypotheses. They are **not** inferred from trace-class
  heat. For complete rationality consequences on a line see
  [P4-KLM](../../glossary.md#p4-klm) under that paper's assumptions.
* For defects relative to a represented inclusion
  $\pi:\mathfrak A\to\mathfrak B$ also specify the oriented cut, side,
  admissible one-sided endomorphisms and permitted restrictions to
  $\mathfrak A$. Assume a matching unitary on the enlarged space
  intertwining the inclusion as well. A sufficient way of determining
  that inclusion is [P4-PROJECTION](projection.md).

**Output.** The local unitary determines equivalences of the indicated
representation categories and of the transportable endomorphism
categories with their fusion, adjoints, intertwiners, conjugates and
statistics. It preserves the braiding wherever defined by the fixed
exchange rule. The same holds for the indicated relative defect class
under the enlarged hypothesis, with the fixed one-sided tensor order.
A covariant implementation, if part of the representation data,
transports with it. These are intrinsic category conclusions up to
equivalence, not a labeling by a microscopic puncture set.

**⟨1⟩1.** Conjugation by $U$ gives an isometric star isomorphism
$\alpha:\mathfrak A\to\mathfrak A'$ preserving every regional and
exterior algebra and locally normal in both directions.

**Proof.** This is true on each represented von Neumann algebra by
unitarity. Take unions, generated exterior algebras and norm closures.
Its inverse is conjugation by $U^*$. Translation covariance follows
from the intertwining.

**⟨1⟩2.** A representation $\eta$ is sent to $\eta\alpha^{-1}$
on the same carrier, with unchanged bounded intertwiners.

**Proof.** Local normality follows from ⟨1⟩1. An exterior equivalence
$V$ to the first vacuum becomes $UV$ to the second. Covariance
implementers still implement the transported action on this carrier.
Restriction, sums, unitary equivalence and irreducibility are preserved
in both directions.

**⟨1⟩3.** In the endomorphism category the operation is
$\rho\mapsto\alpha\rho\alpha^{-1}$ and $T\mapsto\alpha(T)$.

**Proof.** The localization equations and transport unitaries conjugate
by ⟨1⟩1. Composition is strictly preserved. For arrows
$T:\rho\to\rho'$ and $V:\sigma\to\sigma'$ the tensor
$T\rho(V)=\rho'(V)T$ goes to the same formula on the images.
Identities, adjoints, products, operator norms and all conjugate
equations are preserved, also by the inverse. In particular the
infimum of the products of norms of solutions of the conjugate
equations, the intrinsic statistical dimension when finite, is
unchanged. Select transporters $u,v$ moving $\rho,\sigma$ to the
chosen ordered disjoint pair, so the transported endomorphisms
commute. The exchange arrow $(v\times u)^*(u\times v)$, with $\times$
the indicated arrow tensor, has exactly the same expression on the
other side. If the convention is independent of choices on the first
net it is so on the second. Reflection of the spatial order would
exchange the two choices of braiding.

**⟨1⟩4.** For the relative version, let $\gamma$ be the enlarged
isomorphism with $\gamma\pi=\pi'\alpha$. Then the same operations
transport the stated sectors and one-sided defects.

**Proof.** For any representation $\chi$ of $\mathfrak B$ the restriction
of $\chi\gamma^{-1}$ along $\pi'$ is $\chi\pi\alpha^{-1}$. Thus the
allowed decompositions into neutral representations correspond by
⟨1⟩2. The condition of being identical sufficiently far to a specified
side is preserved by ⟨1⟩1 for the enlarged net. Where half-line normality
is required, the spatial isomorphism extends to the von Neumann
algebras generated on the same half-lines. Products by composition
and their arrows are transported as in ⟨1⟩3. The relative condition
does not exhaust representations with arbitrary other restrictions.

**⟨1⟩5.** The comparison applies simultaneously to the sewing and
to either indicated local construction.

**Proof.** In P4-GRAPH the finite-energy intertwiner sends every
smeared field graph onto the one with the transported state at the
same support, hence sends every generated algebra onto its counterpart.
For the marked family, P6-COLLAR ⟨1⟩4 gives this conclusion for the
removed bounded generators with all support labels. P4-PROJECTION
⟨1⟩4 identifies the smaller subspace and inclusion whenever its mark
is present. No separate identification per region or per charge is
being chosen.

**⟨1⟩QED.** Steps ⟨1⟩1–5 prove the transported conclusions. Computing
all such endomorphisms effectively, implementing a prescribed microscopic
charge and proving finiteness of the category are different requirements.
The compact stabilizer in [P4-SPAN](symmetry.md) consists of vacuum
symmetries. Its representations are not identified here with transportable
local charges.
