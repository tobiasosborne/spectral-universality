# P6-CONE · Can spectral sums certify a whole interval of causal separation?

**Inputs.** A finite complex Borel measure $\lambda$ on the real frequency
axis with total variation at most $M<\infty$. Put
$f(t)=\int e^{it\nu}\,d\lambda(\nu)$. Fix $r>0$ in the same time units as
$t$. Compute from the spectrum, for $k=1,2,\ldots$,
$$
 G_k=\int e^{-\nu^2/(4k)}\,d\lambda(\nu),\qquad
 J_k=\int \frac{i\nu}{2k}e^{-\nu^2/(4k)}\,d\lambda(\nu).
$$
Use dimensionless cylinder time for [circle](../../glossary.md#circle).
A related continuous-parameter result for even wave kernels is
[Coulhon and Sikora, Theorem 3.4](https://arxiv.org/pdf/math/0609429#page=12).
No wave equation, sign, symmetry, or imported result is required here.

**Output.** $f(t)=0$ whenever $|t|<r$ if and only if for every integer
$k\ge1$
$$
    |G_k|\le M e^{-kr^2},\qquad
    |J_k|\le \frac M{\sqrt{\pi k}} e^{-kr^2}.                  \tag{1}
$$
Equivalently,
$\limsup_k(\max\{|G_k|,|J_k|\})^{1/k}\le e^{-r^2}$.
The exact largest such vanishing radius, including zero and infinity, is
the square root of minus the log of this limsup. Thus a discrete family
of scalar inequalities recovers a sharp support gap. A nonzero violation
can be certified at a finite frequency cutoff.

**⟨1⟩1.** With $g_k(t)=\sqrt{k/\pi}\,e^{-kt^2}$ one has
$G_k=\int g_k(t)f(t)\,dt$ and $J_k=\int t g_k(t)f(t)\,dt$.

**Proof.** Integrate the Gaussian Fourier transform and its first
derivative against $\lambda$. The absolute bounds for the iterated
integrals are $M$ and $M/\sqrt{\pi k}$.

**⟨1⟩2.** Vanishing implies (1), which implies the root bound.

**Proof.** Use $|f|\le M$. The two tails of $g_k$ starting at $r$ sum
to at most $e^{-kr^2}$ by shifting the positive half-line and bounding
$(r+t)^2\ge r^2+t^2$ there. Integrating $|t|g_k$ on the tails gives
$e^{-kr^2}/\sqrt{\pi k}$. Take roots.

**⟨1⟩3.** A finite complex measure $\gamma$ on $[0,1]$ whose moments
$m_j=\int u^j\,d\gamma(u)$ satisfy $\limsup |m_j|^{1/j}\le b<1$
vanishes on $(b,1]$.

**Proof.** Its Cauchy transform $C(z)=\int(z-u)^{-1}d\gamma(u)$ equals
$\sum_{j\ge0}m_j z^{-j-1}$ for $|z|>1$. The series is analytic for
$|z|>b$, and agrees with $C$ in both half-planes there by analytic
continuation. For a continuous compactly supported test function on
$(b,\infty)$ the integral against
$[C(x-i\epsilon)-C(x+i\epsilon)]/(2\pi i)$ tends to zero by uniform
continuation across its support. The same integral tends to the test
integral against $\gamma$, by Fubini and the approximate identity
$\epsilon/(\pi(x^2+\epsilon^2))$. This holds also for complex measures.

**⟨1⟩4.** The root bound implies vanishing on $(-r,r)$.

**Proof.** Push the two finite measures
$e^{-t^2}f(t)\,dt$ and $t e^{-t^2}f(t)\,dt$ forward by $u=e^{-t^2}$.
By ⟨1⟩1 their moments of order $k-1$ are
$\sqrt{\pi/k}\,G_k,\sqrt{\pi/k}\,J_k$. The root bound is unchanged
by the shift and this prefactor. Apply ⟨1⟩3 with $b=e^{-r^2}$.
On $0<t<r$ the map is one-to-one and the two pushforwards therefore give
$f(t)+f(-t)=0$ and $t(f(t)-f(-t))=0$ almost everywhere. Continuity
finishes the claim, including $t=0$.

**⟨1⟩5.** Omitting frequencies $|\nu|>L$ with $L\ge\sqrt{2k}$ costs at
most $M e^{-L^2/(4k)}$ and $M L e^{-L^2/(4k)}/(2k)$ respectively.

**Proof.** Both absolute multipliers are decreasing in $|\nu|$ on that
tail. Integrate the suprema. For point spectra with finitely many
frequencies per bounded range this gives finite sums. In the general
case the integrals on the compact band still need to be evaluated.

**⟨1⟩QED.** Steps ⟨1⟩2–4 prove the equivalences. The limsup belongs to
$[0,1]$ by ⟨1⟩1. Vary $r$ and use $-\log0=+\infty$. Any failed inequality
fails strictly for a fixed $k$, so ⟨1⟩5 eventually separates the two sides.

## Two failure modes

Testing only $G_k$ loses $f(t)=\sin t$ for every $k$, from atoms of
opposite sign divided by $2i$ at $\pm1$. Exactly this odd dependence
occurs in the ground expectation of the commutator of a two-level flip
at two times. Equal-time commutation alone is equally inconclusive.
A finite collection of **both** tests also cannot decide exact locality
in this scalar class. On a prescribed set of $m$ orders take $2m+1$
distinct real frequencies and any nonzero vector in the kernel of the
$2m$ linear tests. Rescale to unit variation. Its Fourier sum is entire
and cannot vanish on an interval, by the Vandermonde system at the origin.
No assertion is made that every such measure comes from local insertions.
