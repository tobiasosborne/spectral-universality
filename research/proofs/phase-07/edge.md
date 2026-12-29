# P7-EDGE · Does the XXZ crossover lift to charged replicas?

**Standing.** Proposed under a specified static identity. This is a
positive answer to the **limiting** question [X1](../../dag.md#x1)
given P7-KRS (4.40), without a Gaussian assumption on the moving tail.
The algebra of the input is stronger than determinantal counting. See
[P7-X](sector-lift.md) for what counting leaves undetermined.

**Inputs.** Use [P7-wall](../../glossary.md#p7-wall),
[P7-front](../../glossary.md#p7-front), [charge](../../glossary.md#charge),
and the exact static identity (S) of [P7-SAD](saddle.md) from
[P7-KRS](../../glossary.md#p7-krs). The modules used are
[P7-REM](removal.md), [P7-TRUNC](triangular.md), P7-SAD and P7-X.
First take the thermodynamic limit at each finite $t$. Then send
$t\to\infty$ with $\Delta=\kappa(2t)^{-1/6}$ at the cut in P7-front.
Use uniformity on arbitrary compact subsets of real $s$ and positive
$\kappa$, for $0\le\nu\le1$ wherever (S) is available. The pure wall
uses $\nu=1$. The cut $\lfloor4t+s\ell\rfloor$ includes its first site.

**Output.** The one-pair matrix $B_t$ of P7-SAD is a positive contraction
for all sufficiently large $t$. With $h=\ell^{-1/2}$, $K=L_{\mu,s}$,
$U$ the direct sum of the carrier rotations of P7-SAD and
$\Gamma J_t=\bigoplus_q\bigwedge^q J_t$, one has
$$
 \|U\rho_t U^*-R(B_t)\|_1=O(h^2),\qquad
 \|(\Gamma J_t) U\rho_t U^*(\Gamma J_t)^*-R(K)\|_1=O(h).
 \tag{1}
$$
This compares actual spin matrix elements in an ordered coordinate
basis. $B_t$ comes from extended annihilators and need not equal the
physical Jordan–Wigner covariance. For every integer $n\ge1$,
$$
 \sup_{|\zeta|\le1}
 \left|Z_n(\zeta)-\det\big[(I-K)^n+\zeta K^n\big]\right|
 =O_n(\ell^{-1}) .
 \tag{2}
$$
For $\nu$ bounded below by a positive constant the estimate is
simultaneous in **all** $n\ge1$ with a common constant. In particular
$Z_2(-1)-Z_1(-1)=O(\ell^{-1})$. The determinant in (2) is unnormalized
by any purity. This statement gives no equality at finite time.

## Proof

**⟨1⟩1.** On the compact parameter sets $\|K\|<1$ with a common
strict gap. For large $t$, $\|B_t\|<1$ and $\operatorname{Tr}B_t$
is bounded.

**Proof.** $K$ is a positive Gram integral of translated Airy functions.
The weight is at most one, strictly smaller for almost every $r>0$.
The unweighted compression is a contraction by the Fourier Airy
identity and Plancherel as in P7-X ⟨1⟩6. Compactness of $K$ excludes
norm one by applying the strict form inequality to a hypothetical
unit eigenvector. The exponential bounds on the translated functions
in P7-SAD ⟨1⟩6 give trace-norm continuity of the Gram integral in
the parameters by dominated convergence. The uniform gap follows.
Now use P7-SAD (1) and positivity from P7-REM.

**⟨1⟩2.** The determinant comparison $C^{B_t}_{q,m}$ has the same
integral as $\widehat C_{q,m}$ with $T_k(h)$ replaced by $\det L(h)$
in P7-SAD (4), and
$$
 \|\widehat C_{q,m}-C^{B_t}_{q,m}\|_1
 \le h^2\frac{A^k k^{k/2}}{q!\,m!}
 \quad (1\le k=q+m\le1+\lfloor\log\ell\rfloor).
 \tag{3}
$$

> **⟨2⟩1.** The integral substitution implements the determinant.
>
> **Proof.** Expand the determinant under the integral. The bra variable
> $a_i$ couples to $b_{\pi(i)}$ in a permutation term. All contours and
> one-variable factors agree with the corresponding entries of $B_t$.
> Integration separates the pairs and summation restores the determinant
> transposed, with identical scalar value. This applies also to the
> initial contours and their discarded parts by P7-SAD ⟨1⟩1–2.
>
> **⟨2⟩2.** The difference in amplitudes has zero Taylor coefficients
> at orders zero and one.
>
> **Proof.** In a permutation term of (4) the factor in addition to
> $\prod_i L_{i,\pi(i)}(h)$ is
> $$
> S_\pi(h)=\frac{\prod_i\prod_{j\ne\pi(i)}P_{ij}}
>                 {\prod_{i<j}F^+_{ij}F^-_{ij}}.
> $$
> All normalized factors equal one at zero. Their derivatives are
> $i(a_i-b_j)/(2\kappa)$, $i(a_i+a_j)/(2\kappa)$ and
> $-i(b_i+b_j)/(2\kappa)$ respectively, where the $i$ multiplying
> parentheses denotes the imaginary unit. The numerator and denominator
> log derivatives both equal
> $\mathrm i(k-1)\sum_i(a_i-b_i)/(2\kappa)$. Hence $S_\pi'(0)=0$.
>
> **⟨2⟩QED.** Use ⟨2⟩1–2 to cancel the first two coefficients, then
> apply the **determinant** bounds of P7-SAD ⟨1⟩3–5 to the Taylor
> remainder. The $r_*^{-2}$ loss is a fixed polynomial in $k,R$.
> Summing absolute estimates over permutations instead would lose
> the required order dependence. This proves (3).

**⟨1⟩3.** The first estimate of (1) holds.

**Proof.** Apply P7-TRUNC (2) after carrier rotation with
$L=\lfloor\log\ell\rfloor$. The sum of the bounds in (3) is at most
$h^2\sum_{k\ge1}(2A)^k k^{k/2}/k!$, finite by the ratio test or
Stirling's formula. P7-SAD (1) bounds the truncation error at $L+1$
by twice a term of this same series without $h^2$. That term and the
factorial comparison tail are smaller than every power of $\ell^{-1}$
as $\ell\to\infty$.

**⟨1⟩4.** The independent occupation map on positive contractions
extends to an entire map of trace-class operators with
$\|R(B)\|_1\le\exp(2\|B\|_1)$ for the extension. It is uniformly
Lipschitz in trace norm on each bounded ball.

**Proof.** Use the alternating sum from P7-TRUNC ⟨1⟩4 for arbitrary
trace-class $B$. Each exterior term is a continuous homogeneous
polynomial by restriction of the tensor power. Its trace norm is
$e_k(|B|)$ by singular value decomposition. Pullback by the wedge
multiplication map and partial trace increase the bound by at most
$\binom{k}{q}$, by duality for partial trace. Summing yields the
exponential bound and absolute convergence uniformly on bounded balls.
On positive contractions this extension agrees with the state by
P7-TRUNC. Cauchy's estimate on the complex unit disc in each unit
direction bounds the derivative uniformly on each ball, proving
the Lipschitz estimate. The map intertwines isometric embeddings,
including extension by zero, by the exterior formula on positive
contractions. Combine this with P7-SAD (1) and ⟨1⟩3 for the second
estimate of (1).

**⟨1⟩5.** The leading change in the one-pair matrix after embedding
is antisymmetric under transpose in the real position basis,
$$
 J_t B_t J_t^* = K+h V+O_1(h^2),\qquad V^T=-V .
 \tag{4}
$$
Here $O_1$ denotes a trace-norm error.

**Proof.** In the proof of P7-SAD ⟨1⟩6 keep the next term of
$L_{11}(h)$, which is
$$
 -2\mathrm i\kappa\nu^2(a-b)/(a+b+4\kappa^2)^2.
$$
This follows by expanding $d_1/h^2=d_0/h^2+4\kappa^2P_{11}$.
All other corrections from the floor, cells, contour and phase are
$O_1(h^2)$ as in P7-SAD ⟨1⟩3–6. Interchanging $a,b$ interchanges
the position arguments and reverses the sign of the retained term.
The same Gaussian estimates bound $\|V\|_1$ uniformly.

**⟨1⟩6.** The first variation of every charged comparison moment
in the direction $V$ vanishes.

**Proof.** Put
$\Phi_{n,\zeta}(B)=\operatorname{Tr}(R(B)^n\zeta^N)$ on the
complex extension of ⟨1⟩4. Transposition commutes with the exterior
formula in real orthonormal bases, so $\Phi_{n,\zeta}(B^T)=
\Phi_{n,\zeta}(B)$ by the charge decomposition. Thus
$\Phi_{n,\zeta}(K+zV)$ is even in $z$. On bounded trace-norm balls
the function is bounded uniformly for $|\zeta|\le1$ and fixed $n$
by ⟨1⟩4. Cauchy's estimate and (4) therefore give an $O_n(h^2)$
change. The actual charged moments differ from the comparison with
$B_t$ by $O(n h^2)$ by telescoping powers in ⟨1⟩3. Apply P7-X ⟨1⟩1
to the comparison at $K$ to get (2).

**⟨1⟩7.** If $\nu\ge\nu_0>0$ the bounds of ⟨1⟩6 are uniform in $n$.

**Proof.** Every $K$ in this compact family has a nonzero eigenvalue
strictly below one, hence $\|R(K)\|<1$ by the independent occupation
formula. Compactness and ⟨1⟩4 give a common bound $r<1$ even on a
small complex trace-norm neighborhood. There
$|\Phi_{n,\zeta}(B)|\le\|R(B)\|_1 r^{n-1}$, so the Cauchy estimates
are uniform. The two physical operators in ⟨1⟩3 have norms uniformly
below one for large $t$ by (1). The telescoping estimate then uses
a bounded factor $n(r')^{n-1}$ for some $r'<1$.

**⟨1⟩QED.** Steps ⟨1⟩1–4 give trace-norm convergence of the states
in specified coordinates. Steps ⟨1⟩5–7 prove (2) with the improved rate.
Use $(1-\lambda)^2-\lambda^2=1-2\lambda$ mode by mode for the parity
conclusion. The physical transfer uses the mixed static germ, not a
deduction of Gaussianity from the particle process.
