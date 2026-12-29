# P7-TRUNC · How many removal orders control an entire state?

**Standing.** Proposed. This handles growing orders without interchanging an
infinite alternating series with a scaling limit. Compare
[P7-KRV](../../glossary.md#p7-krv), (2.18)–(2.21), and
[KR](../../glossary.md#kr), (5.16)–(5.20), which concern fixed charges.

**Inputs.** Use the positive trace-class blocks of
[P7-REM](removal.md), with both configurations retained and the same cut
at all orders. Define
$$
 T_L(C)=\bigoplus_{q=0}^L\ \sum_{m=0}^{L-q}(-1)^m C_{q,m},
 \qquad
 b_k(C)=\sum_{q+m=k}\operatorname{Tr}C_{q,m}.
$$
Extend by zero on other charges. For comparison let $B$ be any positive
trace-class contraction on the one-particle lattice tail. Let $C^B$ be
(2) of P7-REM with
$\mathcal B_t(P,P')$ replaced by $\det[B(P_i,P'_j)]_{i,j=1}^k$.
All sizes, couplings and times are fixed in the following inequalities.
The trace norm is unhalved.

**Output.** For each integer $L\ge0$,
$$
 \operatorname{Tr} T_L(C)=1,\qquad
 \|\rho_t-T_L(C)\|_1\le 2 b_{L+1}(C).
 \tag{1}
$$
The alternating sum for $C^B$ gives exactly
$R(B)=\lim_{L\to\infty}T_L(C^B)$ in trace norm, with
$b_k(C^B)=2^k e_k(B)\le(2\operatorname{Tr}B)^k/k!$.
Consequently
$$
 \|\rho_t-R(B)\|_1\le
 2 b_{L+1}(C)+
 \sum_{q+m\le L}\|C_{q,m}-C^B_{q,m}\|_1+
 \sum_{k>L}(2\operatorname{Tr}B)^k/k! .
 \tag{2}
$$

**⟨1⟩1.** At total order $k>0$ the diagonal contributions in $T_L(C)$
cancel in pairs.

**Proof.** Fix the whole ordered list $P$ of length $k$, before splitting
it. Call a comparison a descent if $P_i>P_{i+1}$, and a weak ascent
otherwise. A split after $q$ requires descents at $i<q$, weak ascents at
$i>q$, and no restriction at $i=q$. Thus a list occurring at all has
$d$ initial descents followed only by weak ascents, for some
$0\le d\le k-1$. Its two splits are $q=d$ and $q=d+1$, including
the empty-list endpoints. They contribute the *same*
$\mathcal B_t(P,P)$ with opposite signs. Each diagonal sum is finite
by P7-REM. The empty list at order zero contributes one.

**⟨1⟩2.** Inequality (1) holds.

**Proof.** For $q\le L$, truncate P7-REM (1) at $r=L+1-q$. The sum
of the trace norms of the errors is at most $b_{L+1}(C)$. The omitted
positive charges $q>L$ have total trace equal to the negative of the
signed error in the included charges by ⟨1⟩1 and unit trace of the
state. Their norm is at most the same bound. This uses no estimate on
the growth of the individual high-charge blocks.

**⟨1⟩3.** For the determinant comparison,
$C^B_{q,m}\ge0$ and $\operatorname{Tr}C^B_{q,m}=\binom{k}{q}e_k(B)$.

**Proof.** Use the Gram matrices of exterior products of columns of
$B^{1/2}$ with the fixed $Y$ appended in the specified order. Repeated
sites vanish, and every set of $k$ distinct sites occurs on the
diagonal once per choice of its $q$ members. The sum of the principal
minors is the trace of the $k$th exterior power, the elementary
symmetric sum $e_k(B)$. This is bounded by
$(\operatorname{Tr}B)^k/k!$ by expanding the power. The trace bound
also gives convergence of the positive Gram sum.

**⟨1⟩4.** In an orthonormal eigenbasis of $B$ the full alternating sum
for $C^B$ is the independent occupation state.

**Proof.** The operation of summing over the common $Y$ is basis
independent. Explicitly it is the partial trace on $\bigwedge^m$ of
the pullback of $\bigwedge^{q+m} B$ by
$u\otimes v\mapsto u\wedge v$ on
$\bigwedge^q\otimes\bigwedge^m$. This map has norm
$\sqrt{\binom{k}{q}}$ when the $k$th sector is nonzero, by disjoint
supports of its basis rows. The order used for $Y$ changes both wedge
signs together. In an eigenbasis the resulting matrix is diagonal,
since the two lists must coincide outside the common $Y$. For a
fixed occupied set $S$, the entry is
$\prod_{i\in S}\lambda_i$ times the sum over $m$-element subsets
of the complement of the products of their eigenvalues. The alternating
sum multiplies by $\prod_{i\notin S}(1-\lambda_i)$.
Absolute trace-norm convergence follows from ⟨1⟩3. This also proves the
same identity on a continuous half-line in the ordered chamber
normalization, by unitary identification of the exterior powers. There
the kernel with $Y$ integrated in one ordering is the same partial
trace whenever the kernel formula is obtained from a Gram factorization
with integrable squared norms. Indeed expansion in an orthonormal
basis of Gram vectors and Cauchy–Binet pass under the integral by
Cauchy–Schwarz and the diagonal bound in ⟨1⟩3.

**⟨1⟩QED.** Combine ⟨1⟩1–2 and ⟨1⟩3–4 by the triangle inequality.
The truncation estimate is uniform over all inputs with the displayed
bounds. A rate as the time increases still requires order-dependent
control of $b_k(C)$.
