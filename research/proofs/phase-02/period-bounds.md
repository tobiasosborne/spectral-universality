# P2-PL · Can a finite energy calculation certify the orientation of a torus?

**Inputs.** A connected genus-one word as in
[P3-TRIPLE](../phase-03/triples.md), with the ordered real junctions.
Use an equilateral triangle for each ket and bra disc, glued by the
word, and any number of uniform midpoint subdivisions. Supply two
real closed edge cochains $u,v$ with integral periods and intersection
number $+1$ or $-1$. Closed means that the oriented sum around each
face is zero. Integral periods may be ensured by starting with integral
edge values, splitting them linearly on subdivision and adding vertex
differences. Flat torus uniformization is used in the
[P4-UNIF](../../glossary.md#p4-unif) convention. No lattice limit or
CFT is used.

**Output.** Sum once over unoriented edges of the subdivided surface,
choosing either direction on each. Set
$$
 B=\frac1{\sqrt3}\sum_e
 \begin{pmatrix}u_e^2&u_e v_e\\u_e v_e&v_e^2\end{pmatrix},\qquad
 \eta=1-\frac1{\det B}.
$$
The true Gram matrix $Q$ of constant one-forms in this integral
cohomology basis on the area-one flat uniformization satisfies
$$
 \frac B{\det B}\ \preceq\ Q\ \preceq B,\qquad
 \det Q=1,\qquad
 |Q_{12}-(1-\eta/2)B_{12}|
       \le(\eta/2)\sqrt{B_{11}B_{22}}.
 \tag{1}
$$
In a positively oriented basis the marked modulus for the dual
periods is $\tau=(-Q_{12}+i)/Q_{22}$. A rigorous enclosure proving
$0<2Q_{12}<Q_{11}<Q_{22}$ certifies that the oriented source is
not isomorphic to its mirror. Every such non-self-conjugate torus
admits a certificate of this kind after a finite refinement, choice of
integral basis and rational vertex adjustments. There is no uniform
bound on the refinement in this assertion.

**⟨1⟩1.** The piecewise Euclidean metric has the correct conformal
class, and the trial Gram matrix is exactly $B$.

**Proof.** The double of an equilateral triangle is a sphere with
its three labelled corners. Reflection across its sides exchanges
the faces and fixes the real circle in the normalization of the
three corners. Lifting its triangles by the word gives the
P3-TRIPLE cover away from corners. At local degree $l$ the cone
angle is $2\pi l/3$. A complex coordinate at the tip is the
$3/l$ power of the developed Euclidean coordinate with its cone
argument. This is the same root chart as for the cover. The
Dirichlet integral in two dimensions is unchanged by a conformal
factor, as the inverse metric and area multipliers cancel.
A closed edge cochain specifies affine primitives on faces agreeing
up to constants on common edges. On one equilateral triangle a
primitive with edge differences $p,q,r$ has squared gradient
integral $(p^2+q^2+r^2)/(2\sqrt3)$, by resolving its gradient
along two unit directions at angle $\pi/3$. Rescaling the triangle
leaves this formula unchanged. Sum on both sides of each edge and
polarize to obtain $B$.

**⟨1⟩2.** On the flat torus, the constant representative minimizes
the integral for every real combination of the two cochains.

**Proof.** Choose the constant form with the same periods. Subtract
it from the trial form. The difference is the differential of a
single-valued continuous function obtained by integration on the
triangulation, since all periods cancel and local affine primitives
agree up to constants. At cone points those primitives are continuous
and bounded with finite energy. The difference is orthogonal to
all constant forms by integration by parts on the flat torus with
small discs around the exceptional points removed. Edge contributions
cancel by continuity, and the small-circle contributions vanish
since the function is bounded and their flat lengths go to zero.
Thus the energy excess is the squared norm of the difference,
giving $Q\preceq B$.

**⟨1⟩3.** Integral periods with unit absolute intersection give a
basis, and imply (1).

**Proof.** In an oriented period basis of a torus the intersection
of two cohomology classes is the determinant of their periods,
as seen by integrating the wedge of the constant representatives.
Exact changes preserve the wedge integral by the same cancellation
as ⟨1⟩2, or by computing oriented areas of the affine triangles.
Thus integral periods with determinant $\pm1$ give an integral
basis. For the positively oriented dual periods $1,x+iy$ the
constant-form matrix is
$$
 \frac1y\begin{pmatrix}x^2+y^2&-x\\-x&1\end{pmatrix}
$$
by inversion of the Euclidean period metric and multiplication by
the area. This gives the stated modulus and unit determinant, the
latter also for the other orientation. The eigenvalues of
$B^{-1/2} Q B^{-1/2}$ are at most one with product $1/\det B$,
so each is at least that product. Subtract the midpoint of the
matrix bounds and apply the resulting operator norm bound to
$B^{1/2}e_1,B^{1/2}e_2$ to get the last inequality of (1).

**⟨1⟩4.** A determinant-one form with
$0<2Q_{12}<Q_{11}<Q_{22}$ has no orientation-reversing integral
isometry.

**Proof.** Write $a=Q_{11}, b=Q_{12}, c=Q_{22}$. The shortest
nonzero lattice vectors are exactly $\pm e_1$. With second
coordinate $\pm1$ the minimum is $c>a$ by $|b|<a/2$.
With larger second coordinate the completed square gives at least
$4(c-b^2/a)>a$. An orientation-reversing isometry, composed with
$-I$ if needed, would fix $e_1$ and send $e_2$ to $k e_1-e_2$
for an integer $k$. This forces $ka=2b$, impossible. A conformal
isomorphism to the mirror would induce just such an isometry by
Dirichlet invariance.

**⟨1⟩5.** Conversely a torus without mirror symmetry admits a
strict basis as in ⟨1⟩4.

**Proof.** Choose a shortest primitive vector for the first basis
element. Complete to a basis and add an integral multiple of the
first element to the second to get $|2b|\le a$, with $a\le c$ by
minimality. Negate the second vector if needed. Equality at $b=0$,
$2b=a$ or $a=c$ supplies respectively a sign flip, the reflection
$e_2\mapsto e_1-e_2$ fixing $e_1$, or the axis swap. All are integral
orientation-reversing isometries. Dualizing gives a linear
orientation-reversing isometry of the flat period lattice and hence
an isomorphism to the mirror. Thus all three inequalities are strict.

**⟨1⟩6.** Trial matrices in any fixed integral basis can approach
$Q$ arbitrarily closely.

**Proof.** Start with the two constant forms on the uniformizing
torus. In disjoint small flat coordinate discs about the finitely
many vertices, replace each local primitive by its value at the
centre inside radius $\rho$, interpolating smoothly in the annulus
to radius $2\rho$ with cutoff derivative $O(1/\rho)$. The change
has gradient bounded independently of $\rho$ since the original
linear increment is $O(\rho)$. Its squared norm is $O(\rho^2)$
and the periods are unaltered. At fixed $\rho$ the new primitives
are constant near each cone and smooth up to every equilateral
face boundary. Interpolate their vertex values linearly on repeated
midpoint subdivisions. Adjacent primitives still differ by constants
on the common edge. The gradient error on each small triangle is
bounded by a constant times mesh size times a bound on second
derivatives, by Taylor's formula and the fixed angles. Thus the
forms converge in squared norm at this fixed $\rho$. Send $\rho$
to zero after choosing sufficiently fine subdivisions. On each
finite mesh the interpolated edge cochains equal integral ones plus
vertex differences. For example subtract a real vertex potential
to set tree edges to zero, leaving integral fundamental cycle sums
on every other edge. Approximate the potential by rational numbers
as accurately as desired on this finite graph. This preserves
periods. The resulting matrices approach $Q$ and $\eta\to0$, so
the strict inequalities of ⟨1⟩5 are eventually certified by (1).

**⟨1⟩QED.** The finite enclosure follows from ⟨1⟩1–3. Steps
⟨1⟩4–6 give a sufficient certificate that exists for every torus
distinguishable from its mirror. Failure on one mesh is inconclusive.

## Scope

This tests the conformal class of the source after forgetting its
projection. The orientation of the period basis must be retained for
a signed modulus. The trial forms need no claim of discrete harmonicity
or numerical convergence to pass a **given** finite test (1).
