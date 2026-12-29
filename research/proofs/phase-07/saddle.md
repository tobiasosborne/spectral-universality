# P7-SAD · A polarized, growing-order estimate at the XXZ front

**Standing.** Proposed. The only nonlocal input here beyond
[P7-REM](removal.md) is the explicit **static** identity (S) below.
Its source is [P7-KRS](../../glossary.md#p7-krs), (4.40) and (4.23).
We give the implication under that identity. The
[one-copy limit](../../glossary.md#kr) by itself would not suffice.
The moving contours are those of P7-KRS (D.14), now with separate
external positions and order-dependent error estimates.

**Inputs.** Use [P7-wall](../../glossary.md#p7-wall) and
[P7-front](../../glossary.md#p7-front), in particular
$\ell=(2t)^{1/3}$, $h=\ell^{-1/2}$, $\Delta=\kappa h$ and
$x=\lfloor4t+s\ell\rfloor$. Assume for each integer $k\ge1$ the germ
in P7-REM (5) equals
$$
 \mathcal W_k(w,z)=
 \frac{\prod_{i,j}p(w_i,z_j)}
 {\prod_{i<j}f(w_i,w_j)f(z_i,z_j)}
 \det_{i,j}\left[\frac{\mathcal W_1(w_i,z_j)}{p(w_i,z_j)}\right],
 \tag{S}
$$
where
$$
\begin{aligned}
 p(w,z)&=2\Delta wz-w-z,& f(w,z)&=1-2\Delta w+wz,\\
 d_0(w,z)&=1-wz,& d_1(w,z)&=d_0(w,z)+2\Delta p(w,z),\\
 \mathcal W_1(w,z)&=\nu(1-\nu)/d_0(w,z)+\nu^2/d_1(w,z).
\end{aligned}
$$
The $p$ poles cancel on expansion. Use arbitrary fixed compact sets of
real $s$, $0<\kappa<\infty$ and all $0\le\nu\le1$ throughout, wherever
(S) holds. Only the exact formula is imported. In particular no
uniformity in the order is assumed of a published asymptotic.

**Output.** On $q$-tuples use the diagonal unitary
$U(X)=i^{\sum_j X_j}$ and set $\widehat C_{q,m}=U C_{q,m}U^*$.
Write $B_t=\widehat C_{1,0}$, $K=L_{\mu,s}$ with the weight of P7-front.
Let $J_t$ map site $x+j$ to $\sqrt\ell$ times the indicator of
$[j/\ell,(j+1)/\ell)$, for $j\ge0$. There is a compact-set constant
$A\ge1$ such that, for all sufficiently large $t$,
$$
 \|J_t B_t J_t^*-K\|_1\le Ah,\qquad
 \|\widehat C_{q,m}\|_1\le
 M_{q,m}:=\frac{A^k k^{k/2}}{q!\,m!},
 \quad 1\le k=q+m\le1+\lfloor\log\ell\rfloor.
 \tag{1}
$$
The bounds below will use the same $M_{q,m}$ after enlarging $A$.
The order-zero coefficient is one. Here and below a trace norm of a
matrix after isometric embedding includes the zero extension.

## Proof

**⟨1⟩1.** There is an admissible contour on which the absolute growth
of the rational factor is at worst $\exp(C k^2\log\ell)$.

**Proof.** Fix $0<\beta<d$, independent of $t$. Use the positively
oriented boundary of the intersection
$$
 |z|<e^{-d/\ell},\qquad |\widetilde z|<e^{-\beta/\ell},
 \qquad \widetilde z=z/(1-2\Delta z).
 \tag{2}
$$
For large $t$ this is an intersection of discs containing the initial
small circle, with uniformly bounded boundary length. In its closure
$d_1(w,z)=(1-2\Delta w)(1-2\Delta z)(1-\widetilde w\widetilde z)$,
$f(w,z)=(1-2\Delta w)(1+\widetilde w z)$ and $d_0$ all have absolute
value at least $c/\ell$. Thus no pole is crossed. Expand (S), cancel
the $k$ matched $p$ factors in each permutation and bound the rest by
a constant each. The $k!$ terms and $O(k^2)$ denominators yield the
claim, also for the product of $k$ one-pair factors in any matching.

**⟨1⟩2.** Up to errors smaller than any power of $\ell^{-1}$ the
contours can be restricted to
$$
 w_j=i e^{-a_j/\ell},\qquad z_j=-i e^{-b_j/\ell},
 \qquad \Re a_j=\Re b_j=d,\qquad
 |\Im a_j|,|\Im b_j|\le\ell^{1/16}.
 \tag{3}
$$
More precisely, for each variable with exponent $p\ge x$ first factor
out the position bound $e^{-d(p-x)/\ell}$. The stated error is valid
even after multiplying by $\ell^{2k}$ and the growth bound of ⟨1⟩1.

> **⟨2⟩1.** The inward arcs have exponential damping.
>
> **Proof.** Write $z=e^{-u+i\theta}$, $u\ge d/\ell$. On the second
> boundary of (2) one has $u=O(\Delta)$ by the triangle inequality and
> $$
> \cos\theta=\Delta e^{-u}+
>      \frac{e^u-e^{-u+2\beta/\ell}}{4\Delta}
> \ge c u/\Delta .
> $$
> The leading real phase divided by $t$ for either sign is at most
> $4(\sinh u\,|\sin\theta|-u)\le-c' u^3/\Delta^2$ since
> $|\sin\theta|\le1-\cos^2\theta/2$. Replacing $4t$ by $x$ costs
> at most $C\ell u$ in the exponent, absorbed by the negative term
> as $tu^2/(\ell\Delta^2)\gtrsim\ell$. The damping is at least
> $e^{-c''\ell}$. This estimate is uniform over the chosen compacts.
>
> **⟨2⟩2.** The outer arcs have Gaussian damping in the rescaled angle.
>
> **Proof.** For $u=d/\ell$ the real phase with $x$ as cut is
> $-xu+4t\sinh u\cos\phi$ with $\phi$ the angle from the appropriate
> saddle, in $[-\pi,\pi]$. Its maximum is bounded and it drops by at
> least $c\ell^2\phi^2$. The full windows (3) lie inside the second
> disc condition because there
> $|1-2\Delta z|^2=1+4\kappa^2/\ell+O(\ell^{-3/2+1/16})$
> on either window.
>
> **⟨2⟩QED.** On the complement of the product windows at least one
> variable supplies $e^{-c\ell^{1/8}}$ and all others cost at most a
> constant each. This dominates $\ell^{O(k^2)}$ in the stated range.
> The bound in every position follows from the first disc in (2).

**⟨1⟩3.** In (3) put
$$
 P_{ij}=\frac{p(w_i,z_j)}{2\kappa h},\quad
 F^+_{ij}=\frac{f(w_i,w_j)}{-2i\kappa h},\quad
 F^-_{ij}=\frac{f(z_i,z_j)}{2i\kappa h},\quad
 L_{ij}(h)=h^2\mathcal W_1(w_i,z_j).
$$
Then the exact normalized amplitude is
$$
 T_k(h):=\ell^{-k}\mathcal W_k=
 \frac{\prod_{ij}P_{ij}}{\prod_{i<j}F^+_{ij}F^-_{ij}}
 \det[L_{ij}(h)/P_{ij}].
 \tag{4}
$$
At $h=0$ it equals the determinant of
$$
 L_{ij}(0)=\frac{\nu(1-\nu)}{a_i+b_j}+
            \frac{\nu^2}{a_i+b_j+4\kappa^2}.
 \tag{5}
$$
For fixed contour variables define $R=1+\max_j(|a_j|,|b_j|)$.
Both $T_k$ and $\det L(h)$ are analytic and bounded by
$C^k k^{k/2}$ on the complex disc
$|h|\le r_*=\frac{c}{(k+1)^2 R^2}$.

**Proof.** Substitute $w_i=i e^{-a_i h^2}$ and $z_j=-i e^{-b_j h^2}$
in these normalized factors, with $\Delta=\kappa h$ also for complex
$h$. Each $P,F^\pm=1+O(|h|R+|h|^2R^2)$ and
$d_0/h^2=a_i+b_j+O(|h|^2R^2)$,
$d_1/h^2=d_0/h^2+4\kappa^2P_{ij}$. Positive real parts at zero
keep the last denominators uniformly away from zero on this disc
for small enough $c$. The $O(k^2)$ near-unit factors contribute
bounded total modulus and the determinant bound follows from
Hadamard's inequality. This proves (4)–(5) and the analytic bound.
The real value $h=\ell^{-1/2}$ lies inside half of this disc for the
whole window and the entire order range. In particular the error
after degree $j$ in either Taylor expansion is bounded by
$2C^k k^{k/2}(h/r_*)^{j+1}$.

**⟨1⟩4.** After removing the carrier $(-i)^{\sum P_j}i^{\sum P'_j}$
in P7-REM (2), the window integral is $\ell^{-k}$ times the integral
of $T_k(h)$ multiplied by
$$
 \prod_{j=1}^k
  e^{-a_j v_j-b_j u_j}\,
  e^{a_j^3/3-sa_j+b_j^3/3-sb_j}\,
  e^{\eta_t(a_j)+\eta_t(b_j)}
  \frac{da_j\,db_j}{(2\pi i)^2},
 \quad u_j=(P_j-x)/\ell,\quad v_j=(P'_j-x)/\ell,
 \tag{6}
$$
where the contours are upward and
$|\eta_t(a)|\le C(h^2|a|+h^4|a|^5)$.

**Proof.** For one variable the propagation produces
$2\ell^3\sinh(a/\ell)$ and the power at the cut contributes
$-x a/\ell$. The linear terms $2\ell^2 a$ cancel. The Jacobian adds
$-a/\ell$ in the exponential, and the floor error has size at most
$|a|/\ell$. The two saddle constants from the differentials multiply
to one, and their two reversed orientations restore upward integrals.
The powers of $\ell$ come from $2k$ differentials and (4). The
carrier cancels by $U$ since the $Y$ positions are common. The
non-position part of (6) in absolute value is bounded by a constant
per variable times Gaussian density in its imaginary part.

**⟨1⟩5.** The estimates in (6) give trace norms, with the factor
$1/(q!\,m!)$ in (1).

**Proof.** At each contour tuple the matrix in $X,X'$ is an outer
product. Its trace norm is the product of the two vector norms.
For either vector, its squared norm from the position factors is
bounded by
$$
 \sum_{j_1>\cdots>j_q\ge0}\exp(-2d\sum_i j_i/\ell)
 \le (C\ell)^q/q!.
$$
The common $Y$ sum of absolute weights is bounded by
$\prod_{i=1}^m(1-e^{-2di/\ell})^{-1}
\le(\ell/(2d))^m e^{d m(m+1)/\ell}/m!$
by gap summation. The same outer product argument applies to
discarded arcs by ⟨1⟩2. The $\ell^k$ cancels (6)'s prefactor.
Integrate the bound of ⟨1⟩3 against the Gaussians. In this calculation
any fixed polynomial in $k,R$ can be absorbed in $A^k$, since a fixed
power of the maximum is bounded by a sum of the corresponding powers.
This proves the second bound of (1). The argument also applies to an
amplitude difference bounded on the windows by $C^k k^{k/2}$ times a
fixed polynomial in $k,R$ and a small scalar error, retaining that
scalar, provided any discarded integrals satisfy the same final bound.

**⟨1⟩6.** The one-particle limit in (1) holds in trace norm.

**Proof.** For $k=1$ the expansion in ⟨1⟩3 replaces $L(h)$ by (5)
with $O(h)$ error after integration. The $\eta_t$ factors cost
$O(h^2)$ in this norm by ⟨1⟩4–5. Embedding the two vectors by $J_t$
replaces $u$ by $\lfloor\ell u\rfloor/\ell$ in an exponential
$e^{-b u}$, after the factor $\ell^{-1}$ is absorbed. The difference
in $L^2$ is at most $C|b|/\ell$ by integration of the derivative
along each cell. The same bound applies to the bra vector.
Extend the windows to full vertical lines by Gaussian decay.
Write (5) as the Laplace transform of the P7-front weight and apply
the vertical Airy integral [P5-AENT](../phase-05/airy-growth.md)
⟨1⟩1 in each variable. Absolute convergence follows from $d>0$.
This gives precisely $K$.

**⟨1⟩QED.** Combine ⟨1⟩1–2 for the deformation, ⟨1⟩3–5 for (1) at
growing order and ⟨1⟩6 for the one-particle estimate. These bounds
keep the phase and the absolute normalization. No exchange of the
weak-interaction and fixed-anisotropy limits has been made.
