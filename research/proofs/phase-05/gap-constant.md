# P5-CONST · What is the normalized higher Airy large-gap constant?

[Register](../../dag.md) · [Phase](gap-phase.md) · [Matching](gap-matching.md) · [Variations](gap-derivatives.md) · Proposed

**Inputs.** Use [P5-GFUN](gap-phase.md), [P5-GAPDER](gap-derivatives.md)
and [P5-RH](two-lines.md) with unit amplitude and real times, and
[P5-DIK](../../glossary.md) Theorem 1 for the ordinary Airy constant.
Write $Q(v)=\sum_{j=1}^n {2j\choose j}t_j v^j$ with positive highest
nonzero time, $s=-x$, $Q(y)=x$ on the large positive branch and
$T=x\sqrt y$. Let $\zeta_{\rm R}$ denote the Riemann zeta function.
The determinants are real positive with unit normalization at the
right end. Higher-order constants and powers are **not** imported.

**Output.** For $T\to\infty$ in the two regimes of P5-GFUN,
$$
 \boxed{\displaystyle
 \log D(-x;\mathbf t)=
 -\frac12\int_0^y (x-Q(v))^2\,dv
 -\frac1{12}\log Q'(y)-\frac18\log y
 +\zeta_{\rm R}'(-1)+O(T^{-1}) .}
 \tag{1}
$$
This is uniform on the full nonnegative simplex of scaled weights
including degeneration of the highest time, and on compact real
lower deformations with fixed positive leading time. For the signed
factors with the positive amplitude in P5-GFUN,
$$
 \log D_\pm(-x)=
 \tfrac12\log D(-x)
 \ \pm\ \tfrac12\int_0^y\sqrt v\,Q'(v)\,dv
 \ \pm\ \tfrac14\log 2+O(T^{-1}).
 \tag{2}
$$
For the pure $n$th member, $t_n=1$ and all lower times zero,
$B_n={2n\choose n}$ and
$$
 \begin{split}
 \log D(-x)={}&
 -\frac{n^2 B_n^{-1/n}}{(n+1)(2n+1)}\,x^{2+1/n}
 -\frac{2n+1}{24n}\log x\\
 &+\zeta_{\rm R}'(-1)+\frac{\log B_n}{24n}
 -\frac{\log n}{12}+O(x^{-1-1/(2n)}).
 \end{split}
 \tag{3}
$$
The log power in (3) conflicts for $n>1$ with
[P5-CCG](../../glossary.md#p5-ccg) **arXiv v2**, Theorem 1.4
(1.14)–(1.15), which prints $-1/2$. This is a proposed correction.
The discussion after the proof locates the comparison in that version.

**⟨1⟩1.** With $\mathcal F,\mathcal B$ of P5-GAPDER (1), the
function
$$
 K(x,\mathbf t)=\log D(-x;\mathbf t)+
                 \mathcal F(x,\mathbf t)+\mathcal B(y)
$$
has a limit $C(\mathbf t)$ as $x\to\infty$ for each fixed allowed
$\mathbf t$, with $|K-C|\le C_0/T$ in the stated uniform regimes.

**Proof.** By P5-GAPDER (2),
$|\partial_x K|\le C_0/(x^2\sqrt{y(x)})$. In either regime
$y(u)\ge y(x)>0$ on $u\ge x$ for sufficiently large $T$ in
the first or sufficiently large $x$ in the second. In the first,
the weights remain in the simplex and $T$ increases along that
whole ray even if a coefficient is very small. In the second the
large branch and compact-family estimates apply on the whole
remaining ray. Integrate the derivative estimate from $x$ to
infinity with this common lower bound on $y$.

**⟨1⟩2.** At fixed $t_n>0$ the limit is independent of every
lower time.

**Proof.** Join two lower-time vectors by a finite line segment.
On this compact path $y\asymp x^{1/n}$,
$Q'(y)\asymp y^{n-1}$ and $Q''(y)=O(y^{n-2})$ for $n\ge2$.
Implicit differentiation gives
$\partial_{t_j}y=-B_j y^j/Q'(y)$ and thus
$\partial_{t_j}\mathcal B=O(y^{j-n})$ for $j<n$.
P5-GAPDER (3) bounds the remaining derivative of $K$ by
$O(y^j/x)=O(y^{j-n})$. Integrate on the segment at fixed $x$
and take $x\to\infty$. The difference of the limits vanishes.
The statement is vacuous for $n=1$.

**⟨1⟩3.** At fixed degree the limit is independent also of the
positive leading coefficient.

**Proof.** For $a>0$ put $\widetilde t_j=a^{-(2j+1)}t_j$.
In P5-GFUN (1), rescaling the spectral line and using line
independence gives $\widetilde f(u)=a f(au)$. Unitary dilation
on the half-line gives $\widetilde D(-x)=D(-ax)$.
Moreover $\widetilde Q(v)=a^{-1}Q(v/a^2)$ and
$\widetilde y(x)=a^2 y(ax)$. Change variables in the integral
in $\mathcal F$. The log shifts in $\mathcal B$ are
$-(3/12)\log a+(2/8)\log a=0$. Hence
$K(x,\widetilde{\mathbf t})=K(ax,\mathbf t)$. Steps ⟨1⟩2 and
this scaling relate all vectors of the same top degree.

**⟨1⟩4.** The constants for any degree and degree one coincide.

**Proof.** For $n>1$ take $t_1=1$, $t_n=\epsilon\in[0,1]$,
all other coefficients zero. For fixed $x>0$ the determinant
depends continuously on $\epsilon$ down to zero. On the fixed
upward line of P5-RH the cubic supplies Gaussian decay and the
real part of the additional exponent before multiplication by
$\epsilon$ is bounded above, since its leading real term in
the imaginary coordinate is negative of even degree. Dominated
convergence in the integral, with the half-line factors
$e^{-b(u+v)}$, gives Hilbert–Schmidt convergence for the Hankel
operators and trace-norm convergence of their squares. Positivity
allows the log. The other terms in $K$ are continuous by
$Q'(y)\ge2$. The convergence in ⟨1⟩1 is uniform in $\epsilon$,
since the weights stay in the simplex and the smallest $y$ occurs
at $\epsilon=1$ and tends to infinity. Thus the limits define a
continuous function on $[0,1]$. It is constant on $(0,1]$ by
⟨1⟩2–3 and equals the degree-one constant at zero. This argument
does not extrapolate a fixed-degree error bound through the
order change.

**⟨1⟩5.** The common constant is $\zeta_{\rm R}'(-1)$.

**Proof.** For $t_1=1$ alone, $f=\operatorname{Ai}$ by the cubic
contour and $D(-x)$ is the ordinary Airy gap. Here $y=x/2$,
$\mathcal F=x^3/12$, $\mathcal B=(\log x)/8-(\log2)/24$.
P5-DIK (2)–(3) give precisely
$\lim K=\zeta_{\rm R}'(-1)$ in this convention.

**⟨1⟩QED.** Steps ⟨1⟩1–5 prove (1). The signed ratio in
P5-GAPDER (2) gives (2) with the stated signs. For (3), substitute
$y=(x/B_n)^{1/n}$, $Q'(y)=nx/y$ into (1) and integrate the
monomials. In particular $n=1$ reproduces the input convention.

## Published comparison and limits

The comparison here is with [arXiv:1902.05595v2, PDF p. 5](https://arxiv.org/pdf/1902.05595v2#page=5)
and the endpoint calculation on [PDF pp. 26–29](https://arxiv.org/pdf/1902.05595v2#page=26),
especially (4.48)–(4.50). The direct endpoint calculation is
P5-MATCH (2)–(4), in coordinates with endpoints $\pm1$.
For pure degree $n$ one has $L(1)=2n$,
$L'(1)/L(1)=(4n-1)/3$. Each diagonal residue is therefore
$-i(2n+1)/(96n)$. Rescaling the endpoint by a constant and
rescaling the large parameter by the inverse constant leaves the
residue contribution to the cut derivative unchanged. In the
convention of the factor $2i(B_{+,11}+B_{-,11})/x$ on their
p. 29 this gives $(2n+1)/(24n x)$ before reversing the cut sign.
For $n=2$ the proposed log power is $-5/48$. This comparison does
not extend to a statement about revisions or errata outside the
specified source version.

The derivation uses the normalization of a specific Fredholm
determinant. Multiplying a scalar by an undetected exponential or
changing the threshold to a thinned process changes the question.
The argument supplies no double-scaling error through thinning
towards one, and no assertion about every solution of the hierarchy.
