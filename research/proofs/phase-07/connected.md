# P7-PAIR · What is the first correction beyond the one-pair state?

**Standing.** Proposed. This extracts the interaction term in a common
spin basis from the exact scattering factors. It uses no estimate fitted
to a charged moment.

**Inputs.** Use the pure wall $\nu=1$ and the uniform parameter sets of
[P7-EDGE](edge.md), with the same static input (S) of
[P7-SAD](saddle.md) and truncation [P7-TRUNC](triangular.md).
Write $\gamma=4\kappa^2$, $B_t^c=J_tB_tJ_t^*$,
$\rho_t^c=(\Gamma J_t) U\rho_t U^*(\Gamma J_t)^*$.
Use decreasing ordered coordinates on the $q$-particle chamber
$X_1>\cdots>X_q>0$ with Lebesgue measure. Thus a normalized exterior
product of orthonormal functions has wavefunction the determinant,
with no factorial. Let $K$ be the translated [front](../../glossary.md#p7-front)
kernel. Use two lists $u,v$ of length $k$, and put
$$
 F_k(u,v)=\det[K(u_i,v_j)],\quad
 D_i=\partial_{u_i}+\partial_{v_i},\quad
 M_k(u,v)=\left(\gamma\binom{k}{2}-\sum_{i=1}^k(k-i)D_i\right)F_k(u,v).
 \tag{1}
$$
Use $M_0=M_1=0$. In a kernel evaluated at $u=(X,Y)$, $v=(X',Y)$
a $D_i$ on a common coordinate differentiates both occurrences.
The order of the entries is part of the formula.

**Output.** The trace-class operator $\mathcal L$ given blockwise by
$$
 \mathcal L_q(X,X')=
 \sum_{m\ge0}(-1)^m\int_{0<Y_1<\cdots<Y_m}
 M_{q+m}\big((X,Y),(X',Y)\big)\,dY
 \tag{2}
$$
has absolutely convergent integrated terms in trace norm, summed also
over $q$, and
$$
 \|\rho_t^c-R(B_t^c)-\ell^{-1}\mathcal L\|_1=O(\ell^{-3/2}).
 \tag{3}
$$
The reference here uses the actual one-pair extended-removal matrix.
It absorbs dispersion, cell placement, the floor and all single-pair
corrections. The assertion concerns the residual in exactly this convention.

## Proof

**⟨1⟩1.** With the variables and normalized factors of P7-SAD (3)–(5),
the second Taylor coefficient of $T_k(h)-\det L(h)$ is
$$
 \left(\gamma\binom{k}{2}+\sum_i(k-i)(a_i+b_i)\right)\det L(0).
 \tag{4}
$$

> **⟨2⟩1.** The coefficient of $h^2$ in $S_\pi$ of P7-EDGE ⟨1⟩2
> is, with $c_i=a_i+b_{\pi(i)}$,
> $$
> -\sum_i(i-1)(a_i+b_i)-\gamma^{-1}\sum_{i<j}c_i c_j .
> $$
>
> **Proof.** The constant is one and the first order vanishes by
> P7-EDGE ⟨1⟩2. The second log coefficients in $P_{ij},F^+_{ij},F^-_{ij}$
> are respectively
> $$
> -(a_i+b_j)+(a_i-b_j)^2/(8\kappa^2),\quad
> -a_i+(a_i+a_j)^2/(8\kappa^2),\quad
> -b_i+(b_i+b_j)^2/(8\kappa^2).
> $$
> In the log quotient the linear terms give the first sum.
> The pure squares cancel. The mixed products are
> $-2\sum_{i<j}(a_i+b_{\pi(i)})(a_j+b_{\pi(j)})$ in units of
> $1/(8\kappa^2)$.
>
> **⟨2⟩2.** For the pure wall, summing the quadratic term only needs
> a rank-one determinant perturbation.
>
> **Proof.** Put $L=L(0)$ and $E_{ij}=1$. Then
> $(a_i+b_j)L_{ij}=1-\gamma L_{ij}$. Therefore the signed sum of
> $\prod_i L_{i,\pi(i)}\sum_{i<j}c_i c_j$ is
> $[z^2]\det((1-\gamma z)L+zE)$. Since $E$ has rank one, the
> determinant equals
> $(1-\gamma z)^k\det L+z(1-\gamma z)^{k-1}Q$, where
> $Q=[z]\det(L+zE)$. By the same permutation expansion its first
> coefficient before this rewrite is $\sum_i(a_i+b_i)\det L$.
> Thus $Q=(k\gamma+\sum_i(a_i+b_i))\det L$, with no invertibility
> assumption. The second coefficient is
> $(-\gamma^2\binom{k}{2}-\gamma(k-1)\sum_i(a_i+b_i))\det L$.
>
> **⟨2⟩QED.** The order-two difference uses only the zeroth order
> of $L(h)$ since $S_\pi-1$ starts at order two. Combining ⟨2⟩1–2
> gives (4), also valid trivially at $k=1$.

**⟨1⟩2.** Through $1\le k=q+m\le1+\lfloor\log\ell\rfloor$, the
difference in P7-EDGE (3) equals
$$
 h^2 \ell^{-k}\sum_Y M_k(u,v)
 \quad\text{as a matrix in the lattice positions, up to }
 O_1\!\left(h^3 A^k k^{k/2}/(q!\,m!)\right).
 \tag{5}
$$
Here $u,v$ are the cut-relative positions of P7-SAD (6), and $Y$
in this sum is the weakly increasing lattice list.

**Proof.** By P7-SAD ⟨1⟩3 the error in using (4) times $h^2$ is
bounded by $h^3 C^k k^{k/2}$ times a fixed polynomial in $k,R$.
Removing the $\eta_t$ factors of (6) costs an additional order
$h^2$ multiplying the retained term, since their summed exponents
are uniformly small on the windows. The discarded integrals satisfy
P7-SAD ⟨1⟩2, and the leading coefficient can be extended to full
vertical lines by Gaussian decay with the same polynomial bounds.
Use P7-SAD ⟨1⟩5 for trace norm. In the leading integral, each
$a_i+b_i$ acts as $-D_i$. Expanding the determinant, integrating
each matched pair as in P7-SAD ⟨1⟩6, and transposing the determinant
gives (1). The coefficient bound also holds directly on the full
lines by (4), the bounded entries of $L(0)$ and Hadamard's inequality.

**⟨1⟩3.** After embedding, the matrix multiplying $h^2$ in (5)
differs from the integral in (2) at that $q,m$ by at most
$h A^k k^{k/2}/(q!\,m!)$ in trace norm. The continuous integral has
norm at most $A^k k^{k/2}/(q!\,m!)$ at every order.

> **⟨2⟩1.** The continuous integral is trace class with that bound.
>
> **Proof.** In the full-line contour representation of ⟨1⟩2 the
> exponential position factors are separated in $X,X'$. Their norms
> on the ordered chambers multiply to $(2d)^{-q}/q!$ and the $Y$
> integral of absolute weights is $(2d)^{-m}/m!$. The remaining
> polynomial and Gaussian integral is bounded as in P7-SAD ⟨1⟩5.
> This proves absolute convergence also before the $Y$ integration
> in trace norm.
>
> **⟨2⟩2.** Cell replacement costs the stated error.
>
> **Proof.** At repeated $Y$ sites both a row pair and a column pair
> coincide in $F_k$. Its value and all first partial derivatives
> vanish there, by differentiating with the other list fixed.
> Accordingly all repeated $Y$ terms of (5) vanish. The embedded
> kernel in (5), omitting $h^2$, equals the integral on the continuous
> ordered chambers with every coordinate rounded down to its cell
> endpoint and with all same-cell collisions excluded within each
> of $X,X',Y$. Indeed the two embeddings supply $\ell^q$ and each
> distinct ordered $Y$ cell has volume $\ell^{-m}$.
>
> Rounding inside the contour integrals changes a vector by at most
> $C k R e^{dk/\ell}/\ell$ times its unrounded absolute envelope in
> pointwise modulus, by integrating the exponentials along the
> displacement. This also applies to the two factors involving $Y$.
> For the excluded cells, under the product envelope with density
> $2d e^{-2d u}$ each pair has probability at most $2d/\ell$ to be
> in the same cell. The collision event is symmetric, so the same
> bound after a union over pairs holds on the normalized ordered
> chamber. Its cost in an external vector norm is $O(k/\sqrt\ell)$,
> and in the common $Y$ integral it is $O(k^2/\ell)$. Expand differences
> of the outer products one factor at a time and integrate as in
> ⟨2⟩1, absorbing the polynomial losses into $A^k$.
>
> **⟨2⟩QED.** This proves both estimates without a smoothness
> assumption on any ordered chamber boundary.

**⟨1⟩4.** The truncation and the coefficient sums have the required tails.

**Proof.** The majorant after summing $q+m=k$ is
$(2A)^k k^{k/2}/k!$. Its tail past $\lfloor\log\ell\rfloor$ is
smaller than every power of $\ell^{-1}$ by Stirling's bound. Use
P7-TRUNC (1), P7-SAD (1) and the independent occupation comparison
of P7-TRUNC for the two states at that cutoff. Their errors obey
the same superalgebraic estimate.

**⟨1⟩QED.** Steps ⟨1⟩1–3 give the coefficient and a summable
$O_1(h^3)$ bound, and ⟨1⟩4 removes the cutoff. This yields (2)–(3).
The rank-one simplification in ⟨1⟩1 uses filling one. A general
two-channel filling needs the unsimplified second coefficient.
