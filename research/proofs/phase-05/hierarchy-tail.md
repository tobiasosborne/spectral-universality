# P5-ASYM · Does the nonlinear hierarchy independently force the gap log power?

[Register](../../dag.md) · Proposed

**Inputs.** Use the Lenard convention and differential polynomials
$F_j=(\partial+2r)L_j[r'-r^2]$ of [P5-HIER](hierarchy.md),
with **all lower times zero**. Let $n\ge1$, $\delta=(-1)^{n+1}$,
$\gamma=1/(2n)$, $B_n={2n\choose n}$ and $a=B_n^{-\gamma}$.
Take any $C^{2n}$ solution on a real negative half-line of
$$
 \delta F_n[r]\,(s)=s r(s),\qquad
 r(-x)/x^\gamma\longrightarrow a \quad (x\to+\infty).
 \tag{1}
$$
The opposite branch follows by negating $r$. No estimates for
derivatives of the asymptotic in (1) are assumed. For the scalar
take any $D$ with $-(\log D)''=r^2$ there on a fixed branch.
The inputs compare directly with [P5-CCG](../../glossary.md#p5-ccg)
(1.4)–(1.9). None of the large-gap estimates in P5-GFUN, P5-MATCH
or P5-CONST are used.

**Output.** The scaled solution has an expansion to all orders in
$x^{-2-1/n}$. In particular, with $p=2+1/n$,
$$
 r(-x)^2=a^2 x^{1/n}-\frac{2n+1}{24n x^2}
                      +O(x^{-2-p}),\qquad
 \log D(-x)= -\frac{a^2 x^p}{p(p-1)}
 -\frac{2n+1}{24n}\log x+C_1 x+C_0+O(x^{-p}).
 \tag{2}
$$
The equation alone leaves the two displayed affine constants.
For $n=2$ the forced logarithmic coefficient is $-5/48$.
All statements are at fixed equation and solution.

**⟨1⟩1.** With weight $1$ for $r$ and each derivative, $F_j$ has
weight $2j+1$, is odd in $r$, and has leading derivative
$r^{(2j)}$. Its terms of total derivative count zero and two are
$$
 A_j r^{2j+1}
 +B_j^*\big(r^{2j-2}r''+(j-1)r^{2j-3}(r')^2\big),\quad
 A_j=(-1)^j{2j\choose j},\qquad
 B_j^*=-A_j j(2j+1)/6 .
 \tag{3}
$$
Use only the first term for $j=0$ and omit the zero summand for
$j=1$. The rest has derivative count at least four.

**Proof.** From (4) of P5-HIER, write
$F_{j+1}=F_j''+r A^*_{2j+2}$, $(A^*_{2j+2})'=-4rF_j'$,
where $A^*_{2j+2}$ is the diagonal coefficient there with zero
constant term. This gives the weight, parity and leading derivative
by induction, since the primitive is a differential polynomial
and all monomials in $F_j$ contain an odd number of factors.
The leading power evolves by
$A_{j+1}=-2(2j+1)A_j/(j+1)$ starting from one. For $j\ge1$
the two-derivative part of $A^*_{2j+2}$ is
$$
 -4 B_j^* r^{2j-1}r''-2(2j-3) B_j^* r^{2j-2}(r')^2,
$$
by differentiation. Adding $F_j''$ gives the next coefficient
$B_{j+1}^*=(2j+1)A_j-4B_j^*$ and its partner $j B_{j+1}^*$,
using (3). The base is $F_1=r''-2r^3$.

**⟨1⟩2.** In $t=x^{1+\gamma}/(1+\gamma)$, $u(t)=x^{-\gamma}r(-x)$,
the limiting autonomous equation at $u=a$ has hyperbolic linearization.

**Proof.** For $x$ differentiation the $k$th derivative of
$x^\gamma u(t)$ is $x^{(k+1)\gamma}$ times the product of factors
$\partial_t+j\gamma/((1+\gamma)t)$, $j=1,\ldots,k$ with the
largest $j$ on the left. Reflection in $s$ has no effect on a
monomial with even total derivative count. Divide (1) by
$x^{(2n+1)\gamma}$. The equation is polynomial in $1/t$ and the
derivatives of $u$, and at $1/t=0$ it is $F_n[u]+\delta u=0$.
At $u=a$ let $P_j(\xi)$ be the symbol of the constant-coefficient
linearization of $F_j$. Differentiating the primitive relation in
⟨1⟩1 at a constant gives linearization $-4aP_j$ for
$A^*_{2j+2}$, by cancellation of $\xi$ in a polynomial identity.
Thus
$$
 P_{j+1}=(\xi^2-4a^2)P_j+A_{j+1}a^{2j+2},\qquad P_0=1 .
$$
Since $A_n a^{2n}=-\delta$,
$$
 P_n(\xi)+\delta=\sum_{j=0}^{n-1}
  (\xi^2-4a^2)^{n-j}A_j a^{2j}.
$$
At each purely imaginary $\xi$ every term is nonzero with sign
$(-1)^n$. Thus the first-order companion matrix has no eigenvalue
on the imaginary axis.

**⟨1⟩3.** All derivatives of $u$ through order $2n-1$ tend to zero
except $u$ itself.

**Proof.** On each unit interval far out put $m=2n$,
$D=\|u-a\|_\infty$, $M=\|u^{(m)}\|_\infty$. For $1\le j<m$,
$$
 \|u^{(j)}\|_\infty\le C_m(D+D^{1-j/m}M^{j/m}).
$$
Indeed, sample the Taylor polynomial at $m$ equally spaced points
from each base point on the longer side, over a length
$\min(1/2,(D/M)^{1/m})$. Invert the fixed rescaled Vandermonde
matrix and bound the Taylor remainders by that length to power
$m$ times $M/m!$. Constant and zero cases follow by a limit.
In the scaled equation solved for $u^{(m)}$, all other monomials
have total derivative count at most $m-1$, by ⟨1⟩1 and the
derivative transformation. Coefficients and $u$ are bounded.
The interpolation bounds imply $M\le C(1+M^{(m-1)/m})$, hence
a common bound on all these intervals. Since $D\to0$, interpolate
again to conclude.

**⟨1⟩4.** The formal series at $u=a$ in $t^{-1}$ is asymptotic
to every order, including for the derivative vector.

> **⟨2⟩1.** There is a unique formal series with that constant term
> and only even powers of $t^{-1}$.
>
> **Proof.** The new coefficient at each order enters with the
> nonzero scalar $P_n(0)+\delta$ from ⟨1⟩2. Every differentiation
> or factor $1/t$ in the derivative transformation raises inverse
> degree by one. The total derivative counts are even, giving
> the parity assertion by recursion.
>
> **⟨2⟩2.** If the series is cut after order $N-1$, the error of
> its derivative vector through $m-1$ is $O(t^{-N})$.
>
> **Proof.** The difference vector $v$ satisfies
> $v'=A v+B(t)v+f(t)$, where $A$ is the hyperbolic companion
> matrix, $B(t)\to0$ by ⟨1⟩3 and the polynomial difference formula,
> and $f(t)=O(t^{-N})$ by substitution. Let $\Pi_-,\Pi_+$
> denote its stable and unstable projections for $A$.
> Variation of constants and boundedness of $v$ give
> $$
> v(t)=e^{A(t-t_0)}\Pi_-v(t_0)+
> \int_{t_0}^t e^{A(t-s)}\Pi_-(Bv+f)(s)\,ds
> -\int_t^\infty e^{A(t-s)}\Pi_+(Bv+f)(s)\,ds .
> $$
> The kernels on these domains are bounded by $C e^{-c|t-s|}$
> by Jordan form. For $t_0\ge1$ the integral operator with $B$
> has norm bounded by
> $C\sup_{s\ge t_0}\|B(s)\|\int_\mathbb R e^{-c|w|}(1+|w|)^N\,dw$
> in both the sup norm and the sup norm weighted by $t^N$.
> Make this less than one by taking $t_0$ large. The free term
> lies in both spaces. Uniqueness among bounded solutions identifies
> the two fixed points.
>
> **⟨2⟩QED.** Arbitrary $N$ in ⟨2⟩2 justifies formal differentiation
> to every required order. The top derivative follows from the
> equation. Even powers of $1/t$ are powers of $x^{-p}$.

**⟨1⟩5.** The first correction has the coefficient in (2).

**Proof.** In (3) the two-derivative expression divided by $r$
evaluated at $a x^\gamma$ is
$r^{2n-2}x^{-2}(\gamma(\gamma-1)+(n-1)\gamma^2)
=-r^{2n-2}x^{-2}/(4n)$. Higher derivative counts are smaller by
another factor $x^{-p}$ after scaling. Thus, writing $Y=r(-x)^2$,
$$
 x=B_n Y^n+B_n\frac{2n+1}{24}Y^{n-1}x^{-2}
     +O(x^{1-2p}).
$$
Solving the coefficient identity gives
$Y=a^2x^{1/n}-(2n+1)/(24n x^2)+O(x^{-2-p})$.

**⟨1⟩QED.** Steps ⟨1⟩1–4 justify comparing the coefficients in
⟨1⟩5 without differentiating an uncontrolled error. Integrating
twice gives (2) with two free constants and a convergent twice
integrated remainder. At $n=2$ the two-derivative terms are
$-10r(r')^2-10r^2r''$ and the leading power is $6r^5$.
This also checks the stated discrepancy against the explicit
fourth-order equation (1.6) of P5-CCG v2. The argument does not
supply the leading branch in (1) or its scalar calibration.
