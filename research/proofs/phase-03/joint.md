# P3-JOINT · How far apart can the conjugates of one dessin be?

**Inputs.** Fix $\overline{\mathbb Q}\subset\mathbb C$,
$c_\infty$ ordinary complex conjugation, and a finite nonempty list
$\sigma_1,\ldots,\sigma_s\in\operatorname{Gal}(\overline{\mathbb Q}/\mathbb Q)$
distinct up to **left** composition with $c_\infty$. Fix $g,k\ge0$.
In each slot choose any smooth connected oriented compact curve of genus
$g$ with $k$ distinct ordered points, and any open neighbourhood in its
ordinary complex moduli space. Use the topology from smooth variation
of the marked structures. For $g=0,1$ this includes the cases with
automorphisms of positive dimension. There is no prescribed correspondence
of homology bases between the slots. Use
[P3-Bertini](../../glossary.md#p3-bertini),
[P3-DM](../../glossary.md#p3-dm), [P3-RR](../../glossary.md#p3-rr),
[SV](../../glossary.md#sv) §1 and [P3-TRIPLE](triples.md).
No physical input.

**Output.** One algebraic replica cover $f$ with $k$ selected ordered
vertices exists for which the marked **source** of $\sigma_j f$ belongs
to the prescribed neighbourhood in every slot. In particular for
$\sigma\notin\{1,c_\infty\}$ the pairs of sources of $f,\sigma f$
are jointly dense in the full product. All conjugates still share the
same ordered passport **within each tuple**. If the restriction on the
list is dropped, the only closure conditions are equality for equal
embeddings and conjugacy for conjugate embeddings.

**⟨1⟩1.** The vectors $(\sigma_j u)_j$ for $u\in\overline{\mathbb Q}$
are dense in $\mathbb C^s$.

**Proof.** Their closure is a real vector space by rational linearity.
A nonzero real-linear functional vanishing on them would give a nontrivial
complex-linear relation between the $2s$ distinct embeddings
$\sigma_j,c_\infty\sigma_j$, by writing real parts as half a number
plus half its conjugate. Such a relation of minimum length cannot have
two different embeddings $\alpha,\beta$ in its support. Evaluate at
$vu$ and subtract $\alpha(v)$ times the relation at $u$ with
$\beta(v)\ne\alpha(v)$. The shorter relation still contains $\beta$.
Length one is impossible at $u=1$.

**⟨1⟩2.** For every irreducible quasiprojective variety $V$ over
$\overline{\mathbb Q}$ the corresponding image of $V(\overline{\mathbb Q})$
is dense in $\prod_j V^{\sigma_j}(\mathbb C)$.

> **⟨2⟩1.** The claim holds on smooth projective curves.
>
> **Proof.** On a genus-$h$ curve choose a line bundle of degree
> $D>\max(sh,2h)$ defined over the algebraic closure, for example a
> multiple of one point. Use a basis of its sections there. It remains
> a basis after each embedding and complex scalar extension, by base
> change of global sections (also by the equal Riemann–Roch dimensions).
> In each desired open set choose a point and a nonzero complex section
> vanishing there to order at least $D-h$. Such a section exists by
> Riemann–Roch on subtracting $(D-h)$ times the point. In a small closed
> coordinate disc inside that set with no boundary zeros, the same lower
> bound on the number of zeros holds for every sufficiently close section,
> by a trivialization and the argument principle. Approximate the coefficient
> lists in all slots by one algebraic list using ⟨1⟩1. Each of the $D$
> zeros of the resulting nonzero algebraic section, counted with
> multiplicity, has an image in every slot. At most $h$ indices fail
> the open condition in each slot. Since $sh<D$, one index satisfies
> them all. This avoids any assumption that a chosen root of a polynomial
> is sent to a preselected root.
>
> **⟨2⟩2.** The claim holds on irreducible quasiprojective curves.
>
> **Proof.** Intersect the open sets with the nonsingular loci, which
> are dense, and pull back to the smooth projective normalizations of
> the closures. These operations are compatible with field isomorphisms.
> Apply ⟨2⟩1 and project the resulting point.
>
> **⟨2⟩3.** A variety of dimension at least two reduces to one dimension
> lower.
>
> **Proof.** Embed in projective space over the algebraic closure and
> take the projective closure. In each slot choose a smooth point in
> the desired open set and a hyperplane through it cutting transversally.
> Nearby hyperplanes still meet the open set by the implicit function
> theorem. General hyperplanes give geometrically irreducible sections
> by P3-Bertini. Its system is base-point free and two hyperplanes
> transverse at a smooth point cut a codimension-two component missed
> generically by a third. The exceptional parameter locus is contained
> in a proper closed algebraic subset, which has empty complex interior.
> Shrink the parameter opens to avoid it. By ⟨1⟩1 choose one algebraic
> hyperplane in these opens after all embeddings, approximating nonzero
> homogeneous coefficient lists. The reduced section inside $V$ is
> irreducible, one dimension lower, and all its conjugates meet their
> desired opens. Apply induction.
>
> **⟨2⟩QED.** The dimension-zero case is a point. Steps ⟨2⟩1–3 prove
> the assertion in every dimension.

**⟨1⟩3.** The specified pointed curves admit simultaneous approximation
by a single pointed curve over $\overline{\mathbb Q}$ and its chosen
conjugates.

**Proof.** For $g\ge2$ use the smooth-curve open part of the tricanonical
Hilbert parameter space over $\mathbb Q$ of P3-DM. It is geometrically
irreducible, carries a smooth proper universal embedded curve and reaches
every smooth complex curve of genus $g$. Here one chooses a projective
frame before forgetting it. For $g=1$ use the family
$y^2=x(x-1)(x-\lambda)$ over $\lambda\notin\{0,1\}$ with point at
infinity, taking the smooth projective completions. Indeed the quotient
of any complex torus by negation has four branch values and normalizing
three gives this double cover (the monodromy is forced). For $g=0$
take the fixed sphere. In each case add $k$ ordered points by the
open complement of the diagonals in the relative $k$-fold product.
The parameter space remains irreducible. The map to its original base
is smooth, hence open, with irreducible nonempty geometric fibres, so
two nonempty opens meet by going to a common fibre. All constructions
are defined over $\mathbb Q$. Neighbourhoods pull back to complex opens
since the smooth proper families vary smoothly locally with the chosen
points (trivialize by lifting short base paths, using vector fields
matching the disjoint sections). Equivalently use local embedded
deformations on the smooth Hilbert locus. Apply ⟨1⟩2.

**⟨1⟩4.** All specified points can be made vertices without changing
the pointed curve or its conjugates.

**Proof.** Take any nonconstant rational function on the algebraic curve
over $\overline{\mathbb Q}$. Make a finite set of all branch values
and images of the marked points, add $\infty$ and all algebraic
conjugates. If there are $m>0$ nonrational members, postcompose by
the monic polynomial with precisely these $m$ distinct roots. It has
rational coefficients. The new exceptional set consists of the images
of the old set together with the critical values of the polynomial.
It remains Galois stable and has at most $m-1$ nonrational members,
from the derivative. Iterate. For a finite rational set normalize its
least and greatest finite points to zero and one by a rational affine
map when there are at least two. If there is a further point
$t=a/(a+b)$ between them, with $a,b$ positive integers, use
$$
x\longmapsto x^a(1-x)^b/[t^a(1-t)^b].
$$
The endpoints merge, $t$ maps to one, and the derivative shows no new
values except $0,1,\infty$. Thus the number of finite points decreases.
Finish by mapping at most two finite points into $\{0,1\}$.
The composite is Belyi and all marked points are over junctions, also
after any of the embeddings. P3-TRIPLE supplies words, and local
ramification indices are preserved since they are orders of vanishing
in algebraic local rings.

**⟨1⟩QED.** Steps ⟨1⟩1–3 give the simultaneous curve approximation,
⟨1⟩4 the common algebraic experiment. Equality and complex conjugation
give closed constraints on the product of moduli spaces. Keeping one
representative of each pair of embeddings proves these are the only
constraints on the closure.

## Scope

This is simultaneous density at finitely many distinct archimedean
embeddings up to conjugation. It gives no common passport **across**
the sequence, bound on its degree or effective access to an arbitrary
field automorphism. The quantitative single-slot approximation of
P3-NET uses a different construction. A topological marking or a
Hermitian metric is not sent to another one by coefficient substitution.
