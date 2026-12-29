# P3-LOW · What degree does degeneration force on every replica map?

**Inputs.** Let $X$ be a connected compact conformal surface of genus
$g$ with $k$ distinct ordered points $P$. Require their images on
the approximating surface to be selected **vertices** over junctions,
including possible unramified vertices. Use
[P3-distance](../../glossary.md#p3-distance) at tolerance $r\ge0$,
[P3-TRIPLE](triples.md) and [P3-MCM](../../glossary.md#p3-mcm)
for uniformization and the annulus characterization of quasiconformality.
When $b=2g-2+k>0$, equip $X\setminus P$ with its complete hyperbolic
metric of curvature $-1$. Take each unoriented primitive closed geodesic
of length $\ell<1/400$ once. Write
$$
\mathscr L(X,P)=
\begin{cases}
 b+\sum_{\ell<1/400}1/\ell,& b>0,\\
 1+\operatorname{sys}(X)^{-2},&g=1,\ k=0,\\
 1,&g=0,\ k\le2 .
\end{cases}                                                          \tag{1}
$$
In the second line the metric is flat of area one. There is no physical
hypothesis and no bound on local branching.

**Output.** Every approximating replica map of degree $n$ obeys
$$
n\ \ge\ \tfrac14 e^{-2r}\mathscr L(X,P),\qquad
n\ge\max(2g+1,b).                                                       \tag{2}
$$
More generally for any finite disjoint open annuli $A_j$ on $X\setminus P$
whose core circles are neither null nor peripheral there,
$$
n\ \ge\ \frac{2 e^{-2r}}{3\sqrt3}\sum_j\operatorname{mod}(A_j).         \tag{3}
$$
This includes marked collisions separating at least two points on
either side. The estimate uses all simultaneous collars additively.

**⟨1⟩1.** With the metric lifted from the double of the unit equilateral
triangle, a non-null nonperipheral loop on the punctured replica source
has length at least $1/\sqrt3$.

**Proof.** This double with its three power charts is a genus-zero
Riemann surface. Place its ordered vertices at the three junctions
by conformal identification. The two copies have the same continuous
barycentric functions, each $2/\sqrt3$-Lipschitz in the path metric.
At a starting point some barycentric coordinate is at least $1/3$.
A loop shorter than $1/\sqrt3$ stays where this coordinate is positive
since the distance along its shorter arc from the starting point is
less than $1/(2\sqrt3)$. This open star downstairs is a disc containing
only one junction. Each component of its inverse image is a disc
containing just one vertex by P3-TRIPLE ⟨1⟩2, hence at most one mark.
A simple core circle in such a disc would be null or peripheral.
For arbitrary loops the same argument gives the lower bound outside
classes of powers of peripheral loops, the meaning of nonperipheral
here. The lifted metric is conformal off finitely many vertices and
has integrable area at every vertex.

**⟨1⟩2.** Inequality (3) and the topological bound hold.

**Proof.** Transfer the annuli by a quasiconformal homeomorphism with
$K$ arbitrarily close from above to $e^{2r}$ or smaller. Each image
annulus has modulus at least $\operatorname{mod}(A_j)/K$. In a flat
conformal cylinder of circumference one and that height, every
horizontal circle has lifted length at least $1/\sqrt3$ by ⟨1⟩1.
Integrating the squared density first around the circles gives area at
least the height divided by three, by Cauchy–Schwarz. Lines through
cone points may be discarded. Sum over the disjoint annuli, using
total lifted area $n\sqrt3/2$, and pass to the infimum. The number of
vertices is $n+2-2g$ by P3-TRIPLE ⟨1⟩3. It is at least three and at
least $k$.

**⟨1⟩3.** For $b>0$ the regions in the hyperbolic quotient where
$2\operatorname{inj}<\epsilon=1/100$ are disjoint embedded cyclic
collars and cusp regions. Around a primitive geodesic of length
$\ell<\epsilon$ the region is
$$
 |u|<w_\ell,\qquad
 \cosh w_\ell=\frac{\sinh(\epsilon/2)}{\sinh(\ell/2)},\qquad
 du^2+\ell^2\cosh^2u\,d\theta^2,\quad \theta\bmod1.                  \tag{4}
$$
At a cusp it is $y>1/(2\sinh(\epsilon/2))$ in
$(dx^2+dy^2)/y^2$, $x\bmod1$.

> **⟨2⟩1.** Two nonidentity deck transformations moving the same
> point by less than $\epsilon$ belong to a common cyclic subgroup.
>
> **Proof.** Move that point to $i$ and use real determinant-one
> matrices with trace at least two, possible since a deck group acts
> freely. For $A$ the squared Frobenius norm
> $\|A-I\|_F^2=2\cosh d(i,Ai)+2-2\operatorname{tr}A$ is below
> $(0.011)^2$ by the half-plane distance formula. Starting with the
> other matrix $B$, iterate $B\mapsto[A,B]$. In operator norm the
> distance to identity after a step is at most
> $2\|A-I\|\|B-I\|/(1-0.011)^2$, by expanding $AB-BA$.
> Thus the iterates enter identity by discreteness. If $[A,B']$
> commutes with $A$, then $B'A(B')^{-1}$ commutes with $A$ as well.
> In the hyperbolic case $B'$ preserves the endpoints of the axis
> and cannot swap them since that would be an order-two motion.
> In the parabolic case it fixes the cusp and cannot dilate there
> since conjugating the parabolic translations would produce arbitrarily
> small nonidentity elements. In either case it commutes with $A$.
> Descend the iteration. The corresponding centralizer in the deck
> group is a discrete subgroup of translations along an axis or of
> horocyclic translations, hence cyclic.
>
> **⟨2⟩2.** The short-displacement regions have the stated shapes.
>
> **Proof.** For a primitive hyperbolic translation use the half-plane
> action $z\mapsto e^\ell z$ and distance $u$ normal to its axis.
> The distance moved satisfies $\sinh(d/2)=\cosh u\,\sinh(\ell/2)$.
> This follows directly by substituting the dilation in the distance
> formula, with $\cosh u=|z|/\operatorname{Im}z$. Coordinates
> $z=e^{\ell\theta}(\tanh u+i/\cosh u)$ give (4). For $z\mapsto z+1$
> the displacement satisfies $\sinh(d/2)=1/(2y)$. Powers move points
> at least as far as the respective generators. Step ⟨2⟩1 implies
> disjointness for different maximal cyclic groups. Their normalizers
> equal those groups by the same endpoint argument. Thus these are
> embedded quotients, in particular the short geodesics are simple.
>
> **⟨2⟩3.** There is one cusp for each puncture, with the conformal
> compactification filling its end, and the total hyperbolic area is
> $2\pi b$.
>
> **Proof.** Uniformize by the disc using P3-MCM. On a punctured
> coordinate disc the metric is bounded above by its complete cusp
> metric by Schwarz's lemma on universal covers. In particular small
> peripheral loops have length tending to zero. Their nontrivial deck
> element must be parabolic. Conversely the embedded cusp ends leave
> every compact set since injectivity radius tends to zero there and
> so approach punctures. For clarity, sufficiently small punctured
> neighbourhoods lie in the same cusp by the short loops, and the
> embedded horocycles are simple, hence wind once about the puncture.
> The standard coordinate $\exp(2\pi i(x+iy))$ fills each end by
> removability in both conformal charts. Truncate these cusps at large
> $y$ and apply Gauss–Bonnet. The boundary curvature has modulus one
> and its total length tends to zero, proving the area formula.
>
> **⟨2⟩QED.** The cyclic argument and the two coordinate calculations
> ⟨2⟩1–3 prove the assertions.

**⟨1⟩4.** Formula (2) follows.

**Proof.** If $\ell<1/400$ then $w_\ell>1$ by (4).
The subcollar $|u|<1$ has modulus
$\ell^{-1}\int_{-1}^1 du/\cosh u>1/\ell$ by changing vertical
coordinate. There are finitely many such collars since the full
collars have area $2\ell\sinh w_\ell$ bounded uniformly below by (4)
and the total area is finite. Use (3) and
$2/(3\sqrt3)>1/3$, together with $n\ge b$.
For the unmarked flat torus slit along a shortest primitive geodesic.
The complementary cylinder has modulus $1/\operatorname{sys}(X)^2$
by area one, so the same comparison applies. For the remaining spheres
use $n\ge1$.

**⟨1⟩QED.** Steps ⟨1⟩1–2 give the annulus test, ⟨1⟩3–4 its intrinsic
form.

## Scope

The lower bound concerns representation by one cover, without
preassigned auxiliary measurements. An unmarked experiment can be
tested with $P$ empty. If a desired additional label may be placed
anywhere on the final curve instead of at a vertex, the corresponding
puncture restriction cannot be used in ⟨1⟩1.
