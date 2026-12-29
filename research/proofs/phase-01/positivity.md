# P1-RP · Do normalized spin experiments force full reflection positivity?

[Register](../../dag.md#p1-rp) · Proposed, independent of continuum Hilbert sewing

**Inputs.** At one fixed positive arc triple take [replica](../../glossary.md#replica)
for finite spin unit vectors on a common sequence of sizes. Use
[P3-TRIPLE](../phase-03/triples.md) and **only words with lengths in
$\{1,2,4\}$**, of arbitrary fixed degree. Supply the following scalar
input.

* Fix a real $c$, the law [P4-frame](../../glossary.md#p4-frame) and
  the reflection-symmetric target coordinates and smooth metrics of
  [P1-FRAME](frame.md). We use its **geometric formula as a definition**.
  No cap state, interval CFT, circle spectrum, continuum Gram property
  or Hilbert sewing assertion from that result is assumed. For a word
  with cover $f:X\to S^2$ and any compatible smooth metric $h$, set
  $$
  G(w;h)=\exp\left(L_h(u)-\tfrac12\sum_i k_{\ell_i}
                           -n(a_1-\tfrac32 k_1)\right),
  \qquad e^{2u}h=h'_w .                                          \tag{1}
  $$
  Here $h'_w$ uses the common cylindrical base cut off by identical
  radial caps on equivalent root discs. $k_\ell$ is the Weyl
  integral for the cap double over the round sphere and $a_1$
  that for the one-sheet capped surface. All are real. Use the same
  base, charts, radii and cap profile throughout the measurements.
* At every size choose positive $t_{p,k,N}$, common at the same
  ordered junction and cycle length, with $t_{p,1,N}=1$.
  One may take precisely the six inverse-pair calibrations of
  [P1-CAL](calibrate.md), positive at every size by its step 1.
  The theorem also works with any such positive choice.
* In the reference smooth frames $h_X$ of P4-frame require **finite
  complex limits** for the measured numbers
  $$
   Q_N(w;h_X)=
     \frac{W_N(w)}
       {G(w;h_X)\prod_i t_{p(i),\ell_i,N}} .                       \tag{2}
  $$
  Require the sphere, equal-source, conjugation and smooth Cauchy
  compatibility tests of [P4-CLOSED](../phase-04/closed.md) on this
  dense family, transporting by the closed Weyl law. Equivalently
  supply a continuous isometry-invariant scalar in that scheme
  agreeing with the limits and with the other output properties of
  P4-CLOSED. Disconnected words multiply. These are assumptions on
  **closed numbers**. In the first formulation no candidate theory
  is given. No rate or common degree bound is needed.

**Output.** The limits extend to a scalar $\mathcal Z$ with **all**
the Gram tests of [P4-RP](../phase-04/positivity.md), including finite
lists of disconnected fillings with any number of parametrized static
circles. The neutral smooth collared diagrams satisfy
[P4-collared](../../glossary.md#p4-collared), the input to the Phase IV
construction. More precisely, any fixed finite list of standard
pieces, closed matchings and their adjoints admits approximations
by finite spin tensors in the same spaces per port type, with
normalizations at the level of individual pieces. The closed numbers
converge first at each fixed word in $N$, then in the geometric
approximation. No limit of the individual open tensors is asserted.

**⟨1⟩1.** The calibrated limit extends uniquely to the indicated
continuous scalar and (2) also converges to $\mathcal Z(X,h)$
with $h_X$ replaced throughout (2) by any fixed smooth conformal
metric $h$.

**Proof.** [P3-NET](../phase-03/net.md) steps 4–6 give density with
precisely the allowed lengths. Apply P4-CLOSED steps 2–5. The Weyl
cocycle gives $G(w;e^{2v}h)=e^{-L_h(v)}G(w;h)$, the correct inverse
change. The definition of $G$ is multiplicative by addition of
degree, vertex counts and integrals. The same holds for the $t$'s
and for the finite spin contraction by P3-TRIPLE step 3. Include
the empty diagram as value one. Reflection-symmetric data conjugate
$W_N$ under reflection and preserve its positive divisor.

**⟨1⟩2.** Fix any finite library of oriented compact standard-collared
pieces. For each stage of [P3-COLLAR](../phase-03/collar.md) and
each $N$ there are finite tensors $V_{i,N}$, one per piece, whose
contraction on **any** of the specified closed matchings is exactly
the raw $W_N(w)$ of the glued word.

> **⟨2⟩1.** One can cut the closed replica network into these pieces
> along whole legs of fixed types.
>
> **Proof.** P3-COLLAR steps 4–6 give a common real graph on every
> like-labelled seam, with fixed order, arc colours and adjacent
> hemispheres on each side. Each face interior in a piece lies over
> a whole hemisphere. Use $\psi_N$ on ket faces and its complex
> conjugate on bra faces. Contract paired internal arc labels, leaving
> unpaired labels in seam order. At a vertex there is no extra
> spin summation. The microscopic region is the arc between cuts,
> with each site index assigned to just one arc.
>
> **⟨2⟩2.** The unpaired labels have a common tensor product Hilbert
> space for every output of a given parametrized type, its dual for
> the matching inputs, and reflection gives the adjoint tensor.
>
> **Proof.** For each output seam edge use the corresponding arc
> space or its conjugate according to the adjacent hemisphere. The
> opposite edge has the opposite choice, hence the canonical pairing.
> Order the factors by the common parameter and the ports by their
> labels. Reflection conjugates every face and interchanges output
> with input. Internal contractions commute with this operation.
>
> **⟨2⟩QED.** On plugging these tensors together every edge is paired
> once. This is precisely the scalar in the replica definition.
> The degrees may vary between different mixed doubles. Only their
> boundary spaces must agree.

**⟨1⟩3.** For the approximating glued metric $h$ the divisor in (2)
is the product of **positive real factors on pieces**, the same for
the reflected piece. This holds simultaneously on the finite list of
matchings.

> **⟨2⟩1.** Assign half a unit of degree per face and one local
> factor per interior vertex, half per vertex on a seam.
>
> **Proof.** Each closed degree counts pairs of faces. Each seam
> vertex is shared by two occurrences, possibly two ports of one
> piece. Its junction $p$ and full local index $\ell$ are fixed by
> the common analytic seam model in P3-COLLAR. Use positive square
> roots for the half weights. These rules split both the product
> of $t$'s and the terms involving $k_\ell$ and $a_1$ in (1).
>
> **⟨2⟩2.** The integral in (1) is a sum of contributions depending
> only on the indicated metric piece, its map and its ports.
>
> **Proof.** For sufficiently small target discs this follows directly.
> Interior cap discs miss all seams and cap discs centred on a seam
> lie inside the common collar, in identical marked power charts.
> This choice is simultaneous on the fixed finite list, by shrinking
> around the finitely many vertex germs. The radial cap is independent
> of the root choice. Outside the cap discs the metric is pulled
> back from the target. Thus $h'_w$ restricted to a piece is fixed
> by that piece, as is $h$ by P3-COLLAR. Reflection preserves the
> real densities. Integrate $|du|^2+R_hu$ separately on each side.
> The closed integrand is smooth across the seam. There are no
> boundary curvature terms in this decomposition.
>
> **⟨2⟩3.** The conclusion for small discs implies it for the original
> divisor at the measurement radii.
>
> **Proof.** Keep the cylindrical metric down to the smaller radii
> $R'_p$. With $a=\ell^{-1}\log(R_p/R'_p)$, the cap density in
> $s=\log|\xi|$ changes from $q(s)$ to $q(s+a)$, as in the
> geometry of P1-FRAME. After the angular integral the change of
> closed exponent is $c/12$ times
> $$
> \int_{-\infty}^0\big[(q'(s+a))^2-q'(s)^2\big]\,ds
>       -2[q'(s)(q(s+a)-q(s))]_{-\infty}^0=-a+2a .
> $$
> This follows by integration by parts using curvature density
> $-2q''$. Hence the ratio of the two $G$'s (smaller over original)
> is $\prod_i(R'_{p(i)}/R_{p(i)})^{x_{\ell_i}}$ after subtracting
> the one-sheet terms. Split this positive vertex product by step 1.
> This argument is purely geometric, including when a scalar vanishes.
>
> **⟨2⟩QED.** The product of contributions from steps 1–3 gives the
> exact divisor. In particular it is unnecessary to find a common
> uniformizing metric by enlarging one side of a filling at a time.
> The conversion uses the metrics obtained by gluing the approximants.

**⟨1⟩4.** For a finite list of fillings of the same standard boundary
the matrix of calibrated mixed doubles is positive semidefinite at
every stage and size.

**Proof.** Write $d_{i,N}>0$ for the factor from step 3. By step 2
the entries are
$\langle V_{i,N}/d_{i,N},V_{j,N}/d_{j,N}\rangle$.
No entry is divided by a norm of a filling. The statement includes
zero vectors. More generally the rescaled tensors reproduce all
the indicated closed matchings exactly at this stage. They need
not implement a common continuum semigroup at finite $N$.

**⟨1⟩5.** The target Gram matrices and arbitrary closed matching values are
limits of those finite contractions.

**Proof.** At fixed stage use step 1 on each closed word with its
actual glued metric, first letting $N\to\infty$ at the same cuts.
Then the metrics converge smoothly on every matched surface by
P3-COLLAR, and the continuous scalar identifies the limit. The
positive cone of each fixed-size matrix is closed by testing every
quadratic form. If a Gram list has $k$ terms and both changes together
cost at most $\varepsilon$ per entry, its matrix changes in operator
norm by at most $k\varepsilon$ by the Frobenius bound. No uniformity
in degree or in the metric at the intermediate stage is invoked.

**⟨1⟩6.** The resulting closed values obey full static reflection
positivity and the collared scalar requirements.

**Proof.** Use P4-RP steps 1 and 3. A static collar is reduced to a
standard one with the same change on all its occurrences, and the
smooth Weyl correction acts by diagonal congruence. Regarding the
inputs as oppositely oriented outputs gives the trace pairing.
Disjoint unions, all matchings, adjoints, and independence of gluing
order are those of the smooth oriented metric surfaces with the
scalar of step 1. Positive lengths of actual collars allow shortening.
Closing a standard cylinder of length $t>0$ gives a smooth flat torus
varying continuously with $t$, hence a finite continuous loop value.
The same is true with fixed smooth static germs. Every test uses a
finite library before any limits are taken.

**⟨1⟩QED.** Steps 1–3 exhibit the common finite tensors and the
normalizations. Steps 4–6 prove positivity and supply the scalar
input to [P4-SEW](../phase-04/sewing.md). No downstream representation
is used in the proof.

## What remains a hypothesis?

The positive calibration in (2) is explicit. Existence, equality on
isomorphic smooth sources, and the Cauchy test for its limits require
independent evidence. P1-CAL can replace a compatible complex
factorization by (2) if its stated sphere tests hold. Under P1-SEW
one also obtains agreement with the supplied theory, but continuity
across varied surfaces is still an extra premise. A finite permutation
Gram test with an arbitrary entrywise rescaling would not suffice.
The present proof uses both exact seam compatibility and the locality
of the positive normalization. No boundary fields, defects, graded
sews or background bundles have been supplied.
