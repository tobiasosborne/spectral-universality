# P8-DEG · Can the optimal separating degree and noise exponent be computed?

[Register](../../dag.md#p8-deg) · [Explicit orbit estimate](orbit.md)

**Inputs.** Fix the finite signature and unit ball of
[P8-ORBIT](orbit.md). All basis groups are products of ordinary
unitary groups. Let $F_j(X)$ list the complex contractions of all
degrees through $j$, with bare loops omitted. There are finitely many
up to the explicit enumeration in P8-ORBIT step 6. Write
$d_K=\operatorname{dist}_K$ and use maximum modulus over the list.
The noiseless inverse target is the orbit. With deterministic errors
the target is one unit-ball representative within $e$ in $d_K$
of the truth. A separate statistical model permits fresh signs with
mean any real or imaginary coordinate of the fixed finite list
divided by a known integer $C$ large enough to put every mean in
$[-1/2,1/2]$. It is a model of *direct invariant* access. Inverting
a sewn amplitude or a noisy replica is a further step.

**Output.** The following finite computations terminate.

* Determine the **least** degree $j_*$ separating the whole ball.
  For any fixed $j\ge j_*$ compute a rational exponent $\nu_j\ge1$
  and positive rational constants $c_1,c_2,e_0$ with
  $$
    c_1 e^{\nu_j}\le
    \Delta_j(e):=\min_{\substack{\|X\|,\|Y\|\le1\\d_K(X,Y)\ge e}}
          \|F_j(X)-F_j(Y)\|_\infty
         \le c_2 e^{\nu_j}\qquad(0<e<e_0).                    \tag{1}
  $$
  This gives the sharp power of the admissible deterministic noise.
  For specified rational $e$ and errors, decide the exact uniform
  recovery question including equality boundaries.
* For fixed $j\ge j_*$ and sign failure allowance $0<\alpha\le1/4$,
  optimal worst-case expected queries are
  $\Theta(e^{-2\nu_j}\log(1/\alpha))$. In a sequential bit model
  charging for each observed sign the same order of bit work
  suffices for fixed confidence and dyadic accuracy $e=2^{-b}$
  as $b\to\infty$. Given rational centres directly, the reconstruction
  uses $O((b+B)^3)$ bit operations after fixed precomputation, at
  the sufficient tolerance of step 5 and input bit length at most
  $B$ per centre. These bounds are nonuniform in the signature
  and menu. Step 6 gives an example attaining arbitrarily large
  exponents even in dimension one per colour.

**⟨1⟩1.** All formulas over real variables below admit effective
quantifier elimination with rational polynomial tests. The same
holds with specified real algebraic constants by their isolating
data.

**Proof.** Here is an explicit elimination rule using
[P8-WIND](wind.md) step 3. To eliminate $\exists t$, list all
polynomials in $t$ in a quantifier-free Boolean formula, treating
the remaining variables as parameters. Branch on zero coefficients,
degrees and leading signs, dropping identically zero polynomials
with their signs recorded. Constant cases need only sign tests.
Let $P$ be the product of the remaining nonconstant polynomials.
Test every realizable sign vector at the real roots of $P$ and of
$P'$ if nonconstant, and the two eventual signs at infinity.
This suffices since the signs on any bounded complementary interval
are realized at a critical point by Rolle's theorem.

For a root list of $f=P$ or $P'$ and polynomials $p_i$, compute
the Hermite signatures for $g=\prod_i p_i^{k_i}$ with
$k_i=0,1,2$. By P8-WIND these give the sums of
$\prod_i\operatorname{sign}(p_i)^{k_i}$ over distinct real roots,
using zeroth power one. Recover the counts at all sign vectors by
inverting the tensor power of the Vandermonde matrix at $-1,0,1$.
Signature computation by congruence uses only rational operations
and sign branches, including zero pivots. Clear denominators with
their signs on each branch. This gives a finite Boolean combination
of polynomial signs in the remaining variables. Iterate from the
innermost quantifier and use negation for universal quantifiers.
All bounds here concern termination. The branch count can be large.

**⟨1⟩2.** A least finite separating degree exists and is computable.

**Proof.** In real coordinates $U^*U=I$, all tensor actions on
entries and their conjugates and the real and imaginary parts of
each contraction are polynomial, since the dual action for a
unitary uses conjugate entries. Thus $d_K(X,Y)\le e$ is an
existential polynomial relation, and $d_K(X,Y)\ge e$ a universal
one. Compactness gives attainment. For each degree test whether
there exist two families with equal lists and $d_K>0$ by step 1.

For termination take the ideal of **all** real and imaginary
contraction differences in the finitely many real coordinates of
$X,Y$. It is finitely generated. Indeed, order monomials by total
degree then lexicographically. Leading monomials in any ideal have
a finite subset dividing all others, since every infinite sequence
of exponent vectors in $\mathbb N^k$ has an infinite coordinatewise
nondecreasing subsequence by successive one-coordinate extraction.
Otherwise successively choosing an uncovered monomial contradicts
this property. Subtract polynomial multiples cancelling leading
terms to express every element by finitely many witnesses. Each
witness involves finitely many original differences. Equality through
the largest of their degrees thus implies equality of the whole
table. P8-ORBIT then gives $d_K<e$ for every $e>0$, hence equality
of orbits. Enumerating from the first degree therefore terminates
at the least one. A smaller cap fails for all sufficiently small
errors even with exact replies.

**⟨1⟩3.** For a separating menu the modulus (1) has an effectively
computable power law.

**Proof.** Its minimum exists by compactness, is positive for
$0<e\le1$, and is $O(e)$ by comparing zero to a vector of norm $e$.
Step 1 gives a Boolean sign description of its graph, expressing
minimality by an attaining pair and a universal bound on other pairs.
At every graph point some nonzero polynomial in this description
vanishes. Otherwise an open neighbourhood would lie in the graph.

For any such polynomial combine like monomials. At a positive
zero two distinct terms must have magnitudes within a factor the
number of terms of each other, by taking a largest term and one
cancelling at least that fraction. Write the variables as $(e,z)$.
Terms with the same power of $z$ and different powers of $e$
cannot be comparable for all sufficiently small $e$. Each remaining
pair gives a band $c e^\nu\le z\le C' e^\nu$ with computable
positive rational outer constants and a rational slope $\nu$ by
taking the corresponding integer root of the ratio. There are
finitely many bands. Membership of the graph in each band projects,
by step 1, to a Boolean combination of signs of univariate polynomials
in $e$. Each such set contains a whole interval $(0,e_0)$ or is
empty there, since a nonzero polynomial has finitely many roots.
Some band therefore works eventually. Search the finite slopes and
positive rational constants for an eventual bound by step 1.
The $O(e)$ comparison forces $\nu\ge1$, and disjointness of different
slopes at small $e$ makes the exponent unique.

**⟨1⟩4.** For a uniform deterministic radius $t$ the exact criterion
is the truth of
$$
 \forall y\ \exists Y\in\mathcal B\ \forall X\in\mathcal B:
 \quad \|F_j(X)-y\|_\infty\le t\ \Longrightarrow\ d_K(X,Y)\le e, \tag{2}
$$
where $\mathcal B$ is the unit ball. Coordinate-dependent rational
radii may replace $t$. Sufficient is $2t<\Delta_j(e)$, while
$2t\ge\Delta_j(3e)$ is impossible for $3e\le1$.

**Proof.** For any transcript (2) requires a representative covering
its entire feasible set. An empty feasible set is immaterial.
This is necessary and sufficient by the decision rule definition
and is decidable for rational parameters by step 1. Under the
sufficient condition any feasible representative works. For the
impossibility choose the midpoint of a minimizing pair at distance
at least $3e$. No common $e$-ball covers both by the triangle
inequality for the orbit distance, which follows from isometry
of the action. These arguments and (1) give the sharp noise exponent,
including for adaptive choices among the same coordinates.

**⟨1⟩5.** The stated statistical and computational bounds follow
with the same exponent.

**Proof.** At $e=2^{-b}$ choose a dyadic tolerance $t$ within a
fixed factor below $c_1(e/2)^{\nu_j}/4$, with $b$ sufficiently
large. Such a number has $O(1+b)$ bits by (1). For direct rational
centres with errors $\le t$, bisect all real coordinates of a box
containing the ball, retaining subboxes that contain at least one
feasible tensor, as tested by step 1. Keep just one feasible box
at each stage. After $O(1+b)$ subdivisions per coordinate its
diameter is $<e/2$. Output a point of the box in the unit ball,
e.g. the coordinatewise closest point to zero. A feasible tensor
in the box has distance $<e/2$ from the truth by step 4, so the
output has distance $<e$. The subbox feasibility formula can be
eliminated **once** with endpoints, radius and data as parameters.
Its fixed-degree sign tests on rationals of $O(1+b+B)$ bits need
$O((1+b+B)^2)$ bit operations using school multiplication after
common-denominator clearing. This proves the offline bound.

For signs, estimate each component to error $t/(2C)$ before
rescaling, by [P8-RAW](raw.md) step 1. The number of components
and $C$ are fixed. Use dyadic sample sizes within a constant factor
of the sufficient bound and exact counters. This gives the asserted
upper query order. Under the minimizing pair in step 4, (1) bounds
the difference of every sign mean by $O(e^{\nu_j})$. The denominator
in P8-RAW (2) is at least $3/4$. Thus even adaptive stopping costs
$\Omega(e^{-2\nu_j}\log(1/\alpha))$ in worst-case expectation.
For fixed $\alpha$ dyadic counts require $O(1+b)$ bits.
Sequential binary counters of the ones and of all draws cost
amortized constant bit work by summing the numbers of carries at
each position (allow head return to the units position). Thus the
offline cost is lower order and reading the signs already forces
the claimed total bit work.

**⟨1⟩6.** For every integer $r\ge2$ there is a signature with
$j_*=r$ and $\nu_j=r$ for **every** $j\ge r$.

**Proof.** Use a directed cycle on $r$ one-dimensional colours,
one complex entry $x_i$ from colour $i$ to $i+1$ cyclically.
Basis phases act by the corresponding ratios. In any complete
contraction the difference of numbers of occurrences of each
entry and its conjugate must be constant around the cycle by
balance at colours. Thus all degrees $<r$ forget the product
phase. Degree two gives $|x_i|^2$ and degree $r$ gives
$\prod_i x_i$. Magnitudes and this product determine the orbit.
If a zero edge occurs the other phases can be matched on paths.
Otherwise match on all edges except one, with the remaining
phase fixed by the product.

For a quantitative bound suppose these listed invariants have
errors at most $t\le1$ between two families. Magnitudes differ
by at most $\sqrt t$. Leave a smallest edge of $X$ for last,
of modulus $m$. If $m\le 2t^{1/r}$, the last discrepancy is
at most $2m+\sqrt t$, with any phases chosen on zero entries.
Otherwise no entry of either family vanishes. The difference of
their unit product phases is at most $2t/m^r$ by normalizing the
products. The last edge discrepancy is at most
$\sqrt t+2t m^{1-r}$. This gives $d_K=O_r(t^{1/r})$.
Conversely take two fixed vectors of equal nonzero magnitudes
with opposite product phases and scale both by a common small
factor $\lambda$. Their orbit distance scales by $\lambda$
from a strictly positive constant. All distinguishing contractions
have degree at least $r$, hence differences at most $2\lambda^r$
even allowing all degrees if the fixed vectors lie in the ball.
This proves both sharp assertions.

**⟨1⟩QED.** Steps 1–3 give terminating, signature-dependent exact
procedures, steps 4–5 give sharp rates in the two access models,
and step 6 rules out uniform Lipschitz inversion over signatures.
A restricted compact semialgebraic prior may be included in the
quantifiers of (2). The power assertion needs a nontrivial small
distance regime, as in the scaling argument for the whole ball.
These are statements about invariant coordinates of tensors.
The cycle examples are not asserted to be CFT product tensors.
