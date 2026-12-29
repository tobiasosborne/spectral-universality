# P7-PAR · A signed discrepancy invisible in the counting limit

**Standing.** Proposed. This answers the parity test of
[X1](../../dag.md#x1) at the next order. The limiting equality and a
strict finite-time inequality are compatible.

**Inputs.** Use [P7-PAIR](connected.md), [P7-EDGE](edge.md),
[P7-TRUNC](triangular.md), [P7-X](sector-lift.md) and their pure-wall
hypotheses, in particular the static germ (S) from
[P7-KRS](../../glossary.md#p7-krs). Keep
$\ell=(2t)^{1/3}$, $\gamma=4\kappa^2>0$. Let $\lambda_j,\phi_j$ be the
eigenvalues and real orthonormal eigenfunctions of the translated
weighted Airy operator $K$ in [P7-front](../../glossary.md#p7-front).
Set
$$
 d_j=-\langle\phi_j,(\partial_s K)\phi_j\rangle
     =\lambda_j|\phi_j(0)|^2 .
$$
No spectral simplicity, spectral gap between levels or avoidance of
half occupancy is assumed.

**Output.** Using the unnormalized charged moments of the **spin tail**,
$$
\begin{aligned}
 Z_2(-1)-Z_1(-1)&=\ell^{-1}\mathcal P(s,\kappa)+O(\ell^{-3/2}),\\
 \mathcal P(s,\kappa)
 &=-2\sum_{i<j}
  \big(\gamma\lambda_i\lambda_j+d_i\lambda_j^2+d_j\lambda_i^2\big)
           \prod_{l\ne i,j}(1-2\lambda_l).
\end{aligned}
\tag{1}
$$
This series is absolutely convergent and independent of basis choices.
The error is uniform on the compact parameter sets of P7-PAIR.
If $\|K\|<1/2$ then $\mathcal P<0$, hence at each such fixed cut and
crossover the parity-weighted purity is strictly **less** than mean
parity at all sufficiently late finite times. This includes all
sufficiently large positive $s$ for each fixed $\kappa>0$.
The coefficient is determined by the weighted kernel, with no free
replica parameter.

## Proof

**⟨1⟩1.** The spectral notation and the boundary evaluations are valid.

**Proof.** Write $K$ as the Gram kernel of the vectors
$g_u(r)=e^{-\gamma r/2}\operatorname{Ai}(s+u+r)$ on $r\ge0$.
The vertical contour representation in
[P5-AENT](../phase-05/airy-growth.md) ⟨1⟩1 bounds every fixed
derivative by $C e^{-d(u+r)}$ for any fixed $d>0$ on compact real
cut sets. Thus $K$ is differentiable in trace norm and
$\partial_s K=(\partial_u+\partial_v)K$ at the kernel level.
The nullspace is zero. Indeed $\int_0^\infty\operatorname{Ai}(s+u+r)
f(u)\,du$ is entire in $r$ for $f\in L^2$ and would vanish on
$r\ge0$ almost everywhere. It would then vanish on all of $\mathbb R$,
forcing $f=0$ by the full Airy isometry in P7-X ⟨1⟩6. To identify
that $L^2$ transform with the integral, truncate $f$ first and use
local uniform convergence of the integrals and Plancherel convergence.

All eigenfunctions therefore have smooth decaying representatives by
the eigenvalue equation. In a real eigenfunction, the two position
derivatives give $2\lambda_j\int\phi_j\phi'_j=-\lambda_j|\phi_j(0)|^2$.
In particular $\sum_j d_j\le\|\partial_s K\|_1<\infty$.
The boundary spectral expansion holds pointwise. In fact the vectors
$\lambda_j^{-1/2}\int g_u\phi_j(u)\,du$ are an orthonormal basis for
the closed linear span of the $g_u$, since a vector orthogonal to them
has continuous scalar products with $g_u$ vanishing almost everywhere.
Parseval gives $K(0,0)=\sum_j\lambda_j|\phi_j(0)|^2$ and the analogous
mixed evaluation. The resolvent kernel $K(I-K)^{-1}$ has these same
expansions with $\lambda_j/(1-\lambda_j)$, by the strict gap of
P7-EDGE ⟨1⟩1 and the uniformly convergent geometric expansion on
bounded position sets.

**⟨1⟩2.** Let $J_q(r)$ be the charge $q$ block of $R(rK)$ for
$r$ near one, $J_q=J_q(1)$ and $G_q=J'_q(1)-qJ_q$. Let
$H[J_{q+1}]$ denote its kernel with last bra and ket coordinates
fixed at zero. Then P7-PAIR (2) obeys
$$
 \mathcal L_q=\tfrac{\gamma}{2}J''_q(1)
 -\sum_{i=1}^q(q-i)D_i J_q
 -\partial_s G_q+H[J_{q+1}] .
 \tag{2}
$$

> **⟨2⟩1.** In the alternating series for $J_q(r)$, each term of
> P7-TRUNC ⟨1⟩4 scales by $r^{q+m}$.
>
> **Proof.** This is homogeneity of the determinant $F_{q+m}$.
> Its $s$ derivative before integration is the sum of all $D_i$.
> All derivatives used here, including external position derivatives
> and fixed boundary values, are permitted by the full-line contour
> estimates in P7-PAIR ⟨1⟩3. Each derivative costs a fixed polynomial
> in the order and contour lengths, and fixing one common coordinate
> replaces $m!$ by $(m-1)!$ in the bound. These losses remain summable
> locally uniformly for bounded $r$.
>
> **⟨2⟩2.** The derivative part of P7-PAIR (1) gives the last three
> terms in (2).
>
> **Proof.** At $k=q+m$, write
> $$
> -\sum_i(k-i)D_i
> =-\sum_{i\le q}(q-i)D_i - m\sum_{i=1}^k D_i
>   +\sum_{j=1}^m j D_{q+j}.
> $$
> The second term sums to $-\partial_s G_q$ by ⟨2⟩1. Integrate the
> last term in $0<Y_1<\cdots<Y_m$. Coincident coordinates force the
> determinant to vanish. The only surviving face is $Y_1=0$ and has
> coefficient $-1$ after integration. The alternating sign for $m$
> then becomes that for $m-1$, giving $H[J_{q+1}]$. Equality of
> kernel values at the boundary follows from the same estimates.
>
> **⟨2⟩QED.** The remaining multiplier
> $\gamma\binom{k}{2}$ gives $\gamma J''_q(1)/2$ by ⟨2⟩1.
> Combining with ⟨2⟩2 proves (2).

**⟨1⟩3.** In the exterior eigenbasis write $S$ for the occupied finite
set, $n_i=1_{\{i\in S\}}$, $t_i=2n_i-1$,
$p_i(0)=1-\lambda_i$, $p_i(1)=\lambda_i$,
$p_S=\prod_i p_i(n_i)$ and $p_S^{\widehat {ij}}=\prod_{l\ne i,j}p_l(n_l)$.
Then
$$
 \langle S|\mathcal L|S\rangle
 =\sum_{i<j}p_S^{\widehat {ij}}
 \left\{\gamma\lambda_i\lambda_j t_i t_j
       -d_i\lambda_j t_i(1-n_j)
       -d_j\lambda_i t_j(1-n_i)\right\}.
 \tag{3}
$$

> **⟨2⟩1.** The external derivative in (2) contributes zero to this
> diagonal, and $J''_q(1)$ gives twice the pairwise second product
> terms.
>
> **Proof.** The real normalized wavefunction $\phi_S$ is an eigenfunction
> of $J_q$ with eigenvalue $p_S$. Differentiating the kernel in one
> output coordinate against it gives $p_S\partial_{X_i}\phi_S$.
> The bra derivative gives the same diagonal inner product.
> Integrate the resulting derivative of $\phi_S^2$ on the chamber.
> The collision faces vanish, infinity gives zero and the only lower
> face at zero has coefficient $q-i=0$. For $J''_q(1)$ differentiate
> $\prod_l p_l(n_l)$ twice with $\lambda_l$ replaced by $r\lambda_l$.
> Each pair contributes $2\lambda_i\lambda_j t_i t_j p_S^{\widehat {ij}}$.
>
> **⟨2⟩2.** The remaining diagonal of (2) is the sum of the two
> terms involving $d_i,d_j$ in (3).
>
> **Proof.** At the current $s$, the diagonal of $G_q$ is
> $-\sum_{j\notin S}p_{S\cup\{j\}}$. Its derivative in the **fixed**
> eigenbasis is computed by differentiating this product formula
> with $\lambda_i'=-d_i$. Indeed the map is trace-norm analytic by
> P7-EDGE ⟨1⟩4. The diagonal functional is invariant under conjugation
> by independent signs of the eigenvectors, so its derivative at a
> diagonal operator annihilates each off-diagonal matrix unit.
> Approximate a trace-class direction by finite compressions and use
> continuity. No differentiated choice of eigenvectors is needed.
>
> The diagonal of $H[J_{q+1}]$ equals
> $\sum_{j\notin S}p_{S\cup\{j\}}|\phi_j(0)|^2$.
> Indeed $J_{q+1}$ is $\det(I-K)$ times the exterior power of
> $K(I-K)^{-1}$ by P7-X ⟨1⟩1. Inserting the boundary point and
> integrating the other legs against $\phi_S$ gives the determinant
> on those modes plus the boundary row and column, by multilinearity
> of the exterior pairing. The boundary Schur complement subtracts
> $\sum_{j\in S}\lambda_j|\phi_j(0)|^2/(1-\lambda_j)$ from the
> full resolvent diagonal of ⟨1⟩1. This gives the stated sum.
>
> Thus the derivative of the factor $\lambda_j$ in
> $p_{S\cup\{j\}}$ cancels this boundary insertion exactly.
> Differentiating the other factors leaves
> $-\sum_{j\notin S}\sum_{i\ne j}\lambda_j d_i t_i p_S^{\widehat{ij}}$.
>
> **⟨2⟩QED.** These computations give (3). All pair sums converge
> absolutely even after summing absolute values over $S$. For each
> fixed pair the other factors sum to one, there are four pair states,
> and both $\sum\lambda_i$ and $\sum d_i$ are finite.

**⟨1⟩4.** The coefficient of $\ell^{-1}$ in the parity difference is
$\sum_S(-1)^{|S|}(2p_S-1)\langle S|\mathcal L|S\rangle$.

**Proof.** The embeddings preserve charge. Expand both traces by
P7-PAIR (3) and use cyclicity and commutation with parity. The pure
comparison difference is zero for every $B_t^c$ by P7-X ⟨1⟩1.
Replacing the reference in the linear term by $R(K)$ costs
$O(\ell^{-3/2})$ by P7-EDGE (1). Products with two corrections are
$O(\ell^{-2})$ by the trace norm bounds.

**⟨1⟩5.** The sum in ⟨1⟩4 gives (1).

**Proof.** For the spectator modes the signed sums for either
$p_l(n_l)$ or its square equal $1-2\lambda_l$. For one marked mode,
the signed sums of $t_i$ and $1-n_i$ are $-2,1$. With the additional
$p_i(n_i)$ factor they are $-1,1-\lambda_i$. Thus applying
$2p_S-1$ and summing the marked modes gives $-2$ on $t_i t_j$ and
$2\lambda_j$ on $t_i(1-n_j)$, and the exchanged value on the other
term. Substitute into (3) using its absolute summability.

**⟨1⟩QED.** Steps ⟨1⟩1–5 prove the expansion. Its basis independence
also follows from its trace expression in ⟨1⟩4. For $\|K\|<1/2$
all spectator products are strictly positive by $\sum\lambda_i<\infty$,
and at least two eigenvalues are positive by ⟨1⟩1. This yields the
strict sign. The Gram integral gives $\|K\|\le\operatorname{Tr}K\to0$
as $s\to+\infty$ at fixed $\kappa$. No sign is asserted here across
all half-occupation crossings, and (1) is a fixed-cut expansion.
