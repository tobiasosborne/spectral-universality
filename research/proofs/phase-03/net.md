# P3-NET · How many copies approximate a marked compact curve?

**Inputs.** Let $X$ be **any** connected compact Riemann surface of genus
$g\ge0$, with an oriented topological marking, finitely many distinct
ordered points and optionally holomorphic coordinate germs there. Fix
$r>0$ in [P3-distance](../../glossary.md#p3-distance). Use the flat
double triangle $Q$ of the square row of [P3-TORUS](torus.md) ⟨1⟩2
and the word equivalence [P3-TRIPLE](triples.md). Its quotient map
$P:\mathbb C/\mathbb Z[i]\to Q$ has orders $4,4,2$ over $0,1,\infty$.
Only the auxiliary metric on $Q$ is singular. See
[P3-RR](../../glossary.md#p3-rr) for Riemann–Roch and the Jacobian,
[P3-LAT](../../glossary.md#p3-lat) for the flat quotients and
[BR](../../glossary.md#br) for qualitative density.

For a **degree certificate**, present the marked source by a degree-$d$
meromorphic function $\pi:X\to Q$ with simple ramification (all
ramified points have index two), regular at the specified points. Require
all images of ramified and specified points to be off the three cone
points. Give a number $\rho>0$ such that at each ramified or specified
point $p$ there is a disc $U_p$ on which $\pi$ is an $e_p$th power
onto the embedded flat disc of radius $\rho$ centred at $\pi(p)$,
in local coordinates translated to the centre. Here $e_p=2$ or $1$.
Take disjoint closed source discs and cone-free target discs. **The target
discs need not be disjoint.** In the empty case any $\rho>0$ is allowed.
Such data always exist with $d=g+1$. Step ⟨1⟩7 details finite topological
input for producing the permutations. No assumption of computability
from unspecified real points of moduli is made.

**Output.** For **every** even $M\ge4$ with
$$
\kappa=\frac{2\sqrt2}{M\rho}\le\tanh r,
\qquad n=dM^2,\quad l=n/4,\quad R=2d+2g-2,                            \tag{1}
$$
one obtains an explicit deformation on the same marked surface to
$X_M$ and a degree-$n$ replica map $F_M:X_M\to Q$. The identity has
dilatation $\le(1+\kappa)/(1-\kappa)$, so $d_{\rm T}(X,X_M)\le r$.
The deformation is trivial near the specified points. Each may be
placed over any prescribed one of the three junctions, retaining its
label and its original holomorphic germ. The ordered passport is
$$
\begin{array}{c|ccc}
 &\#1&\#2&\#4\\ \hline
0      &2d&d&l-d\\
1      &0&0&l\\
\infty &0&2l-2R&R .
\end{array}                                                           \tag{2}
$$
There are no other lengths. In particular with $d=g+1$ and one common
sufficiently large even $M$, an arbitrary finite list in a fixed genus
can be approximated **in a single passport**. This gives a degree bound
$O(d(1+\rho^{-2}\coth^2 r))$ with absolute constants. A controlled
smooth metric and estimates for all marked curve families are in ⟨1⟩6.

**⟨1⟩1.** A certificate exists with the indicated degree.

> **⟨2⟩1.** For $g\ge1$ a general degree-$(g+1)$ line bundle $\mathcal L$
> has exactly two independent sections and no base point.
>
> **Proof.** By P3-RR the degree class space is a translate of a
> $g$-dimensional complex torus. Images of compact families of divisor
> sums parametrized by fewer than $g$ copies of $X$ have measure zero
> there, by the smooth Abel map and dimension. A degree-$k$ effective
> divisor $D_k$ is such a sum of $k$ points. Negative indices below
> give the empty family. Avoid
> $\mathcal L=K_X-D_{g-3}$ in additive divisor notation. Riemann–Roch
> then gives $h^0(\mathcal L)=2$. A base point $p$ would give
> $h^0(\mathcal L-p)=2$, hence $K_X-\mathcal L+p=D_{g-2}$ by
> Riemann–Roch. These bundles form another exceptional family of at most
> $g-1$ parameters.
>
> **⟨2⟩2.** Its pencil can be chosen simply ramified and regular at all
> specified points.
>
> **Proof.** An index at least three would give a fibre divisor
> $3p+D_{g-2}$ in the class $\mathcal L$. Ramification at any one fixed
> mark $x$ would give $2x+D_{g-1}$. These families also have fewer than
> $g$ parameters. Outside their finite union a basis gives the required
> map, of degree $g+1$ by the degree of a fibre. For $g=0$ take an
> isomorphism to the sphere. Postcompose by a Möbius map avoiding the
> finitely many forbidden incidences with the three cone points.
>
> **⟨2⟩QED.** The power charts at finitely many distinct source points
> give a common positive radius by shrinking. There are $R$ ramified
> points by Riemann–Hurwitz, also obtained by lifting a cell structure
> with all branch values as vertices.

**⟨1⟩2.** Multiplication by $M$ induces a sphere map $D_M$ by
$D_M P(z)=P(Mz)$. It has degree $M^2$, and the preimages of **each**
junction form a $1/(\sqrt2 M)$-net in the quotient flat distance.

**Proof.** Multiplication respects rotations and is unramified of
degree $M^2$ on the torus. In the root charts its quotient has local
index $e(Mz)/e(z)$ where $e$ is the stabilizer order at the indicated
torus point. In particular all critical values are among the three
junctions. For a chosen lift $v$ of a junction, the shifted lattice
$(v+\mathbb Z[i])/M$ has Euclidean covering radius $1/(\sqrt2 M)$.
Project a nearest point after lifting the desired centre. By (1) the
displacement is at most $\kappa\rho/4$, so each selected point within
a certificate disc is ordinary on $Q$.

**⟨1⟩3.** Move the image of each ramified point to a selected preimage
of $\infty$ under $D_M$. Independently move each specified point's image
to a selected preimage of its prescribed junction. This costs distortion
bounded by (1).

**Proof.** Choose a smooth radial cutoff $\chi$ on the unit disc equal
to one at radii $\le1/4$, zero at radii $\ge3/4$, with derivative norm
$\le4$. For example mollify a radial profile falling linearly from radius
$1/3$ to $2/3$ by a nonnegative smooth unit-mass kernel of radius $1/24$
with radial symmetry. In the centred flat coordinate on a target disc
let $\delta_p$ be the selected displacement. Postcompose $\pi|_{U_p}$
there by
$$
H_p(w)=w+\delta_p\chi(w/\rho).
$$
The perturbation has Lipschitz constant at most $\kappa<1$. The map
extended by the identity is bijective by the contraction theorem applied
to $w=y-\delta_p\chi(w/\rho)$, smooth with singular values in
$[1-\kappa,1+\kappa]$, and orientation preserving by the straight isotopy.
It fixes a collar of its disc. Use it **only on that source patch**.
The resulting smooth $\pi_M$ equals $\pi$ elsewhere and is a translation
of the flat output near each centre. Its degree stays $d$ by homotopy.
Use $\pi_M$ as conformal charts away from ramification and the original
power charts at the centres. These are compatible by the translations.
This defines $X_M$, with the original germs intact. The distortion of
the identity is bounded by the stated ratio in each of these charts,
including the unchanged centre neighbourhoods. No separation between
distinct critical values is used in this step.

**⟨1⟩4.** The map $F_M=D_M\pi_M$ has exactly the passport (2).

**Proof.** For even $M$, the three cone vertices of $Q$ all map under
$D_M$ to $0$, since their lifts are two-torsion. Their local indices
are $1,1,2$ respectively. All other preimages of $0$ have index four.
All preimages of $1$ have index four and all preimages of $\infty$
have index two. Now $\pi_M$ branches only above ordinary preimages
of $\infty$. Each of its $R$ simple points replaces two index-two
points of the composite by one index-four point. This gives (2) by
degree, including nonnegativity. The source remains connected and
oriented. The Belyi interpretation follows from P3-TRIPLE and
[SV](../../glossary.md#sv).

**⟨1⟩5.** The copy bound and the common passport hold for each stated
list. They also hold uniformly on any collection with a common lower
bound on $\rho$ and common $d,g$.

**Proof.** Round $\max(4,2\sqrt2\coth(r)/\rho)$ up to an even integer.
The identity has half log dilatation at most
$\operatorname{artanh}\kappa\le r$. Take the smallest certificate radius
of a nonempty finite list. Formula (2) then depends only on $d,g,M$.

**⟨1⟩6.** For any fixed smooth conformal metric $h$ on $X$ there are
explicit metrics $h_M$ of $X_M$ with
$$
(1-\kappa)^2 h\le h_M\le(1+\kappa)^2 h,\qquad
h_M\longrightarrow h\quad\text{in } C^\infty.
\tag{3}
$$
For any family of curves, extremal length changes by a factor between
$K^{-1}$ and $K$ with $K=(1+\kappa)/(1-\kappa)$.

**Proof.** On the transition annuli write $h=\sigma^2\pi^*|dw|^2$ and
take $h_M=\sigma^2\pi_M^*|dw|^2$. Elsewhere take $h_M=h$.
Translation makes this smooth even at the inner seam. The stretch bound
proves (3) and controls all lengths and areas. On each fixed annulus the
tensor difference is polynomial of degrees one and two in the displacement
components, with fixed smooth tensor coefficients obtained by differentiating
the cutoff. This gives the claimed convergence, with $O_{h,\pi,\rho,j}(1/M)$
in each fixed $C^j$ norm. For a conformal length density on the target
pull back its value and multiply by the largest stretch of the identity.
Lengths dominate the corresponding target lengths and area increases
by at most $K$ by change of variables. Take the supremum of squared
infimum length over area, then reverse the identity. This also applies
to curves with prescribed ends and to annular modulus by reciprocity.

**⟨1⟩7.** The procedure gives a finite word from a cut presentation
of the certificate.

**Proof.** Retain sheet transport of $\pi$ off the patch interiors,
the attaching maps of the power discs, and the original marking.
One can use flat polygonal boundaries between radii $3\rho/4$ and
$\rho$ in the target charts, lifted about each patch, since the maps
are unchanged there. Each patch now has the unique connected cyclic
cover of its polygon with its one branch value moved to the selected
point, or is degree one. Cut from that point to an edge and attach
$e_p$ copies in order using the stored boundary labels. Outside the
patches use the original transport. Thus only polygon cutting, sheet
continuation and the selected lattice points are needed after choosing
the presentation. More explicitly supply a finite subdivision of the
unchanged part into charts over polygons, with edge identifications and
any needed incidences, or a path-lifting oracle there. Such a subdivision
exists by cutting the target along the finitely many polygon edges and
through the remaining special values and lifting, subdividing further
to simply connected faces. Overlay the division grid, namely the inverse
image by $D_M$ of the two reflection chambers, drawn by straight lines
in the plane at scale $1/M$. The new branch values are grid vertices.
Follow two based generating loops in this subdivision, perturbed off
vertices and transverse to edges. Read the resulting permutations on
the $dM^2$ labels and use P3-TRIPLE ⟨1⟩1,5. Boundary sectors or a chosen
curve can be followed before minimizing. Ties in rounding may be broken
arbitrarily. In an interval implementation allow a small slack in (1)
to certify an acceptable grid point without deciding exact ties.

**⟨1⟩QED.** Existence is ⟨1⟩1, the distortion and passport are
⟨1⟩2–5, and ⟨1⟩6–7 give the controlled geometry and word construction.

## What this supplies

Every smooth marked conformal target can be approached without increasing
the list of local cycle lengths. In particular a separate microscopic limit
may be taken for each such word before $M\to\infty$. Even a full
$C^\infty$-continuous closed metric law can use (3) after Weyl conversion.
The analytic marking and extra point labels are retained by the construction.
Only the closed unmarked scalar is intrinsic to an undecorated overlap.
The original germ need not be the power coordinate of the final map.
The radius $\rho$ measures the conditioning of the chosen presentation.
It need not be controlled by the shortest geodesic for an arbitrary
choice of $\pi$. The copy bound does not count the cost of obtaining
the presentation, of converting a metric, or of estimating an amplitude.
