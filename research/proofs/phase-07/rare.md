# P7-RARE · Can the interacting parity difference be resolved beyond all powers of the cut?

**Standing.** Proposed. This is a joint moving-cut refinement of
[P7-X1](xxz.md). The reference free preparation has identically zero
parity difference. The signal below is determined from the interacting
spin calculation, including its prefactor and first correction.

**Inputs.** Use the pure XXZ wall and physical normalizations of P7-X1,
$\gamma=4\kappa^2$, $\ell=(2t)^{1/3}$, $h=\ell^{-1/2}$ and
$s=d^2$. Fix $\kappa$ in a compact subinterval of $(0,\infty)$.
Use [P7-PAR](parity.md), [P7-PAIR](connected.md),
[P7-EDGE](edge.md), [P7-SAD](saddle.md), [P7-TRUNC](triangular.md)
and [P7-Ai](../../glossary.md#p7-ai), (9.7.5)–(9.7.6) on the positive
real axis. All limits below are after the infinite-reservoir limit.

**Output.** Put $E=\exp(-4d^3/3)$. For $d\to\infty$ the coefficient
of P7-PAR satisfies
$$
 \mathcal P(d^2,\kappa)
 =-\frac{\gamma E^2}{8192\pi^2 d^{12}}
       \left[(1+\gamma/(2d))^{-4}+O(d^{-3})\right].
 \tag{1}
$$
In the physical **joint limit** $\ell\to\infty$,
$1\ll d\le\ell^{1/48}$, uniformly in the stated coupling range,
$$
 Z_2^I(-1)-Z_1^I(-1)
 =-\frac{\gamma E^2}{8192\pi^2\ell\, d^{12}}
     \left[1-\frac{2\gamma}{d}
        +\frac{5\gamma^2}{2d^2}+O(d^{-3})\right].
 \tag{2}
$$
The modest power in the window is a sufficient bound. The proof
does not claim its optimality.

## Proof

**⟨1⟩1.** With $e_2(K)$ the second elementary symmetric function,
$$
 e_2(K)=\frac{E^2}{16384\pi^2 d^{12}}
       \left[(1+\gamma/(2d))^{-4}+O(d^{-3})\right].
 \tag{3}
$$

> **⟨2⟩1.** The exact integral is
> $$
> \frac14\int_{\mathbb R_+^4} e^{-\gamma(r_1+r_2)}
>    \det[\operatorname{Ai}(s+u_i+r_j)]^2\,d^2u\,d^2r .
> $$
>
> **Proof.** Expand the $2$-by-$2$ Gram determinant and symmetrize
> separately in the two position and spectral variables, or apply
> the second exterior power of the Gram factor.
>
> **⟨2⟩2.** Set $U_i=2d u_i$, $R_j=2d r_j$, $A=\operatorname{Ai}(d^2)$.
> In these coordinates the determinant is
> $$
> A^2 e^{-(U_1+U_2+R_1+R_2)/2}
> \left[-\frac{(U_1-U_2)(R_1-R_2)}{8d^3}
>       +O\big(d^{-6}(1+\textstyle\sum_i(U_i+R_i))^6\big)\right]
> $$
> on the box $\max(U_i,R_i)\le d^{1/4}$, and the complement contributes
> less than any inverse power of $d$ times $A^4$ to the integral.
>
> **Proof.** The Airy expansion with one correction and bounded
> next term gives, for $0\le y\le2d^{1/4}$,
> $$
> \frac{\operatorname{Ai}(d^2+y/(2d))}{A}
> = e^{-y/2}
> \left[1-\frac{y}{8d^3}-\frac{y^2}{16d^3}
>          +O(d^{-6}(1+y)^4)\right].
> $$
> The leading Airy series correction at $d^2$ cancels in the ratio.
> In the determinant the terms linear in $y=U_i+R_j$ and pure squares
> cancel, leaving precisely the mixed product above. For all $y\ge0$
> the leading positive-axis estimate and convexity of $x^{3/2}$ give
> an upper bound $C e^{-y/2}$ for the ratio. This controls the
> complement, including the polynomial factors.
>
> **⟨2⟩QED.** The two rescaled squared differences integrate to
> $2$ and $2(1+\gamma/(2d))^{-4}$ by
> $\int_{\mathbb R_+^2}(x-y)^2e^{-\beta(x+y)}dx\,dy=2/\beta^4$.
> Multiply by $A^4/(4(2d)^4\,64d^6)$ and use
> $A^4=E^2(1+O(d^{-3}))/(16\pi^2 d^2)$.

**⟨1⟩2.** The parity coefficient equals $-2\gamma e_2(K)$ up to
an error $O(E^3)$ as $d\to\infty$.

**Proof.** The same estimates give $\operatorname{Tr}K=O(E d^{-3})$
and $\sum d_j=K(0,0)=O(E d^{-2})$ for the boundary weights $d_j$
of P7-PAR. Every spectator product differs from one by at most
$2\operatorname{Tr}K$ by telescoping. The sum of the boundary terms
is at most $(\sum d_j)(\operatorname{Tr}K)^2$ before multiplying
by two. Apply P7-PAR (1) and ⟨1⟩1 to obtain (1) of this module.

**⟨1⟩3.** For $1\le d\le\ell^{1/48}$ the estimate of P7-PAIR (3)
can be sharpened to
$$
 \|\rho_t^c-R(B_t^c)-h^2\mathcal L\|_1
 \le C h^3 d^6 E^2,\qquad
 \|\mathcal L\|_1\le C d E^2,\qquad
 \|B_t^c-K\|_1\le C h d^2 E.
 \tag{4}
$$

> **⟨2⟩1.** Keep the exponential scale in the contour estimates.
>
> **Proof.** Take the outer parameter of P7-SAD (2) to be $d$ and
> $\beta=d/2$. Then the inward bound in P7-SAD ⟨1⟩2 holds with
> $u\ge d/\ell$, $\cos\theta\ge c u/\Delta$ and damping
> $\exp(-c\ell d^3)$. Here $x\ge4t$ except for a harmless rounding
> by one. This remains negligible after extracting $e^{-2d^3/3}$
> per contour variable and all polynomial losses through
> $k\le1+\lfloor\log\ell\rfloor$. On the outer circle the maximum
> real exponent is
> $-2d^3/3+O(d/\ell+d^5/\ell^2)$ by Taylor expansion of $\sinh$.
> The drop at angle $\phi$ is at least $c d\ell^2\phi^2$.
> The windows remain inside the second disc by the same estimate as
> in P7-SAD since $d\le\ell^{1/48}$. Each pair thus gives a factor
> $E$ in addition to the earlier bounds. The discarded outer arcs
> retain these factors and gain $e^{-c\ell^{1/8}}$. The rational
> bounds away from the windows still use denominators at least
> $c/\ell$ as $d\ge1$.
>
> **⟨2⟩2.** The polynomial losses in the order-two expansion are at
> most $d^6$ after integration.
>
> **Proof.** In P7-SAD ⟨1⟩3 put
> $R=1+\max_j(|a_j|,|b_j|)$. For a fixed power $p$, the integral
> of $R^p$ after extracting $E^k$ is bounded by $C_p^k d^p$ under
> the remaining Gaussians since $d\ge1$. The analytic disc there still
> contains $2h$. The third-order Taylor remainder costs
> $h^3 C^k k^{k/2}(k+1)^6 R^6$. The exact leading pair correction in
> P7-PAIR (4) costs only $C^k k^{k/2}(k+1)^2 R$. Removing the phase
> errors costs a further factor at most $C k h^2 R^5$, with total
> exponent uniformly small on the windows. The ordered norms and sums
> in P7-SAD ⟨1⟩5 remain bounded by the same factorial estimates
> since $d k^2/\ell$ is bounded. The cell step in P7-PAIR ⟨1⟩3
> costs at most $C k^2(h\sqrt d+h^2 R)$ times the envelopes,
> by the same collision and rounding argument. Thus the remainder
> after total order $k$ is bounded by
> $h^3 d^6 E^k C^k k^{k/2}/(q!\,m!)$ and the coefficient by
> $d E^k C^k k^{k/2}/(q!\,m!)$, absorbing fixed powers of $k$.
> At one pair the bound for replacing $L(h)$ by $L(0)$ costs
> $C h R^2$ by the same analytic disc. The phase error
> $C(h^2 R+h^4 R^5)$ and cell error $C h^2 R$ fit the bound after
> integration since $h^3 d^3\le1$.
>
> **⟨2⟩QED.** Sum as in P7-PAIR ⟨1⟩4, retaining $E^k$ also in
> the truncation bounds by ⟨2⟩1 and $\operatorname{Tr}B_t^c=O(E)$.
> The comparison is exact at $k=0,1$. This gives the two powers of
> $E$ in the first two bounds of (4). The comparison state is valid
> uniformly since $\|K\|$ decreases weakly with the cut by compression
> and has a strict gap at $s=1$ uniformly in the compact coupling set.

**⟨1⟩4.** The error in the physical parity formula after subtracting
$h^2\mathcal P$ is $O(h^3d^6 E^2)$.

**Proof.** Repeat P7-PAR ⟨1⟩4 with (4). The change in the linear
coefficient from replacing the comparison state by $R(K)$ costs at
most $C h^3 d^3 E^3$ including the prefactor, by the Lipschitz bound
in P7-EDGE ⟨1⟩4. The quadratic remainder is
$O(h^4d^2 E^4)$ and the state error is $O(h^3 d^6 E^2)$.

**⟨1⟩QED.** By ⟨1⟩1–2 and ⟨1⟩4 the relative error in (2) from
finite time is $O(h d^{18})=O(d^{-6})$ in the specified window.
Expand $(1+\gamma/(2d))^{-4}$ to second order. This proves (2)
even at cuts where $E$ is smaller than every inverse power of
$\ell$. The latter regime is achieved, for example, at
$d=\ell^{1/48}$.
