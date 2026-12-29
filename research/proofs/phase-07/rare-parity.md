# P7-RPAR · Does the parity discrepancy persist at fixed anisotropy?

**Standing.** Proposed. This resolves a difference smaller than the
individual two-particle terms when $\Delta\to0$. Subtracting separate
leading asymptotics for those terms would not suffice uniformly.

**Inputs.** Use the [P7-SECT](rare-sectors.md) pure-wall regime
$d=2\Delta\in(0,D]$, $\theta=1/(d^2\ell)\to0$, $\ell=(2t)^{1/3}$,
at compact real scaled cuts, with the thermodynamic limit first.
Use its $P,Q,F_\pm,M_q,\Phi_q$, and [P7-STAT](static.md),
[P7-SAD](saddle.md), [P7-TRUNC](triangular.md),
[P7-EDGE](edge.md) and [P7-X](sector-lift.md). Here the matrix
$B_t=\widehat C_{1,0}$ is still defined by the mixed one-pair
integral, now at this different anisotropy scale.

**Output.** Uniformly in the stated regime,
$$
 Z_2(-1)-Z_1(-1)
  =-2d^2\theta^4\big(\det M_2+O(\theta)\big)
  =-\frac{2}{(4\Delta^2)^3\ell^4}
                      \big(\det M_2+O((4\Delta^2\ell)^{-1})\big).
 \tag{1}
$$
In particular this is strictly negative for all sufficiently late
times on any such sequence. The coefficient uses just the ordinary
Airy derivative Gram matrix of size two. There is also the
state comparison
$\|U\rho_t U^*-R(B_t)\|_1=O(d^2\theta^4)$.

## Proof

**⟨1⟩1.** At order two the static spin integrand differs from the
independent determinant by an explicit relative polynomial quotient,
$$
 \mathcal W_2-\det[\mathcal W_1(w_i,z_j)]
  =\frac{d\,p(w_2,z_2)d_1(w_1,z_1)}
             {f(w_1,w_2)f(z_1,z_2)}\det[\mathcal W_1(w_i,z_j)] .
 \tag{2}
$$

**Proof.** Write $p_{ij}=p(w_i,z_j)$ and $g_{ij}=d_1(w_i,z_j)$.
At filling one $\mathcal W_1=1/g$. On multiplying the left side
by $f(w_1,w_2)f(z_1,z_2)\prod g_{ij}$, P7-STAT gives
$$
 p_{12}p_{21}g_{12}g_{21}-p_{11}p_{22}g_{11}g_{22}
    - f(w_1,w_2)f(z_1,z_2)(g_{12}g_{21}-g_{11}g_{22}).
$$
Use $g_{ij}=(1-dw_i)(1-dz_j)-w_i z_j$. Then
$g_{12}g_{21}-g_{11}g_{22}=(w_1-w_2)(z_1-z_2)$,
and expansion of the display gives
$d p_{22}g_{11}(w_1-w_2)(z_1-z_2)$, proving (2).
It remains valid across coincident arguments by continuation.

**⟨1⟩2.** At $q+m=2$ the trace-norm differences
$\widehat C_{q,m}-C^{B_t}_{q,m}$ are $O_1(d^2\theta^4)$,
and specifically
$$
 \operatorname{Tr}\big(\widehat C_{2,0}-C^{B_t}_{2,0}\big)
  =d^2\theta^4(\det M_2+O(\theta)).
 \tag{3}
$$

**Proof.** As in P7-EDGE ⟨1⟩2 the comparison determinant is implemented
under the integral by independent one-pair factors. The extra ratio
in (2) becomes $d^2 P_{22} Q_{11}/(F_+ F_-)$ in P7-SECT (4).
After removing $d^2$, its value at all $u_i=v_i=0$ is one.
The normalized determinant for the comparison is
$\theta^2\det[1/Q(u_i,v_j)]$. The leading Vandermonde coefficient
is one, since $Q_u Q_v-Q_{uv}=1$ at the origin by P7-SECT
⟨1⟩3. Thus after extracting $d^2$ the expansion and integration in
P7-SECT ⟨1⟩2,4 give exactly (3) and the other norm bounds.
On the full windows $P,F_\pm$ are bounded above and separated
from zero, and $Q_{11}=O(1+\theta R)$, with $R$ the window
maximum in P7-SECT. This preserves the Gaussian tails after
factoring $d^2$. Outside the windows the superalgebraic error
still suffices since $d^2\ge1/\ell$ and
$\theta\ge1/(D^2\ell)$ eventually.

**⟨1⟩3.** All orders $3\le k=q+m\le L=\lfloor\log\ell\rfloor$
together have trace-norm difference $O(d^2\theta^5)$ after summing
over $q,m$.

> **⟨2⟩1.** On the full windows for each fixed $\theta$ the
> difference of normalized spectral amplitudes is bounded by
> $$
> d^2\theta^{k+1} C^k k^{k/2}(k+1)^4 R^4 .
> \tag{4}
> $$
>
> **Proof.** In P7-SECT (4) and its comparison
> $\theta^k\det[1/Q]$ view $d$ as complex, holding $u_i=\theta a_i$,
> $v_i=\theta b_i$ fixed. The disc
> $|d|\le c/((k+1)^2\sqrt\theta R^2)$ gives the same determinant
> bounds after dividing by $\theta^k$ as P7-SECT ⟨1⟩2.
> Indeed $|d^2\theta|R^2$ and $|d\theta|R$ are small there,
> $\Re(1+\theta(a_i+b_j))\ge1$, and the $O(k^2)$ scalar factors
> have bounded product. The physical $d$ is within half this radius
> by $d\sqrt\theta=\ell^{-1/2}$ and the window bound. The two
> amplitudes agree through degree one in $d$. In each matching the
> derivatives at zero of the extra unmatched $P$ factors are
> $\mathrm i(u_i-v_j)$, while the two denominator families give
> $\mathrm i(u_i+u_j)$ and $-\mathrm i(v_i+v_j)$. Their sums
> cancel exactly as in P7-EDGE ⟨1⟩2. Apply Cauchy's estimate to
> the determinant difference for (4).
>
> **⟨2⟩2.** At $k=3$ the integrated bound improves to
> $O_1(d^2\theta^9)$.
>
> **Proof.** On $R\le\theta^{-1/4}$, divide both amplitudes by
> $\theta^3 V(u)V(v)$ as in P7-SECT ⟨1⟩2. These quotients are
> analytic and bounded for $|d|\le D+1$ on a common small polydisc
> in $u,v$ by the same removability and division argument. The
> difference still vanishes to order two in $d$ by ⟨2⟩1, first
> at distinct arguments and then by continuation. It is $O(d^2)$
> uniformly for $|d|\le D$. Restore the two Vandermondes, supplying
> $\theta^6$ times a polynomial in the contour variables. On the
> rest of the windows apply (4) with Gaussian tail beyond
> $\theta^{-1/4}$. It saves every fixed power of $\theta$ while
> retaining $d^2$. The remaining arcs are negligible as in ⟨1⟩2.
>
> **⟨2⟩QED.** For $k\ge4$ integrate (4) using P7-SAD ⟨1⟩5.
> Fixed powers of $k,R$ cost at most an enlargement of $C^k$.
> Summing gives at most
> $d^2\theta^5\sum_{k\ge4}(2C)^k k^{k/2}/k!$.
> Use ⟨2⟩2 for the remaining order.

**⟨1⟩4.** For the state difference
$D_t=U\rho_t U^*-R(B_t)$, one has
$$
 \|D_t\|_1=O(d^2\theta^4),\qquad
 \sum_{q\ge3}\|(D_t)_q\|_1=O(d^2\theta^5),\qquad
 \operatorname{Tr}(D_t)_2=d^2\theta^4(\det M_2+O(\theta)).
$$

**Proof.** The trace of $B_t$ is $O(\theta)$ by P7-SECT ⟨1⟩4,
so it is a positive contraction eventually. The actual truncation
tail at $L+1$ is bounded by
$2(2C\theta)^{L+1}(L+1)^{(L+1)/2}/(L+1)!$
by P7-TRUNC and P7-SECT ⟨1⟩2 with P7-SAD ⟨1⟩5, enlarging $C$
for negligible arcs. The independent tail has a factorial bound.
Both are $o(d^2\theta^5)$ by the polynomial lower bounds in
⟨1⟩2. Orders zero and one coincide. Use ⟨1⟩2–3 in the truncated
sums and note that $q=2$ has positive sign at $m=0$.

**⟨1⟩QED.** Parity $P=(-1)^{N_x}$ is unchanged by the carrier.
The independent state has equal parity probes by P7-X ⟨1⟩1 and
differs in trace norm from the vacuum projection by $O(\theta)$
since its nonempty probability is at most $\operatorname{Tr}B_t$.
Expanding the two probes in $D_t$, the difference is
$2\operatorname{Tr}(D_t)_0-\operatorname{Tr}(P D_t)+O(d^2\theta^5)$.
By zero total trace and ⟨1⟩4 this is
$-2\operatorname{Tr}(D_t)_2+O(d^2\theta^5)$.
Substitute (3) and use strict positivity of $\det M_2$ in
P7-SECT. This proves (1) with a relative error even when the
interaction factor $d^2$ vanishes along the sequence.
