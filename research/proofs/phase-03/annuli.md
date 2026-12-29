# P3-ANNULI · Can finitely many replica annuli control a small disc replacement?

**Inputs.** Let $\mathbb D$ be the unit disc. Use standard collars as in
[P3-COLLAR](collar.md). An annulus has outer output and inner input.
In their holomorphic coordinates the two seams are unit circles.
Fill the inner one by an ordinary unit coordinate disc, called the
**temporary disc**. Its complex coordinate is $\xi$. This auxiliary
disc need not be a replica piece. The resulting disc with outer boundary
coordinate $\zeta$ is a cap. Given a holomorphic univalent function
$f$ on $|z|<R$ with $f(0)=0,\ f'(0)=1$, replace $f(\mathbb D)$ in
the plane by this cap, identifying $f(\zeta)$ along the seam. Use the
analytic collars to extend the transition. Uniformize the resulting
sphere fixing infinity, derivative one and constant term zero there,
by [P4-UNIF](../../glossary.md#p4-unif). Write
$$
W(w)=w+a/w+O(w^{-2})
$$
on the exterior in the original plane coordinate $w$. Write $I(\xi)$
for the uniformizing map in the temporary disc and its extension into
the annular collar.

**Output.** There exist absolute constants $R>10$, $0<\lambda<1/10$
and $\delta_0>0$ with this property. For **every** $\eta>0$ a finite
list of smooth standard-collared annuli suffices so that for any such
$f$, any $|b|\le\delta_0$ and any $\lambda/2\le s\le2\lambda$, one
choice satisfies
$$
 |a-b|<\eta,\qquad \tfrac12s\le |I'(0)|\le2s,\qquad |I(0)|\le 4.       \tag{1}
$$
The map $I$ is univalent on $|\xi|<R$. The **same** assertion holds
for any sufficiently close smooth approximations of the finite list
which retain the specified collars. In particular P3-COLLAR can
approximate the list simultaneously with any further finite library
of pieces. For all these replacements the remainders in $W$ and $W'$
are bounded by absolute constants times $|w|^{-2}$ and $|w|^{-3}$
respectively for $|w|\ge4$ (after subtracting the displayed terms and
their derivatives). These latter bounds also apply to any terminal cap
with an analytic outer seam, with no control of its coefficient other
than $|a|\le4$.

**⟨1⟩1.** There are uniform exterior bounds, and the normalized inputs
$f$ are uniformly as close to identity in $C^2(|z|\le3)$ as desired
by choosing $R$ large.

**Proof.** For a univalent expansion
$W=w+a_0+\sum_{j\ge1}a_j w^{-j}$ on $|w|>b_0$, the area enclosed by
the image of $|w|=t>b_0$ is
$\pi(t^2-\sum_{j\ge1} j|a_j|^2 t^{-2j})$ by integrating
$\bar W\,dW/(2i)$. Hence
$\sum j|a_j|^2 b_0^{-2j-2}\le1$ by nonnegativity and a decreasing
limit in $t$. For $1/f(1/w)$ take $b_0=1/R$. It omits zero at finite
$w$, so the image of the circle at $2/R$ surrounds zero (the exterior
contains infinity). Its distance from $a_0$ is bounded by $4/R$ by
the coefficient bound, hence $|a_0|\le4/R$. Substituting back gives
$f(z)=z+O(1/R)$ uniformly on $|z|\le4$ for large $R$, and then
the required derivative bounds by Cauchy. Thus $f(\overline{\mathbb D})$
lies inside radius two. Apply the same area estimate with $b_0=2$ to
the exterior of **any** cap replacement, and sum the resulting geometric
majorants for $|w|\ge4$.

**⟨1⟩2.** A normalized smooth quasiconformal comparison of the plane
which is conformal outside radius four has quantitative continuity
away from the support of its Beltrami differential.

**Proof.** Write $H(z)=z+q(z)$ with $q(z)=O(1/z)$ at infinity,
$H_{\bar z}=\mu H_z$, $\|\mu\|_\infty\le k<1$. Integrating the
Jacobian of $q$ on expanding discs gives
$\|q_z\|_2=\|q_{\bar z}\|_2$, since the boundary term tends to zero
by the exterior Laurent expansion. Hence
$$
\|q_{\bar z}\|_2\le k(4\sqrt\pi+\|q_z\|_2)
 \le k\,4\sqrt\pi/(1-k).
$$
For two comparisons use the equation for the difference and the
same Jacobian identity to bound the $L^2$ norm of the difference
of their $\bar z$ derivatives by
$4\sqrt\pi\,\|\mu_1-\mu_2\|_\infty/(1-k)^2$.
The whole-plane Cauchy–Pompeiu formula represents $q$ by the Cauchy
transform of $q_{\bar z}$, since the boundary term vanishes. Thus
on any set a positive distance from its support we control $q$ and
its derivatives by that $L^2$ bound, with constants depending on the
distance and derivative order. The coefficient at $1/z$ is bounded by
the same estimate using the integral of $q_{\bar z}/\pi$. For differences
use the union of supports. These bounds require no derivative control of
the Beltrami differentials.

**⟨1⟩3.** For the ideal caps, the first coefficient can range over a
fixed neighbourhood of zero, regardless of the incoming normalized
shape $f$.

> **⟨2⟩1.** For $|c|\le1/8$ take the outer boundary of a planar
> disc to be
> $$
> Z=B_c(\zeta)=\zeta+c/\zeta,\qquad|\zeta|=1.
> $$
> This gives an analytic parametrization, and at $f={\rm id}$ the
> normalized exterior is exactly $B_c$.
>
> **Proof.** Equality of two images under $B_c$ forces the arguments
> equal or their product equal to $c$. It is univalent on
> $|\zeta|>1/2$. The boundary has distance at least $7/8$ from zero
> and surrounds it. The displayed chart on the exterior and identity
> in the planar disc therefore realize the normalized uniformization.
>
> **⟨2⟩2.** In this $Z$ plane compare the ideal sewing to the one
> with general $f$ by identity on the inside and by the map
> $\zeta\mapsto\zeta+\chi(\zeta)(f(\zeta)-\zeta)$ on the exterior
> before its new uniformization. Here $\chi$ is fixed, smooth and
> one near $|\zeta|\le1$, zero at $|\zeta|\ge2$. The normalized
> comparison $H_{f,c}$ is conformal near the cap and at infinity.
> As $R$ increases its first Laurent coefficient tends uniformly to
> zero and it tends to identity with derivatives on $|Z|\le1/2$.
>
> **Proof.** By ⟨1⟩1 the interpolated map extends to a diffeomorphism
> uniformly close to identity in $C^1$, equal to $f$ on the unit disc.
> The inside and outside prescriptions match analytically in the
> sewing coordinates. The new uniformization is conformal, so the
> comparison's Beltrami differential in the $Z$ plane is just the
> exterior interpolation differential transported by $B_c$, and zero
> elsewhere. Its supremum tends to zero uniformly and the support
> stays between radii $7/8$ and four. Apply ⟨1⟩2. This also shows that
> the comparison coefficient depends continuously on $(f,c)$ with
> $f$ in the $C^2$ topology on radius three. Indeed the inverse
> exterior charts vary continuously on the interpolation region,
> and the coefficient vanishes in a neighbourhood of its edges.
>
> **⟨2⟩3.** Choose $R$ once so that $|a(f,c)-c|<1/32$ and
> $|H_{f,c}'(0)-1|<1/8$, $|H_{f,c}(0)|<1$ throughout. Then
> $a(f,c)$ covers $|b|\le1/16$ as $c$ varies.
>
> **Proof.** Near infinity the new exterior map is
> $H_{f,c}\circ B_c$, so the difference of the first coefficients
> is the comparison coefficient. The estimates follow from ⟨2⟩2.
> For fixed $f,b$ the continuous map $c\mapsto b+c-a(f,c)$ sends
> the closed radius-$1/8$ disc into itself and has a fixed point.
>
> **⟨2⟩QED.** The coefficient range follows from ⟨2⟩1–3. Enlarging
> $R$ further preserves the estimates.

**⟨1⟩4.** A finite list suffices for (1) with uniform room for
perturbation of the annuli.

**Proof.** With this $R$ choose $\lambda>0$ small enough that
$4\lambda R<1/4$. For each ideal disc remove the circular inner disc
$|Z|<\rho$, with inner coordinate $\xi=Z/\rho$. Take a finite list
of $\rho$ in $[\lambda/2,2\lambda]$ such that some $\rho/s$ is
between $0.9$ and $1.1$ for each requested $s$. In each ideal
annulus the inner coordinate extends through $|\xi|\le 2R$.
Take product cylindrical metrics in the two disjoint collar coordinates,
including this inner extension, interpolating smooth conformal
densities in between. The ideal temporary filling has
$I(\xi)=H_{f,c}(\rho\xi)$ near zero. The $C^2$ closure on radius
three of the $f$ under consideration is compact by the uniform
bounds on a larger disc and Cauchy estimates. All comparison estimates
apply also there. Uniform continuity in ⟨1⟩3 now permits a finite
$c$-net realizing the coefficient requests with error $<\eta/2$
for this whole family. Take all pairs of list entries. The choice
of $\rho$ affects the next scale without changing the ideal outer cap.

For sufficiently close smooth metric approximations of this finite
list, with the smaller collars fixed through $|\xi|\le R$, the
comparison in the same ideal $Z$ plane has just one additional
Beltrami contribution from the perturbed annulus. Its norm tends
to zero, it vanishes on the temporary disc and is supported off
$|Z|<\lambda/2$. To see this, use the identity in the original piece
coordinates on the annulus and temporary disc, and the same exterior
interpolation as before. In the new uniformization the complex
dilatation on the annulus is that of its identity marking.
By ⟨1⟩2 the exterior coefficient, central value and central derivative
change arbitrarily little uniformly in $f$. In particular (1) holds
with $\delta_0=1/16$. The exact inner extension gives the asserted
univalence. It is important that the scale $\lambda$ was fixed before
asking for the coefficient accuracy $\eta$.

**⟨1⟩5.** These approximations can be made from one replica library.

**Proof.** Apply P3-COLLAR to this finite list together with the other
pieces at one common stage. The smaller collars there can contain any
preassigned closed subcollars with disjoint slightly larger product
extensions. Indeed take the Runge subannuli that far on both sides
of the doubled boundary, use the interpolation farther out, and keep
the interior critical patches disjoint from the prescribed subcollars.
The same reasoning permits finitely many specified interior points
outside those collars to be made vertices over chosen junctions.
In the perturbation of P3-COLLAR ⟨1⟩1 exclude at the fixed points
zero derivative and the three forbidden values, each a proper jet
condition. Apply the independent mark shifts of P3-NET ⟨1⟩3 there.
Require points and their fixed smaller patches in the unmodified
meromorphic interior, choosing the transition bands accordingly.
These shifts tend smoothly to identity at a sufficiently fine mesh
after the open approximations are fixed. The same holds for any
closed components by P3-NET. Thus a single stage can reach all the
fixed tolerances. The temporary disc itself is only a coordinate aid.
For a closed word terminate with a true disc piece of the library.

**⟨1⟩QED.** Steps ⟨1⟩1–3 give uniform outer control, ⟨1⟩4 decouples
coefficient accuracy from the next scale, and ⟨1⟩5 realizes the finite
choices by compatible replica pieces.

## Scope

All constants except the count, maps and degrees of the chosen pieces
are independent of the requested coefficient error. A new small
coefficient tolerance can require a larger finite alphabet. No
universality across unrelated environments of the boundary marking
is assumed. The estimate concerns the normalized exterior coordinate,
not the physical amplitude of an annulus.
