# P1-FRAME · Which metric does the vacuum at a junction select?

[Register](../../dag.md#p1-frame) · Proposed conditional implication

**Inputs.** Let $w$ be any finite word, $n\ge1$, with oriented branched
cover $f:X\to S^2$ from [P3-TRIPLE](../phase-03/triples.md) steps 2–3.
Allow disconnected sources. Use [circle](../../glossary.md#circle) and
the smooth closed law of [P4-frame](../../glossary.md#p4-frame).
Specifically assume a scalar Euclidean assignment with the following
properties on the pieces being used.

* Smooth closed amplitudes $Z$ are multiplicative, invariant under
  orientation-preserving isometry and conjugated on reversal. Write
  $S=Z(S^2,h_0)>0$ for the unit round sphere and
  $\mathcal Z(X,h)=Z(X,h)S^{-\chi(X)/2}$. The closed Weyl exponent
  is $L_h(u)=(c/24\pi)\int_X(|du|_h^2+R_hu)\,dA_h$ for the change
  $h\mapsto e^{2u}h$ with scalar curvature $R_h$.
* Cutting on circles with product collars gives Hilbert tensors with
  exact contraction on gluing and adjoints on reflection. Use a fixed
  isometric Hilbert identification at each circumference $2\pi\ell$.
  A flat cylinder of length $T\ge0$ there propagates by
  $e^{-TH/\ell}$ with $H=D-c/12$, $D=L_0+\bar L_0\ge0$ and simple
  nullspace of $D$. Rotations fix this nullspace pointwise.
  No boundary Weyl law or cone partition function is required.

These assumptions concern a proposed continuum theory, independently
of spin states. [JI](../../glossary.md#ji) fixes the interpretation of
the cover. [P1-BR2](../../glossary.md#p1-br2) §§3.1–3.3 and Appendix B
give related continuum conventions. Hilbert sewing and convergence
here are explicit hypotheses, stronger than formal expansion rules.

**Geometry.** Fix holomorphic coordinates $z_p$ zero at the ordered
junctions, real on the equator and with the ket above it, and disjoint
closed discs $|z_p|\le R_p$, $R_p>0$, inside the charts. Give the
punctured sphere a smooth conformal metric equal to
$|dz_p|^2/|z_p|^2$ on the discs and a little beyond. Interpolation of
logarithmic densities gives such a metric. Lift its restriction to the
exterior of the open discs. The circle over $p$ corresponding to a
cycle of length $\ell$ has circumference $2\pi\ell$.
Use $i$ to index these circles, with junction $p(i)$ and length
$\ell_i$ including fixed points, and let $b$ be their number.

Fill each by a smooth cap $C_\ell$. In $z_p=R_p \xi^\ell$ set
$t=\log|\xi|\le0$, $\theta=\arg\xi$ and use the metric
$\ell^2 e^{2q(t)}(dt^2+d\theta^2)$ with a fixed smooth real $q$ equal
to zero near $0$ and $t+\mathrm{const}$ near $-\infty$. This is smooth
at the centre and matches the collar. Denote the filled metric by $h'_w$
and the double of the cap by $d_\ell$ on a sphere. Use a fixed conformal
reference $h_X$ as in P4-frame, component by component. Write

$$
h'_w=e^{2u_w} h_X,\quad d_\ell=e^{2v_\ell}h_0,\quad
a_w=L_{h_X}(u_w),\quad k_\ell=L_{h_0}(v_\ell).
$$

Pullbacks by the chosen conformal identifications are implicit.
Such identifications are input or may be obtained by
[P4-UNIF](../../glossary.md#p4-unif). Define the scalar on the lifted
exterior by inserting one **unit vacuum** on every circle, with phase
fixed by the cap as proved below. Call it $A_w$. Write $1$ for the
one-sheet word.

**Output.** The cap determines a nonzero vacuum vector of norm
$S^{1/2}e^{k_\ell/2}$. In the induced phases $A_1>0$, and the normalized
exterior amplitude is

$$
\mathcal V_w(R):=\frac{A_w}{A_1^n}
 =G_w(R)\mathcal Z(X,h_X),\qquad
\log G_w(R)=a_w-\frac12\sum_i k_{\ell_i}
              -n(a_1-\tfrac32 k_1).                              \tag{1}
$$

For $0<R'_p\le R_p$ its exact change is
$\mathcal V_w(R')=\mathcal V_w(R)\prod_i(R'_{p(i)}/R_{p(i)})^{x_{\ell_i}}$,
where $x_\ell=c(\ell-\ell^{-1})/12$. Everything uses smooth metrics.
In particular the conversion in (1) is finite and positive even when
the desired complex scalar is zero.

**⟨1⟩1.** A cap state $\zeta_\ell$ has norm squared $S e^{k_\ell}$,
and $k_\ell=k_1+(c/3)\log\ell$.

**Proof.** Glue to its reflected cap. This gives exactly the double.
The Weyl law and the sphere value give the norm squared. The two
doubles differ by the scale $\ell^2$. Integrating scalar curvature
over a sphere gives $8\pi$, proving the last formula.

**⟨1⟩2.** Inserting a cylinder of length $T>0$ between the caps
multiplies the closed amplitude by $e^{cT/(12\ell)}$.

> **⟨2⟩1.** On one half of the original double the change in logarithmic
> metric density divided by two is $u(t)=q(t+a)-q(t)$ with
> $a=T/\ell$, extending $q$ by zero for positive arguments.
>
> **Proof.** Scale the original cap coordinate by $e^{-a}$. The added
> annulus $-a\le t\le0$ has length $T$ in the product metric. The
> other half is unchanged, and $u$ is constant $a$ near the centre
> of the scaled cap and zero near the seam.
>
> **⟨2⟩2.** Its Weyl exponent is $ca/12$.
>
> **Proof.** The curvature density in these coordinates is
> $-2q''(t)\,dt\,d\theta$. After angular integration the integral
> multiplying $c/12$ is
> $$
> \int_{-\infty}^0\big((u')^2-2q''u\big)\,dt
> =\int_{-\infty}^0\big(q'(t+a)^2-q'(t)^2\big)\,dt
>    -2[q'u]_{-\infty}^0=-a+2a.
> $$
> For the first integral on the right, truncate at a large negative
> lower limit and shift variables. The lost interval has length $a$
> and slope one. Retaining the boundary term at the centre matters.
>
> **⟨2⟩QED.** Apply the smooth closed law to steps 1–2.

**⟨1⟩3.** $\zeta_\ell$ spans the vacuum line.

**Proof.** By sewing, step 2 says
$\langle\zeta_\ell,e^{-TD/\ell}\zeta_\ell\rangle=\|\zeta_\ell\|^2$.
The spectral measure off zero must vanish, since there the multiplier
is strictly less than one. Apply simplicity and step 1. Set
$0_\ell=\zeta_\ell/\|\zeta_\ell\|$ for the unit vector. Two permitted
radial profiles at the same circumference give the same unit vector,
since gluing one cap to the reflection of the other is a sphere with
strictly positive real value. Root choices differ by a rotation.

**⟨1⟩4.** One has
$A_w=S^{-n/2}e^{a_w-\frac12\sum_i k_{\ell_i}}\mathcal Z(X,h_X)$.

**Proof.** By step 3 inserting the actual caps instead multiplies the
exterior scalar by $\prod_i S^{1/2}e^{k_{\ell_i}/2}$. The closed result
is $S^{\chi(X)/2}e^{a_w}\mathcal Z(X,h_X)$. Counting vertices, edges
and faces as in P3-TRIPLE gives $\chi(X)=b-n$, also for a union.
Division gives the assertion. For one sheet $b=3$ and
$\mathcal Z(S^2,h_0)=1$. This proves (1) with no unknown sphere value.

**⟨1⟩5.** The factor $G_w$ is independent of the metric interpolation
in the exterior and of the choice of radial profile. It is the same
for the reflected word with reflected data.

**Proof.** An exterior change supported away from the boundary gives
$n$ copies of the base Weyl integral on the cover. The same change on
the one-sheet surface cancels it in (1). For a profile change the
integral on each altered cap equals half the change of its double
exponent, hence also cancels. These statements use the Weyl cocycle
$L_h(u+v)=L_h(u)+L_{e^{2u}h}(v)$, obtained by substituting
$R_{e^{2u}h}dA_{e^{2u}h}=(R_h-2\Delta_hu)dA_h$ and integrating by
parts on a closed surface. Reflection preserves the real densities.
The scalar in (1) conjugates under the corresponding reflected gluing.
No orientation identification of a complex value is made.

**⟨1⟩6.** Shrinking the discs multiplies $G_w$ by
$\prod_i(R'_{p(i)}/R_{p(i)})^{x_{\ell_i}}$.

**Proof.** Keep the same cylindrical metric down to the smaller radii,
using step 5. Each cap acquires length $T_p=\log(R_p/R'_p)$.
The exponent calculation in step 2 is supported in that cap and
therefore changes $a_w$ by $\sum_i cT_{p(i)}/(12\ell_i)$.
Subtract $n$ copies of the one-sheet change and use
$\sum_{i:p(i)=p}\ell_i=n$. This proves the factor law even at a
zero of $Z$.

**⟨1⟩QED.** Steps 1–4 give the metric conversion and unit convention.
Steps 5–6 give its invariances and the exponents. The formulas are
identities at every finite degree, with no cutoff limit.

## Scope

This proves an ordinary closed-theory statement. Neither lattice
matching nor a physical boundary fixed point follows. The fixed smooth
frame is essential. For example, an extra area counterterm would change
the cap computation and is excluded here. A gravitational anomaly or
a spin theory would require additional choices before using (1).
