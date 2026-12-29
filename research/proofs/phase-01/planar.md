# P1-PLANE · Can local spin tests replace all the closed compatibility limits?

[Register](../../dag.md#p1-plane) · Proposed sufficient criterion

**Inputs.** Use the finite spins, positive local factors, numerical
Weyl convention at trial $c$, and tests of [P1-REFINE](refine.md).
It suffices to take $\mathcal L=\{1,2,4\}$ for the lengths of
cycles of the three relative permutations. Larger sets are allowed.
The only additional tests are on **open planar tensors** defined
below. No closed limits are supplied. There is no continuum state
space, smooth scalar, operator product, modular law or spectrum in
the inputs.

### Finite local computation

A patch consists of whole real triangular faces, in the marking of
[P3-TRIPLE](../phase-03/triples.md), with paired internal edges
and specified cyclic lists of external edges. It carries a smooth
conformal metric $h$ on a neighbourhood, and the same target charts
and smoothing profile as in P1-REFINE. Retain the full local degree
and power charts at cut vertices. In particular a patch boundary is
allowed to be a polygonal edge path with corners. On each patch
contract the finite spin tensors as in the definition of the open
substitution in P1-REFINE, leaving all external edge labels unpaired.
Divide by the following positive **local** number:
$$
 d_N(P)=\exp\left(
  \frac{c}{24\pi}\int_P(|du|_h^2+R_hu)\,dA_h
                 -\tfrac12\,\#\{\text{faces in }P\}\,C_1\right)
 \prod_{v}\left(t_{p(v),\ell_v,N}e^{-k_{\ell_v}/2}\right)^{a_v}.
                                                                    \tag{1}
$$
Here $u=\tfrac12\log(h'/h)$ uses the prescribed smoothed pullback
restricted to the patch. It can be specified locally, including
the index on each lifted target cap. Take $a_v=1$ in the interior
and $a_v=1/2$ on the boundary. All cutting loops are simple,
disjoint, and never meet one another at vertices. Only two
pieces then meet a boundary vertex.

Use a smooth planar model consisting of a compact piece with **one,
two or three** parametrized boundary circles, extended by disjoint
positive-width annular bands. Fix smooth coordinates identifying
each band with a circle times an interval, and distinguished cross
sections just inside its two ends. Fix also a short extension
past both cross sections. On fine meshes use two disjoint simple
edge loops approaching these two sections, one per section inside
a shrinking tubular neighbourhood, each homotopic to its section
there. The region between the two loops is the annular patch.
The central planar patch stops at the near loop on each band.
The endpoint of the band belonging to the central patch and an
ordering of the two band ends are marked. The metrics are smooth
on the extended models. No convergence of a polygonal boundary's
curvature is asked for.

For every band, write its finite tensor from (1) as a matrix between
its boundary label spaces in the marked order. Factor it as
$X_eY_e$. One testable prescription is
$U_e\Sigma_e^{1/2},\Sigma_e^{1/2}V_e^*$ from its singular value
decomposition. More generally use any fixed exact factorization
rule depending only on the marked band and local data. The internal
index is enumerated and padded by zeros into $\ell^2(\mathbb N)$.
Absorb the appropriate one of the two matrices into the adjacent
central patch, leaving that internal index free. Denote the resulting
tensor by $B_N(P)$. Here $P$ includes the attached bands. When two
patches use the same band they use **the same factorization**, at
opposite ends. Pairings of the remaining indices are bilinear sums
of products in the chosen bases, with dualization when necessary.
A basis change on one side requires its inverse on the other.
Independent fits for the different closures of a patch are excluded.

The calculation uses the entries of $\psi_N$ and finite linear
algebra. An isolated test patch, including its attached bands, has
genus zero. Extra incident data needed to compute the integrand in
(1) are local chart and metric germs, independent of how the
remaining boundaries are eventually closed.

### Planar estimates

Use a common local rule for selecting the approximating loops inside
each marked band and for the paired matrix factors. Such loops exist
on sufficiently fine graphs by step 1. A fixed tie-breaking choice
using the band alone suffices for defining the test. Do not select
them by optimizing a closed amplitude. Require the following on each
smooth planar model above. Consider any sequence $P_j$ of these
patches whose maximal face diameters in the smooth metrics tend to
zero on the model, with the marked edge loops approaching the
sections as specified. The underlying metrics on the extended model
converge in $C^\infty$ to a positive metric. The maps of the faces
need not converge. It suffices to test patches occurring in the
odd refinements of the allowed covers. The limsup in $N$ always
keeps the finite mesh fixed.

1. **Tails.** Let $\Pi_K$ retain the first $K$ entries on every
   free leg. Require
   $$
   \limsup_j\limsup_N \|B_N(P_j)\|_2<\infty,\qquad
   \lim_{K\to\infty}\limsup_j\limsup_N
       \|(1-\Pi_K)B_N(P_j)\|_2=0,                               \tag{2}
   $$
   where $\|\cdot\|_2$ is the Euclidean tensor norm.
2. **Local matrix elements.** For any two such sequences on
   the same marked model with the **same limiting metric**, and
   each finite multi-index $\alpha$, require
   $$
   \lim_{j\to\infty}\limsup_{N,N'\to\infty}
     |B_N(P_j)_\alpha-B_{N'}(\widetilde P_j)_\alpha|=0 .        \tag{3}
   $$
   Both sizes tend independently to infinity. Taking identical
   sequences is allowed. The map, the triangulation, the vertex
   patterns and the sizes may differ. Coordinates, port order and
   factorization gauges are matched. The individual tests in
   (2)–(3) involve no closed genus-one or higher amplitude.

A more quantitative way to certify the tests is a summable bound
on squared tails and a modulus for compressed entries in mesh size,
loop displacement and smooth metric distance, plus finite-size
remainders at fixed meshes. A bound for fixed meshes that grows
without control as the mesh shrinks does not imply these tests.
They are substantial microscopic assumptions. They do not require
a preassigned value at any limiting surface.

**Output.** For every fixed allowed word the numbers $Q_N(f;h)$ of
P1-REFINE have finite limits. They are one on a round sphere, agree
on isometric oriented sources, respect disjoint union, reflection
and the closed Weyl law, and satisfy the smooth Cauchy test of
[P4-CLOSED](../phase-04/closed.md). In particular they supply the
independent scalar hypotheses of [P1-RP](positivity.md). The trial
$c$ and the positive local normalization are inputs. It is the
metric **compatibility** of all the resulting values that is proved
here. Only planar patches, the single open substitution and its
one norm have to be tested on the microscopic family.

### Proof

**⟨1⟩1.** On any fixed smooth closed source of an allowed word,
every finite system of disjoint embedded annular bands admits
edge loops as above on sufficiently deep odd refinements.

> **⟨2⟩1.** The source meshes tend to zero.
>
> **Proof.** By the square triangle tiling in
> [P3-TORUS](../phase-03/torus.md) and P1-REFINE step 1, each
> application of $D_3$ subdivides the two chambers into similar
> triangles at a third of the original linear scale in the
> auxiliary flat metric. The old real graph is retained. The
> inverse branch of $f$ on each original face extends continuously
> from the closed model triangle to the source by the power
> charts, even when some vertices on its boundary coincide.
> There are finitely many such maps, hence uniform continuity
> proves the assertion in any fixed smooth metric.
>
> **⟨2⟩2.** A desired circular section has an essential simple
> edge cycle in an arbitrarily narrow tubular neighbourhood.
>
> **Proof.** Perturb the section slightly in the neighbourhood so
> that it avoids vertices and crosses the finitely many analytic
> edges transversely. Transversality on a compact circle gives
> finitely many crossings. On a sufficiently fine mesh all faces
> touched stay inside the neighbourhood. In each touched triangle
> move each traversed segment to its boundary, relative to its
> endpoints, using the model triangle before identifications.
> The resulting loop in the graph is homotopic in the annulus to
> its core. After erasing edge backtracking it is a closed edge walk.
> Split at repeated vertices into simple cycles. Their winding
> numbers add to one up to orientation. At least one is essential.
> An embedded essential loop in an annulus separates its boundary
> circles and has winding number $\pm1$, by the Jordan curve theorem
> in a planar annulus. Choose the correct orientation.
>
> **⟨2⟩QED.** The neighbourhoods of the finitely many sections can
> be taken disjoint. A local rule can choose a simple essential
> cycle minimizing the maximal transverse displacement, breaking
> ties by the labelled graph. Step 2 proves the required approach.

**⟨1⟩2.** Any connected closed oriented smooth source admits a
decomposition into the stated planar models with every band running
between **distinct** central patches.

**Proof.** Use two discs in genus zero, two annuli in genus one,
and pairs of pants in higher genus. Explicitly, in genus $g\ge2$
take a connected trivalent graph with $2g-2$ vertices and no
self-loops. For two vertices use three parallel edges. Otherwise
use a cycle and a matching of opposite vertices. Glue oriented
pairs of pants by the graph using oppositely oriented boundary
identifications. The Euler characteristic is $2-2g$, giving the
desired model by the classification of oriented closed surfaces.
Choose smooth pairwise disjoint bands on these seams and transport
by a diffeomorphism. If the two ends of a band belong to different
models, each of them sees that whole band as a separate attached
annulus. Disjoint copies of other incident bands can be retained
with the same markings. The extended planar models require no
topological information beyond these neighbourhoods.

**⟨1⟩3.** At every fixed sufficiently fine mesh and finite $N$,
$Q_N$ of that mesh is **exactly** the contraction of the $B_N(P)$
around the graph of step 2.

**Proof.** By step 1 cut along whole edges at both ends of each
band. The unnormalized contraction is just a partition of the
indices of [replica](../../glossary.md#replica). Each edge appears
once in a pairing. In (1) the integrals add since the closed
density is smooth and the cuts have area zero. No line or angle
term is being postulated on the polygonal cuts. This is a split
of a **closed** integral. Face counts add to twice the degree and
the two vertex halves to one, so the product of all divisors is
$G(f;h)\prod t$ for that mesh. Factoring the band matrices and
absorbing their two halves is an exact finite identity.

**⟨1⟩4.** For a fixed graph of step 2 and any two lists of
meshes satisfying the comparisons (2)–(3) on each corresponding
patch, their closed contractions differ by a quantity tending to
zero in the order of (3).

**Proof.** Write $v$ for the number of central patches and assume
their norms are at most $M\ge1$ at the sizes being compared.
When each index occurs at two distinct tensors, the absolute
contraction is bounded by the product of their Euclidean norms.
Indeed sum an index at fixed others by Cauchy–Schwarz on its two
incident tensors, replacing each by its square-sum norm in that
index, and repeat. Thus the difference is bounded by
$$
 M^{v-1}\sum_P
 \left(\|(1-\Pi_K)B_N(P)\|_2+
       \|(1-\Pi_K)B_{N'}(\widetilde P)\|_2+
       K^{d_P/2}\max_{\alpha\le K}
       |B_N(P)_\alpha-B_{N'}(\widetilde P)_\alpha|\right),       \tag{4}
$$
where $d_P\le3$ is the number of free indices and the maximum
uses the first $K$ entries on each. This follows by telescoping
the tensors one at a time. By (2) one common $M$ works after
discarding finitely many stages and then sufficiently small sizes
at each remaining stage. Apply (3) at fixed $K$, then (2) as
$K\to\infty$. The absence of self-loops avoids any dimension
factor on the tails.

**⟨1⟩5.** The limit at every fixed word exists.

**Proof.** Fix the word $f$ and $h$ on its connected source.
The diameter of the limiting values at fixed $f$, measured by
$\limsup_{N,N'\to\infty}|Q_N(f;h)-Q_{N'}(f;h)|$, is unchanged
by replacing both occurrences by $D^j f$ for **any fixed** $j$
by P1-REFINE (2). Take $j$ large and use steps 1–4 with the same
refined mesh on both sides. The resulting bound tends to zero
as $j\to\infty$. Thus the original sequence is Cauchy, with a
finite complex limit. Disconnected words factor by P3-TRIPLE
step 3, since (1) uses additive integrals and counts.

**⟨1⟩6.** The fixed-word limits satisfy the smooth Cauchy test
over arbitrary allowed maps and their transported metrics.

**Proof.** Work on one underlying oriented smooth surface with a
sequence of compatible transported metrics tending to a positive
metric in $C^\infty$. To compare two subsequences use the same
fixed bands and markings on that surface. For each pair of maps
choose refinement depths separately large enough that the mesh
diameters and loop displacements are below $1/j$ at pair number
$j$, possible by step 1. Their planar metrics tend to the same
limits on the extended models. By steps 3–4 the limsup over
independent spin sizes of the difference of these refined
measurements tends to zero as $j\to\infty$. For each **fixed**
pair, those limits are the original word limits by step 5 and
P1-REFINE (2). Thus every two subsequences approach one another,
the stated Cauchy property. Disconnected cases follow by a finite
product. This argument never asserts a uniform spin limit over
word sizes.

**⟨1⟩7.** All remaining closed compatibility tests hold.

**Proof.** Alternate two maps with isometric sources after transport
to the same metric in step 6. This gives equal-source agreement.
At one sheet $G(1;h_0)=1$, all $t$'s are one and $W=1$. Thus
every round sphere gives one. Reflection conjugates the raw
overlap and preserves the positive divisor in the reflected metric.
The Weyl cocycle makes a change $h\mapsto e^{2v}h$ multiply
$Q_N$ by $e^{L_h(v)}$ already at finite size. These operations
therefore pass to the limits.

**⟨1⟩QED.** Steps 1–4 reduce the smooth tests to bounded-topology
patches. Steps 5–7 supply every closed input to the extension and
positivity arguments in P1-RP. Neither their conclusions nor any
continuum theory were used. The order of limits is essential.

## Cost and scope

This replaces global assumptions with a **sufficient**, potentially
stronger microscopic condition. A smooth scalar alone does not assert
that the selected band singular vectors converge in any prescribed
basis. A local gauge and tail proof are genuine tasks. The number of
edges of a planar patch may diverge. For a finite tolerance, (4)
gives the loss from the number of patches and low entries. It says
nothing about how rapidly the allowed mesh or boundary rank can be
reached in an interacting chain. The angular density, cap data and
trial $c$ of the local normalization must be declared in advance.
