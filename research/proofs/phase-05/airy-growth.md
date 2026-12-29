# P5-AENT · Can a cut divisor fix the weighted Airy determinant?

[Register](../../dag.md) · [Divisor calibration](divisor.md) · Proposed

**Inputs.** Let $\mu$ be a locally finite complex Radon measure on
$\mathbb R$ with a specified $b>0$ and
$M_b=\int e^{-br}\,d|\mu|(r)<\infty$. Use the Airy contour
[P5-AICON](../../glossary.md) and ordinary trace-class conventions
[P5-FRED](../../glossary.md). Put
$$
 L_\mu(x,y)=\int\operatorname{Ai}(x+r)\operatorname{Ai}(y+r)\,d\mu(r),
 \qquad
 \mathcal D_\mu(s,a)=\det(I-a L_{\mu,s}),
 \quad L_{\mu,s}(u,v)=L_\mu(s+u,s+v),\quad u,v\ge0 .
$$
The Hilbert space is $L^2(\mathbb R_+,du)$, and $s,a$ are independent
complex numbers. Use the bilinear product displayed, even for complex
arguments. In counting conventions $a=1-\zeta$. Lebesgue measure
on $[0,\infty)$ recovers [edge](../../glossary.md#edge). For recovery
import [P5-DIV](divisor.md). There is no quantum state assumption.

**Output.** The kernel is entire in its two arguments and
$\mathcal D_\mu$ is entire in both variables. For $R\ge1$ and $|a|\le A$
one has
$$
 \sup_{|s|\le R}\log^+|\mathcal D_\mu(s,a)|\le C(1+R)^5 .
 \tag{1}
$$
With support bounded below by $-B$, $B\ge0$, the exponent can be
replaced by $3$. The constants may be taken uniform at fixed $b,A$
and upper bounds on $M_b$ and, for the improvement, $B$.
For every fixed $a$, the full complex zero divisor **in $s$** determines
the normalized scalar. For fixed $s$ its full divisor **in $a$** does
the same. An empty divisor is allowed. The orders in (1) are upper bounds.

**⟨1⟩1.** With $t>0$ the Airy function has representation and bound
$$
 \operatorname{Ai}(w)=\frac{1}{2\pi}\int_{\mathbb R}
 e^{(t+ik)^3/3-(t+ik)w}\,dk,\qquad
 |\operatorname{Ai}(w)|\le
 \frac{\exp(t^3/3-t\operatorname{Re}w+(\operatorname{Im}w)^2/(4t))}
      {2\sqrt{\pi t}} .
 \tag{2}
$$

**Proof.** Deform the oriented contour of DLMF (9.5.4) to the upward
line. On horizontal connectors at height $\pm Y$ with
$t\le x\le Y/\sqrt3$ the cubic real part is
$x^3/3-xY^2\le-8xY^2/9$, which dominates the linear term for fixed
$w,t$ as $Y\to\infty$. Complete the real Gaussian square. On bounded
imaginary strips each fixed derivative has the same exponential decay
in the real argument, by inserting powers of $-(t+ik)$.

**⟨1⟩2.** $L_{\mu,s}$ is trace-class entire in $s$. Uniformly for
$|\operatorname{Im}s|\le C_0$, it has trace norm $O(e^{-b\operatorname{Re}s})$.

**Proof.** Let $U_s$ have kernel $\operatorname{Ai}(s+u+r)$ from
$L^2(d|\mu|)$ to the half-line and $J$ be multiplication by
$d\mu/d|\mu|$. With $t=b/2$, (2) gives an integrable bound after
squaring and integrating over $u,r$ locally uniformly in $s$. The same
holds for derivatives, giving a Hilbert–Schmidt entire family.
$L_{\mu,s}=U_s J U_s^{\mathsf T}$ with transpose taken in the real
function coordinates. Its trace norm is bounded by $\|U_s\|_2^2$,
where $\|\cdot\|_2$ denotes Hilbert–Schmidt norm. The same estimates
without the $u$ integration give joint entireness of $L_\mu(x,y)$.
Trace-norm finite-rank approximation locally uniformly on compact
sets and determinant continuity give the asserted joint entireness of
$\mathcal D_\mu$. For example compress on both sides by increasing
finite-dimensional orthogonal projections converging strongly to the
identity and use compactness of the trace-norm image.

**⟨1⟩3.** For $|s|\le R$ there is an approximation $V_s$ to $U_s$ with
$$
 \|U_s\|_2\le e^{C_1 H},\qquad
 \|U_s-V_s\|_2\le e^{-(C_1+1)H},\qquad
 \operatorname{rank}V_s\le C_2(1+(H/t)^{3/2}+H).
 \tag{3}
$$
In the general case take $t=b/2$, $H=(1+R)^2$. In the lower bounded
case take $t=b/2+\sqrt{1+R}$, $H=(1+R)^{3/2}$.

> **⟨2⟩1.** In both cases the absolute integrand in (2), divided by
> $2\pi$ and with $w=s+u+r$, is at most
> $C e^{t^3/3+tR+R^2/(2t)}e^{-tu-tr-tk^2/2}$.
>
> **Proof.** Bound $k\operatorname{Im}s$ by $tk^2/2+R^2/(2t)$.
> In the lower bounded case $\int e^{-2tr}d|\mu|\le
> e^{(2t-b)B}M_b$. Thus the bound integrated first in $k$ and then
> in Hilbert–Schmidt norm is at most $e^{C_1 H}$ for $C_1$ sufficiently
> large. Enlarge $C_1$ to allow $e^{-tk^2/4}$ in place of
> $e^{-tk^2/2}$ as well.
>
> **⟨2⟩2.** Truncating to $u\le X=L H/t$ and
> $|k|\le Y=(L H/t)^{1/2}$ incurs norm error at most
> $e^{C_1 H}(e^{-L H}+e^{-L H/4})$.
>
> **Proof.** Use the exact exponential $L^2$ tail for $u$ and extract
> $e^{-tY^2/4}$ from the Gaussian tail in ⟨2⟩1.
>
> **⟨2⟩3.** Replacing only $e^{-iku}$ by its Taylor polynomial of
> degree $n-1$ on this rectangle costs at most
> $e^{C_1 H}(eXY/n)^n$ in norm.
>
> **Proof.** Taylor's integral remainder on the real axis is bounded
> by $(XY)^n/n!$. The factor removed has modulus one. Apply ⟨2⟩1.
> The resulting kernel is a sum of $n$ separated functions with
> $u$-factors $\mathbf1_{u\le X}e^{-tu}u^j$, $0\le j<n$.
>
> **⟨2⟩QED.** Choose $L$ sufficiently large in terms of $C_1$ and
> $n=\lceil 2eXY+L H\rceil$. Steps ⟨2⟩1–3 give (3), increasing $L$
> once more to absorb the sum of errors for $H\ge1$.

**⟨1⟩4.** The rank bound gives (1) and the cubic improvement.

**Proof.** Replacing the first $U_s$ by $V_s$ in ⟨1⟩2 costs at most
$e^{-H}$ in trace norm by (3). For $m$ the rank bound rounded up,
the singular values $\sigma_j$ of $L_{\mu,s}$ after the first $m$
therefore sum to at most $e^{-H}$. Indeed $\sigma_{m+j}$ is bounded
by the $j$th singular value of the error by rank approximation.
The exterior-power formula bounds the absolute determinant by
$\prod_j(1+A\sigma_j)$, by summing the products of singular values
of each exterior power. Thus
$$
 \log^+|\mathcal D_\mu(s,a)|
 \le m\log(1+A e^{2C_1 H})+Ae^{-H}.
$$
Here $m=O((1+R)^3)$ in general and $O((1+R)^{3/2})$ with a lower
support bound. A trace-norm estimate alone in this argument would
give only an exponential bound on the logarithm.

**⟨1⟩5.** The two scalar normalizations are intrinsic to this determinant.

**Proof.** In the $s$ variable the limit at real $+\infty$ is one,
with error $O_A(e^{-bs})$ by ⟨1⟩2 and determinant continuity.
Apply P5-DIV ⟨1⟩3–4 in one variable after translation by any real
nonzero-value point, available from the divisor. In the $a$ variable
the trace-class product is $\prod_j(1-a\lambda_j)$ over nonzero
eigenvalues with algebraic multiplicity, locally uniformly, by
P5-FRED (3.1). Equivalently $\mathcal D_\mu(s,0)=1$ in the ordinary
product convention. Value one alone would not fix a general entire
function of exponential type.

**⟨1⟩QED.** Steps ⟨1⟩1–4 give the claimed domain and uniform bounds,
and ⟨1⟩5 gives the two reconstructions. The assertion concerns the
limiting analytic model. It makes no claim of finite-time convergence
at complex cuts, of positivity for complex $\mu$, or of stable analytic
continuation from a real interval.
