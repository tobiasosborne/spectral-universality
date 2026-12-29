# P5-GAPDER · How does the higher Airy connection vary with every lower time?

[Register](../../dag.md) · [Uniform phase](gap-phase.md) · [Matching](gap-matching.md) · Proposed

**Inputs.** Use the real family, unit amplitude, $s=-x$, $T=x\sqrt y$,
$Q(y)=x$ and the two uniformity regimes of [P5-GFUN](gap-phase.md).
Use [P5-MATCH](gap-matching.md), [P5-RH](two-lines.md) and
[P5-HANKEL](hankel.md). Take real logarithms, possible by the
strict contraction in P5-GFUN. Let
$$
 \mathcal F(x,\mathbf t)=\frac12\int_0^y(x-Q(v))^2\,dv,\qquad
 \mathcal B(y)=\tfrac1{12}\log Q'(y)+\tfrac18\log y .
 \tag{1}
$$
In this module $\mathcal F$ denotes just the displayed function of
the large gap and the times. All time derivatives are at fixed cut.

**Output.** Uniformly as specified in P5-GFUN,
$$
 \begin{aligned}
 \partial_x\log D(-x;\mathbf t)
   &=-\partial_x(\mathcal F+\mathcal B)+O(\sqrt y/T^2),\\
 r(-x)&=\sqrt y+O(\sqrt y/T^2),\\
 \log\frac{D_-(-x)}{D_+(-x)}
   &=-\int_0^y\sqrt v\,Q'(v)\,dv-\tfrac12\log 2+O(T^{-1}).
 \end{aligned}
 \tag{2}
$$
For each $1\le j<n$, uniformly on compact sets with $t_n>0$,
$$
 \partial_{t_j}\log D(-x;\mathbf t)
      =-\partial_{t_j}\mathcal F(x,\mathbf t)+O(y^j/x).
 \tag{3}
$$
In particular the latter error tends to zero at fixed degree and
fixed positive leading coefficient. The index $j=n$ cannot be
included in that last inference.

**⟨1⟩1.** The first two estimates of (2) follow from the residue
of the endpoint error.

**Proof.** In an unswept direction,
$\Gamma=E N e^{iT(V-g)J}$, $\lambda=2i\sqrt y\,z$.
From P5-RH (3) and P5-MATCH (1) the first diagonal coefficient
of $\Gamma$ in $\lambda^{-1}$ equals
$$
 \frac{D'}D\bigg|_{s=-x}
 =-2xy\, [z^{-1}]\,(V-g)+
    \frac{1+L'(1)/L(1)}{8x L(1)}
       +O(\sqrt y/T^2).
$$
The first term by P5-GFUN (6) is
$\sum j B_j t_j y^{j+1}/(j+1)=xy-\int_0^y Q(v)\,dv
=\partial_x\mathcal F$. The second by (7) there is
$1/(8y Q')+Q''/(12(Q')^2)=\partial_x\mathcal B$.
Change sign for $\partial_x$. The upper right coefficient is
$2i\sqrt y(-i/2+O(T^{-2}))$ because the first correction is
diagonal. This is $r$ in P5-RH (3).

**⟨1⟩2.** The centre of the original two-line problem fixes the
constant in the signed ratio.

**Proof.** Write $l(s)=\log(D_-/D_+)$ and $X_0=E_{12}+E_{21}$.
Equations (3)–(4) of P5-RH imply
$\Gamma(0;s)=e^{l(s)X_0}$. Indeed both sides solve the time equation
at zero and tend to identity at $+\infty$ by the small-kernel
representation there, with $l'=r$. At $\lambda=0$ the original
centre frame has second column equal to that of
$S_+(0)e^{-iTg_+(0)J}$, since the right multiplier undoing the
upper jump fixes $e_2$. With $g_+(0)=-iH(0)$,
$N_+(0)e_2=(-1,1)^t/\sqrt2$ and P5-MATCH ⟨1⟩5, pair that column
with the row $(-1,1)$ to get
$$
 e^{-l(-x)}=e^{T H(0)}(\sqrt2+O(T^{-1})).
$$
By P5-GFUN (6),
$T H(0)=\sum 2j B_j t_j y^{j+1/2}/(2j+1)
=\int_0^y\sqrt v\,Q'(v)\,dv$.
Taking logs proves the last estimate of (2).

**⟨1⟩3.** A time derivative of the log determinant is a single
spectral coefficient. More precisely write
$G=(\Gamma^{-1}\partial_\lambda\Gamma)_{11}$,
$M=\Gamma J\Gamma^{-1}$, and $d_j=(-1)^{j+1}/(2j+1)$. Then
$$
 \partial_{t_j}\log D=d_j [\lambda^{-2j-2}]G .
 \tag{4}
$$

> **⟨2⟩1.** The derivative in $t_j$ of $D'/D$ is
> $-d_j[\lambda^{-2j-2}]M_{11}/2$.
>
> **Proof.** Differentiate the constant-jump frame
> $\Psi=\Gamma e^{(P-s\lambda)J/2}$ at fixed spectral point.
> Its logarithmic matrix derivative
> $\Gamma_{t_j}\Gamma^{-1}+d_j\lambda^{2j+1} M/2$ is entire
> with polynomial growth, hence polynomial. The $\lambda^{-1}$
> coefficient gives the statement by P5-RH (3). Differentiation
> is justified locally by the line integral formulation (6)–(7)
> there. Varying a lower time in a small complex neighbourhood costs
> a polynomial on the lines after differentiation, with a common
> decaying leading majorant. Invertibility is open.
>
> **⟨2⟩2.** One has $\partial_s G=(1-M_{11})/2$.
>
> **Proof.** Use $\Gamma_s\Gamma^{-1}=-\lambda J/2+rX_0+
> \lambda M/2$ from P5-RH. Conjugate its spectral derivative by
> $\Gamma^{-1}$ on the left and $\Gamma$ on the right. This gives
> $\partial_s(\Gamma^{-1}\Gamma_\lambda)$.
> The term from $M_\lambda$ contributes a commutator with $J$,
> having zero diagonal. For a two by two matrix
> $(\Gamma^{-1}J\Gamma)_{11}=M_{11}$ by multiplication.
>
> **⟨2⟩QED.** The $s$ derivatives of both sides in (4) agree by
> ⟨2⟩1–2. At $s\to+\infty$ the Hankel family and its lower-time
> derivatives decay exponentially in trace norm by the line
> bounds and P5-HANKEL ⟨1⟩1. In (6)–(7) of P5-RH the densities
> and all fixed moments tend to zero by the same exponential
> bounds and the small operator norm in (5) there. Therefore
> both constants at that end are zero. No asymptotic differentiation
> through the large-gap limit has been used.

**⟨1⟩4.** At every fixed order in $1/z$,
$$
 G=\tfrac x2(V'-g')+O(1/(xy)).
 \tag{5}
$$
Here primes on the right are $z$ derivatives, with $\lambda=2i\sqrt y\,z$.

**Proof.** Use the factorization of ⟨1⟩1. Conjugation by the last
diagonal factor does not affect a diagonal entry. The contribution
of $N^{-1}N_z$ is zero on the diagonal since $a^2-d^2=1$.
At every fixed order $N^{-1}E^{-1}E_z N$ contributes $O(T^{-1})$
before multiplying by $1/(2i\sqrt y)$, by the coefficient estimates
of P5-MATCH. The remaining term is $iT(V'-g')/(2i\sqrt y)$.
Passing to degree $-2j-2$ in $1/\lambda$ multiplies the error by
$O(y^{j+1})$.

**⟨1⟩5.** The leading coefficient in (4) from (5) is precisely
$-\partial_{t_j}\mathcal F$.

> **⟨2⟩1.** Set $A=(1+4y/\lambda^2)^{-1/2}$ at infinity,
> $U=P'(\lambda)+x$ and $B=[UA]_{\ge0}$, the polynomial part.
> Then $B(0)=0$ and $x(V'-g')=B/A-U$.
>
> **Proof.** In the $z$ coordinate $U=-xV'$, $A=z/\sqrt{z^2-1}$
> and $B=-xzL(z)$ by P5-GFUN ⟨1⟩1. Equivalently $B(0)=x-Q(y)$.
>
> **⟨2⟩2.** At fixed $\lambda,\mathbf t$ one has
> $\partial_x(B/A)=A$ along $x=Q(y)$.
>
> **Proof.** Regard the even $B$ as a polynomial of $\lambda^2$,
> writing $B_*$ for its value at $\lambda^2=-4y$.
> Since $A_y=-2A/(\lambda^2+4y)$, polynomial division gives
> $B_x=1-2y_x(B-B_*)/(\lambda^2+4y)$.
> At $\lambda=0$ this gives $0=1+y_x B_* /(2y)$.
> Thus
> $\partial_x(B/A)=(1+2y_x B_* /(\lambda^2+4y))/A=A$.
>
> **⟨2⟩3.** The $x$ derivative of
> $d_j[\lambda^{-2j-2}]\,(B/A-U)/2$ is
> $B_j y^{j+1}/(j+1)$.
>
> **Proof.** The coefficient from $A$ in ⟨2⟩2 is
> $(-1)^{j+1}B_{j+1} y^{j+1}$. Multiply by $d_j/2$ and use
> $B_{j+1}/B_j=2(2j+1)/(j+1)$. The polynomial $U$ contributes
> no negative powers.
>
> **⟨2⟩QED.** The same derivative follows directly for
> $-\partial_{t_j}\mathcal F=\int_0^y (x-Q(v))B_j v^j\,dv$.
> There is no unspecified constant. After $x=Q(y)$ both expressions
> are polynomials in $y$, with value zero at $y=0$. Their derivatives
> in $y$ agree on the large branch by ⟨2⟩3 and thus identically.

**⟨1⟩QED.** Steps ⟨1⟩1–2 give (2). The exact variation (4),
coefficient estimate ⟨1⟩4 and algebraic calculation ⟨1⟩5 give
(3). All errors here arise before integration in the gap or in
the deformation times. No common limit in an unbounded interval of
lower times has been interchanged with a derivative.
