# P1-SHAPE · What depends on the arc fractions, and what happens at a collision?

[Register](../../dag.md#p1-shape) · Proposed

**Inputs.** Use the smooth cap geometry of [P1-FRAME](frame.md)
for a fixed oriented word on $n\ge1$ sheets. Use $p,q,r$ for the
three ordered target positions on the equator of the unit round sphere.
Use positively oriented real local coordinates $z_p$ with derivative
of norm one there for the round metric. Write $d_{pq}>0$ for the
Euclidean **chord** distance on that sphere and put
$X_p=\sum_{i:p(i)=p} x_{\ell_i}$ for the **total** dimension at one
junction, $X=\sum_p X_p$. Use the positive $G_w$ of P1-FRAME
relative to the same smooth reference on the source under the
ordered Möbius identifications. The calculations with $G_w$ use
only its geometric definition and the Weyl cocycle. See
[JI](../../glossary.md#ji), §1 and §3.1, for the continuum distinction
between a twist and a partition function in a smooth frame.

For the microscopic statement use (1) of [P1-SEW](sewing.md) or
the same estimate supplied separately on the varying cuts.
Write $z_w=\mathcal Z(X_w,h_{X_w})$ for the source scalar.
The coordinate discs used in each comparison must be disjoint.
Assume, for the explicit powers only, common positive end scales of
the form
$$
 \frac{\lambda_{p,k,N}}{\lambda_{p,1,N}^k}
   =b_{p,k,N}\left(\frac{\epsilon_{p,N}}{R_p}\right)^{x_k},
 \qquad b_{p,1,N}=1,\qquad 0<\epsilon_{p,N}< R_p .
                                                                    \tag{1}
$$
This includes bounded drift and also more general positive
coefficients. The statement about the finite endpoint itself uses
only [replica](../../glossary.md#replica).

**Output.** There is $C_w>0$ depending on the word, $c$ and the
source reference, independent of the three positions, the radii and
higher coordinate jets, such that
$$
 G_w(R)=C_w\prod_p R_p^{X_p}
              \prod_{p<q}d_{pq}^{\,X_r-X_p-X_q} .               \tag{2}
$$
Here $r$ in each exponent is the third junction.
The product uses each unordered pair once. Consequently
$$
 W_N(w)=\left(\prod_i b_{p(i),\ell_i,N}\right)
   C_w \prod_p\epsilon_{p,N}^{X_p}
       \prod_{p<q}d_{pq}^{\,X_r-X_p-X_q}
       \, (z_w+\eta_{w,N}),\qquad |\eta_{w,N}|\le e_w,          \tag{3}
$$
where $e_w$ is the **normalized** error in P1-SEW (1). In particular
this three-point formula, including its collision powers, holds at
a vanishing scalar in the additive sense. Steps 5–7 give the scope
near and at a collision.

**⟨1⟩1.** The quotient $G_w/\prod_p R_p^{X_p}$ is independent of
the radii in fixed coordinates.

**Proof.** Shrink to common radii and apply P1-FRAME step 6.

**⟨1⟩2.** Replacing just one coordinate $z$ by $z'=z+O(z^2)$
leaves this quotient unchanged.

> **⟨2⟩1.** At a common sufficiently small radius $R$ one may
> arrange the two filled metrics to agree outside $|z|\le 3R$,
> and on each filled disc and its transition annulus their logarithmic
> ratio is $O(R)$ in $C^2$ in fixed rescaled root coordinates.
>
> **Proof.** Near a root point of index $\ell$ use
> $z=R\xi^\ell$. Then
> $\xi'=\xi(1+O(R\xi^\ell))^{1/\ell}$ with the analytic factor
> chosen near one. On $|\xi|\le 4^{1/\ell}$ this change differs
> from the identity by $O(R)$ with any fixed finite number of
> derivatives, by the Taylor expansion on a slightly larger disc.
> The fixed smooth positive cap metric extends by its cylindrical
> formula outwards. Composing it with this coordinate change gives
> the estimate up to and a little beyond both cap circles. On the
> base annulus $2\le |z|/R\le3$ interpolate the log density of the
> primed cylinder to that of the unprimed one by a fixed smooth
> cutoff in $z/R$. Their ratio differs from one by $O(R)$ in those
> coordinates. Lift this interpolation. All remaining exterior
> choices can agree by P1-FRAME step 5. The same construction
> works at length one.
>
> **⟨2⟩2.** The change in $\log G_w$ tends to zero as $R\downarrow0$.
>
> **Proof.** On each fixed rescaled patch the old metric has bounded
> area and curvature density, smooth and uniformly positive in a
> finite chart cover. The Dirichlet term for the change is $O(R^2)$
> and the curvature term $O(R)$. Sum over the finitely many copies
> and subtract $n$ times the same estimate at one sheet using the
> cocycle. The doubles are unchanged.
>
> **⟨2⟩QED.** The log difference is constant in $R$ by step 1 and
> vanishes in the limit by steps 1–2 of this subproof.

**⟨1⟩3.** A coordinate change $z'=a z+O(z^2)$ multiplies the
quotient by $|a|^{-X_p}$.

**Proof.** For the linear map the disc of radius $R$ in $z'$
has radius $R/|a|$ in $z$. The product metric is unchanged and
the normalized cap charts differ only by rotation. Use steps 1–2.

**⟨1⟩4.** Equation (2) holds.

**Proof.** A Möbius transformation taking one ordered triple to
another pulls back the new charts with linear magnitudes equal to
its spherical stretches $a_p>0$. By step 3 the quotient changes by
$\prod a_p^{-X_p}$. For a fractional linear map $\phi$ on the
round sphere the chord distances change by
$d'_{pq}/d_{pq}=(a_p a_q)^{1/2}$. Indeed insert $\phi$ into
$2|z-w|/\sqrt{(1+|z|^2)(1+|w|^2)}$ and use the spherical derivative
$|\phi'(z)|(1+|z|^2)/(1+|\phi(z)|^2)$, extending by continuity at
infinity. The two incident pair exponents at $p$ in (2) sum to
$-2X_p$, giving the same multiplier. Ordered triples of the given
cyclic orientation are related by a hemisphere-preserving Möbius
map. The ratio is thus a fixed positive number $C_w$.

**⟨1⟩5.** The collision exponent $X_r-X_p-X_q$ is nonpositive.
For $c>0$ it vanishes precisely when the two colliding permutations
have disjoint supports. Otherwise it is at most $-c/36$, sharply.

**Proof.** Write $a,b$ for the two permutations in cyclic order,
so the third has the cycle type of $ab$. Split into common orbits.
On a degree-$d$ orbit let $k$ count the cycles of $ab$ and
$g$ be the genus. Put $r_\sigma=\sum_\gamma(|\gamma|-1)$ and
$\delta_\sigma=\sum_\gamma(1-1/|\gamma|)$ for a permutation.
In units of $c/12$ its dimension is $r_\sigma+\delta_\sigma$.
The difference for $a,b$ minus $ab$ equals
$$
 k-2+2g+\sum_{\gamma\subset ab}|\gamma|^{-1}
                  +\delta_a+\delta_b ,
$$
by $r_a+r_b=d-2+2g+k$ from the Euler count of
[P3-TRIPLE](../phase-03/triples.md). An orbit where one acts
trivially contributes zero. If both act nontrivially,
$\delta_a,\delta_b\ge1/2$. This gives at least one for $k\ge2$.
For $k=1$ the case $d=2$ cannot occur with both active.
For $d\ge3$ use
$\delta_\sigma\ge r_\sigma/(r_\sigma+1)$, by bounding each cycle
length above by $r_\sigma+1$. The sum $r_a+r_b\ge d-1$ with
both at least one gives
$\delta_a+\delta_b\ge 1/2+(d-2)/(d-1)$ by monotonicity and
concavity of $t/(t+1)$. Thus the difference is at least
$1/2-1/(d(d-1))\ge1/3$. Two transpositions sharing one letter
on three sheets attain $1/3$. Disjoint support is equivalent to
one permutation acting trivially on each common orbit. At $c=0$
all dimensions vanish.

**⟨1⟩6.** The separated limit, followed by bringing two cuts together,
has the power in (3). For a joint limit it suffices to have $e_w\to0$
in the moving frame. At a collapsed arc the algebra instead uses
the product of the two consecutive relative permutations.

**Proof.** Multiply (2) by the scales (1) in P1-SEW. At fixed
distinct points the remaining normalized error tends to zero.
Then when $p,q$ approach with $r$ away, the two other distance
factors tend to $d_{pr}^{-2X_r}$ evaluated at the limiting position.
For a simultaneous limit the same multiplication is exact with the
stated error. For example a bound on $W_N/L_w-\mathcal V_w$
needs division by the **moving** $G_w$ in (2). The discs must
remain disjoint and the norm estimates must still hold.
If the intermediate arc has Hilbert dimension one, its permutation
drops out of the defining contraction. The two remaining permutations
differ by $\sigma_{\rm prev}^{-1}\sigma_{\rm next}$, the product
after cancellation of the intermediate one. In Schmidt bases on
the remaining two arcs, each cycle of length $k$ contributes
$\operatorname{Tr}\rho^k$ for either marginal $\rho$.

**⟨1⟩7.** At every finite size,
$\operatorname{rank}\Omega_N\le\min(d_A,d_B,d_C)^2$ for the
three arc Hilbert dimensions. Thus bounded dimension on **any**
shrinking arc along a subsequence precludes convergence of all
rectangular ratios to an infinite-rank thermal state. At dimension
one the ratios are identically one.

**Proof.** By [R1](../replicas.md) step 1,
$$
 F_{hu,vw}=\sum_{i,j=1}^{d_B}
  \left(\sum_z\overline{\psi_{hiz}}\psi_{ujz}\right)
  \left(\sum_s\psi_{siv}\overline{\psi_{sjw}}\right).
$$
This is a sum of $d_B^2$ outer products. The other two bounds are
the row and column counts. The rank equals that of $F^\dagger F$.
If ranks are bounded pass to a subsequence of the padded probability
lists converging in a fixed simplex. All limiting moments are then
those of a finite-rank state. They identify the positive spectrum
uniquely since $\sum p_j\delta_{p_j}$ is a measure on $[0,1]$
whose polynomial moments are those traces starting at order one.
Uniform polynomial approximation gives uniqueness. A rank-one
density has every moment one.

**⟨1⟩QED.** Steps 1–4 give the exact position dependence. Steps 5–7
prove the sharp collision inequality, the ordered and conditional
joint limits, and an independent microscopic obstruction. No
estimate extrapolates (3) through coincident points with a fixed
number of sites between cuts. Fixed-word convergence alone has
no such implication.
