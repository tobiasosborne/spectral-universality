# P3-CORRECT · Can a holomorphic correction have an area-independent error?

**Inputs.** Let $h$ be a conformal metric with the chart guarantees
of [P3-BOUNDED](bounded.md) on a connected closed compact Riemann surface
$X$. Let $A$ be its area. Fix any integer $d\ge10^{24}A/\pi$,
$\lambda=\pi d/A$ and $H=\lambda h$. Use
[P3-Elliptic](../../glossary.md#p3-elliptic) for the smooth
kernel-image decomposition of self-adjoint elliptic operators on
a closed manifold. The scalar Laplacian is divergence of gradient.

**Output.** One can equip a degree-$d$ holomorphic line bundle $L$ with
a smooth Hermitian metric having the following properties. About every
centre there is a disc $|v|\le2000$ with $H=e^{2u}|dv|^2$ and a
holomorphic frame $e$ with squared norm $e^{-\phi}$, satisfying
$$
 |u|\le10^{-12},\quad |Du|\le10^{-12},\quad |K_H|<1/10,\quad
 \phi_{v\bar v}=e^{2u},\quad |\phi-|v|^2|\le10^{-4}.                   \tag{1}
$$
For any smooth $L$-valued $(0,1)$-form $\eta$ there is a smooth section
$q$ such that
$$
\bar\partial q=\eta,\qquad \|q\|_\infty\le10^5\|\eta\|_\infty .         \tag{2}
$$
The norm of $a\,d\bar v\otimes e$ here is $|a|e^{-u-\phi/2}$, and
that of $a e$ is $|a|e^{-\phi/2}$. The constants are simultaneous in
degree, genus, marks and the short lengths of the original metric.

**⟨1⟩1.** There is a metric on $L$ with the curvature condition of (1).

**Proof.** Take $L=\mathcal O(d p)$ at any $p\in X$, with its canonical
section vanishing to order $d$. Start with any smooth Hermitian metric
and in a holomorphic frame denote its squared density by $e^{-\phi_0}$.
Then $\Delta_H\phi_0$ is global since changes of frame add harmonic
functions. Its integral is $4\pi d$. Indeed the logarithm of the
canonical section's squared norm has distributional Laplacian
$4\pi d\,\delta_p-\Delta_H\phi_0\,dA_H$ as a measure, by the local
logarithmic singularity. Integrate against one. Since
$\operatorname{area}(H)=\pi d$, solve
$\Delta_H b=4-\Delta_H\phi_0$ by P3-Elliptic and the constant kernel.
Replace $\phi_0$ by $\phi_0+b$. Then $\Delta_H\phi=4$ as required.

**⟨1⟩2.** One can normalize local frames as in (1).

**Proof.** Use $v=\sqrt\lambda w$ in (1) of P3-BOUNDED. Integrating
the first derivative bound from $u(0)=0$ gives $|u|\le2\cdot10^{-15}$
on the indicated disc. Curvature is $-e^{-2u}\Delta_{\rm flat}u$
and the first two derivatives scale by $\lambda^{-1/2},\lambda^{-1}$.
Trivialize holomorphically on the disc. For the chosen point divisor
one uses the canonical section, dividing by a local $d$th power if the
zero is present. On this disc solve the ordinary zero-boundary Poisson
problem
$$
\Delta_{\rm flat}a=4(e^{2u}-1).
$$
The right hand side is bounded by $10^{-12}$. Comparing with
$\pm 10^{-12}(2000^2-|v|^2)/4$ gives $|a|\le10^{-6}$.
Since $\phi-|v|^2-a$ is harmonic, rescale the frame by the exponential
of a holomorphic function with half that real part. This gives (1).

**⟨1⟩3.** On $L$-valued $(0,1)$-forms the operator
$T=\bar\partial\bar\partial^*$ has an inverse satisfying
$\|T^{-1}\eta\|_\infty\le3\|\eta\|_\infty$.

> **⟨2⟩1.** In the chosen norm and area element,
> $$
> \bar\partial^*(a\,d\bar v\otimes e)
>    =-e^{-2u}(a_v-\phi_v a)e .
> $$
>
> **Proof.** Integrate by parts with weight $e^{-\phi}$ on differential
> coefficients and $e^{2u-\phi}$ on section coefficients. Consequently
> $T$ is self-adjoint elliptic with scalar principal part
> $-e^{-2u}\partial_{\bar v}\partial_v$.
>
> **⟨2⟩2.** For any smooth form $\xi$, one has
> $\|\xi\|_\infty\le3\|T\xi\|_\infty$.
>
> **Proof.** At a maximum of $|\xi|^2$ choose a holomorphic coordinate
> and frame with $u,\phi$ and their first derivatives zero at that
> point. A linear and a quadratic coordinate change normalize the
> metric to first order, and a holomorphic exponential normalizes the
> frame. Still $\phi_{v\bar v}=1$, $u_{v\bar v}=-K_H/4$ at this point.
> Write $\xi=a\,d\bar v\otimes e$. Apply $\partial_v\partial_{\bar v}$
> to $|a|^2 e^{-2u-\phi}$ and use nonpositivity at the maximum. This gives
> $$
> 2\operatorname{Re}(a_{v\bar v}\bar a)+|a_v|^2+|a_{\bar v}|^2
> \le(2u_{v\bar v}+\phi_{v\bar v})|a|^2.
> $$
> By ⟨2⟩1 the coefficient of $T\xi$ there is
> $-a_{v\bar v}+\phi_{v\bar v}a$. Its real pairing with $a$ is at
> least $(1/2+K_H/4)|a|^2>|a|^2/3$ for nonzero $a$, proving the estimate.
>
> **⟨2⟩QED.** The kernel vanishes by ⟨2⟩2. Apply P3-Elliptic to
> ⟨2⟩1 to obtain a unique smooth solution for every smooth $\eta$.

**⟨1⟩4.** The section $q=\bar\partial^*T^{-1}\eta$ satisfies (2).

**Proof.** Write $E=\|\eta\|_\infty$ and use a chart (1) about the
point in question. For any smooth complex function $f$ on a unit disc
centred at $p_0$ one has
$$
\left|f(p_0)-\int \psi(v-p_0) f(v)\,dx\,dy\right|
 \le2\sup |f_{\bar v}|,\qquad
\psi(z)=3(1-|z|^2)^2/\pi\quad (|z|\le1).
$$
Indeed the Cauchy–Pompeiu formula on each concentric circle bounds
the difference from its mean by twice the radius times the derivative
bound. Integrate the means against the normalized radial weight.
The weight vanishes at the boundary and $\int|\psi_v|<10$.

Apply this estimate to $\phi_v$ at every point of $|v|\le1$. Its
$\bar v$ derivative is bounded by two and $|\phi|\le5$ on $|v|\le2$.
Integration by parts in the mean gives $|\phi_v|\le54$. The
coefficient $a$ of $T^{-1}\eta$ has $|a|\le10E$ on $|v|\le1$
by (1) and ⟨1⟩3. Denote the coefficient of $q$ by $f$.
Then $|f_{\bar v}|\le3E$ on that disc by $\bar\partial q=\eta$.
In the mean centred at zero use ⟨2⟩1 of step ⟨1⟩3, integrating the
$a_v$ term onto $\psi e^{-2u}$. Its contribution is bounded by
$10E(20+1)$ and the other by $10E\cdot2\cdot54$. Adding $6E$
and returning to the bundle norm at zero gives (2) with room to spare.

**⟨1⟩QED.** Steps ⟨1⟩1–2 supply the metric and frames. Steps ⟨1⟩3–4
supply the correction. In particular any smooth section with small
$\bar\partial$ can be made holomorphic with uniformly small change
in value, by applying (2) and subtracting.

## Scope

This is a sup-norm estimate. It does not bound derivatives of the
correction for a rough right hand side. For holomorphic jets of the
corrected sections one can instead apply Cauchy's formula to boundary
values. The linear elliptic solves are geometric operations, not
measurements on the underlying spin system.
