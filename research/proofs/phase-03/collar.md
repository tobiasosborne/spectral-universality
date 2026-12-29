# P3-COLLAR · Can one use the same seams in every gluing?

**Inputs.** Take any finite library of compact smooth oriented Riemannian
pieces, possibly disconnected, with ordered parametrized standard input
and output collars $ds^2+d\theta^2$, $\theta\bmod 2\pi$. Use the
orientation of $s+i\theta$, with time increasing from inputs to outputs.
At an output the interior has $s\le0$, at an input $s\ge0$. Allow all
parameter-matching gluings, including disjoint unions, permutations,
repeated pieces, self-gluing, and formal reflected copies interchanging
input with output. An all-output list with the same boundary gives the
mixed doubles of [P4-positive](../../glossary.md#p4-positive). Closed
components are allowed. Fix any positive integer winding $\nu_b$ for
each type $b$ of circle, **even** if even seam counts are desired.
Unused type names need no data. See
[P4-collared](../../glossary.md#p4-collared) for the intended domain.

Use [P3-TRIPLE](triples.md), [P3-TORUS](torus.md) and [P3-NET](net.md)
with the same real double triangle $Q$ and even division map $D_M$.
Use [P3-Runge](../../glossary.md#p3-runge) for meromorphic approximation
on the compact double, and [P3-RR](../../glossary.md#p3-rr) for jet
interpolation. No sewing or positivity premise.

**Output.** There is a sequence of smooth metrics on each piece tending
to the given one in $C^\infty$, **equal to it on fixed smaller collars**.
At each stage there is a single common even $M$ and a map of each piece
to $Q$. On the smaller collars the maps are exactly
$$
D_M J(e^{\nu_b(s+i\theta)}),\qquad J(w)=i\,\frac{1-w}{1+w}.             \tag{1}
$$
In the seam variable $z=\theta-is$ the argument of $J$ is $e^{i\nu_b z}$.
Every closed matching at that stage is an oriented replica cover, with
cycle lengths only $1,2,4$. Cutting at the seams cuts along whole edges
of its real decomposition. Ordered seam subdivisions, arc colours,
adjacent hemisphere choices and vertex degrees on the closed surface
agree for each boundary type. There are an even number of seam vertices
of every junction and index for even $\nu_b$. Reflection acts by target
conjugation. Steps ⟨1⟩5–6 give the degree, factor counts and scope of
simultaneity. No lattice limit enters this assertion.

**⟨1⟩1.** On each bordered component there exist meromorphic functions
on its double approaching the prescribed inner function
$e^{\nu_b(s+i\theta)}$ on all the collars before applying $J$. They may
be chosen simply ramified and with no critical values at the three cone
points after applying $J$.

> **⟨2⟩1.** The closed double is smooth with annular complex charts
> extending the collars. The desired pre-$J$ functions are holomorphic
> on a union of disjoint neighbourhoods of the seam circles.
>
> **Proof.** Glue the reflected component using $s\mapsto-s$ on the
> reflected time coordinate. The two standard metrics agree. In the
> resulting signed time coordinate the complex chart is $s+i\theta$
> modulo $2\pi i$. The functions are single valued by integrality. Use
> P3-Runge on disjoint closed subannuli with positive room on both sides.
> It gives uniform approximation by meromorphic functions without poles
> there. Cauchy estimates give $C^\infty$ convergence on smaller fixed
> subannuli.
>
> **⟨2⟩2.** Arbitrarily small further perturbations on these annuli
> impose the ramification conditions.
>
> **Proof.** For a meromorphic approximant use its pole divisor, enlarged
> away from the closed annuli to degree at least $2G+2$, with $G$ the
> genus of the double. Regard the function and one as a pair of sections
> of that line bundle. Perturb both. At each point their jets through
> order two can be specified freely by P3-RR, since subtracting a length
> three jet leaves degree $>2G-2$. Simultaneous vanishing has complex
> codimension two. Off it a ramification index at least three has
> codimension two by the first two derivatives of the ratio in a target
> chart. A prescribed critical value also has codimension two (value
> and first derivative). Letting the point vary costs just one complex
> dimension. More explicitly each incidence is a smooth submanifold in
> point and section variables in these charts, and its projection has
> measure zero by dimension. A finite union of these exceptions is
> avoided arbitrarily close to the given pair. On the compact annuli
> the denominator stays nonzero. Use the three prescribed values
> $J^{-1}\{0,1,\infty\}$.
>
> **⟨2⟩QED.** The two steps supply the required functions, uniformly
> close with all derivatives on smaller annuli. Different pieces use
> independent functions.

**⟨1⟩2.** One can make the collar functions exact while changing the
complex structures and compatible metrics by quantities tending to zero
in every smooth norm.

**Proof.** On the given side interpolate the approximant $v$ to
$u=e^{\nu_b(s+i\theta)}$ by $v+\chi(u-v)$ with fixed smooth cutoff
one on a smaller collar and zero near the other end of the approximating
annulus. This expression $w$ converges smoothly to $u$ on the annulus.
Since $|du|$ as complex stretch has a positive lower bound there, $w$
is an orientation-preserving local diffeomorphism for sufficiently good
approximation. Use $w$ as complex chart locally on the transition, with
the old structure on the two holomorphic regions. For a metric write
$h=\sigma^2|d(s+i\theta)|^2$ there. Take the positive tensor
$\sigma^2(Dw)^t Dw/\det Dw$ in these coordinates. It equals the old
metric wherever $w$ is conformal, converges smoothly to it and has
the required conformal class. On the interior keep the unmodified
meromorphic map. Postcompose by $J$ to obtain a map $\pi$ to $Q$,
whose only ramification is simple, away from collars and over ordinary
points. On components with empty boundary use P3-NET ⟨1⟩1 directly.

**⟨1⟩3.** A common division map puts all critical values over the three
junctions without changing these collars.

**Proof.** At a fixed approximation stage take disjoint power patches
as in P3-NET at every interior critical point, avoiding smaller fixed
collars. Use P3-NET ⟨1⟩2–3 to move each critical value independently
to an ordinary preimage of $\infty$ under $D_M$. Take $M$ common and
even. Equip the deformations with the annular metrics of P3-NET ⟨1⟩6.
For each fixed stage the patch radii and smooth constants are available
before $M$ is chosen. At stage $j$ take $M$ large enough that these
additional tensor changes are below $1/j$ in all norms through order
$j$ in a fixed finite atlas. This diagonal gives smooth convergence
despite possibly shrinking interior patch radii. Write $\pi'$ for the
moved map. The final map is $D_M\pi'$.

**⟨1⟩4.** Formula (1) glues analytically under every matching. It puts
each seam in the real graph with the asserted local multiplicities.

**Proof.** On opposite sides of a matching one has the same analytic
formula in the joined signed coordinate. At the seam $J$ takes the
unit circle diffeomorphically to the real circle. Time reversal gives
$J(1/\bar w)=\overline{J(w)}$. Plane conjugation induces the real
involution of $Q$ by P3-TORUS ⟨1⟩7 and commutes with multiplication
by $M$, hence $D_M$ is real. For reflected copies use the conjugated
map. Each closed component is now a compact surface with a nonconstant
holomorphic map whose only branch values are junctions. Its local indices
are those of $D_M$ at ordinary lifts of $\pi'$, and four at the moved
simple points. P3-TRIPLE applies. On an open seam segment avoiding
junctions the map is locally one-to-one, with the two sides in opposite
hemispheres. Each segment between successive preimages of junctions maps
once onto an entire open arc by monotonicity on the real circle. Thus
each piece is a union of whole face interiors with ordinary edge pairings
inside and whole unpaired edges on the boundary. The adjacent side is
specified by (1), including any changes at critical seam vertices.
Each preimage on the real circle under $D_M$ is traversed $\nu_b$ times,
with the same local degree. This gives the even count assertion.
The corresponding cone chart and the real diameter through it are the
same for every occurrence of that parametrized boundary.

**⟨1⟩5.** Degrees and all cycle counts on a mixed double split into
contributions of the two pieces. In particular with $n_{ij}$ the total
degree of the double of $B_i^\dagger$ with $B_j$,
$$
n_{ij}=\tfrac12(n_{ii}+n_{jj}).
$$

**Proof.** Each closed degree is $M^2$ times the degree of the glued
$\pi'$ by multiplicativity. It is also half the total number of face
interiors. Reflection preserves that number. Cycles of any fixed type
are the corresponding interior vertices of both pieces plus the common
seam count from ⟨1⟩4. Equivalently assign half of each seam vertex
to each side. The same rules apply to any matching. As an upper bound
on degree before division, for each piece sum the degrees on the doubles
of the perturbed meromorphic maps of ⟨1⟩1, and those of any closed
components. Indeed a generic value off the target real circle has a
relative preimage count on a piece. For an upper bound choose the value
outside the small equatorial annulus containing all interpolation images
and off the critical values. The count there before the interior moves
is bounded by the degree on the double. The interior moves preserve
the count by relative homotopy, with boundary fixed. For conjugate pieces
use the conjugate regular value. Sum over occurrences before multiplying
by $M^2$.

**⟨1⟩6.** This supplies the geometric domain needed for all neutral
collared matchings.

**Proof.** The rules are local in each fixed copy of a parametrized
piece. Consequently any fixed matching of the library, including a
mixed closure of two parallel diagrams, has smoothly convergent metrics.
All cylinders have positive actual length. A finite list of independent
lengths or allowed isometric twists can be implemented by separate
pieces or by absorbing each twist into a port parametrization **before**
choosing the approximants. Closure of an actual cylinder of any fixed
positive length is included. One need not identify a zero-length bare
circle. Different presentations of an isometric closed gluing have the
same target metric up to isometry. The approximants need not be equal
at a finite stage. A relation between their scalar limits requires a
common, continuous, isometry-invariant metric law. Static nonstandard
collars can first be reduced to standard ones as in
[P4-RP](../phase-04/positivity.md) ⟨1⟩1 with the stipulated Weyl law.
The geometric assertion above uses just the standard collars.

**⟨1⟩QED.** Steps ⟨1⟩1–3 give the approximations, ⟨1⟩4–5 their common
boundary and counting rules, and ⟨1⟩6 their domain.

## Physical boundary of the claim

No finite list must encode every twist by a symmetry of a finite graph.
No uniform degree over a continuum of pieces, vanishing collars or
infinitely many gluings is asserted. The maps supply open edge labels
for factoring a **closed** contraction. They do not measure boundary
states. Affixing a field, defect, charged insertion, spin structure or
phase convention requires extra data. Full scalar Gram positivity needs
a compatible normalization on the whole finite list. Independent
per-entry divisions need not preserve it. First take any required size
limit at a fixed diagram, then the smooth approximation, and only then
the heat filters or degenerations of the reconstruction problem.
