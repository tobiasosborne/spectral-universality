# P2-S · Can one real number per skew torus determine the whole spectrum?

**Inputs.** An unknown [P2-trace](../../glossary.md#p2-trace), including its
real offsets $\kappa,\lambda$. The vacuum has unknown positive integer
multiplicity. For a known sequence of triples $(m_j,x_j,y_j)$ with positive
integer indices and real marked twists and heights, assume

$$
 y_j\longrightarrow\infty,\qquad y_j/m_j\longrightarrow0,\qquad
 0\ne x_j\longrightarrow0,\qquad \log(1/|x_j|)=o(y_j).
 \tag{1}
$$

For a fixed known real $\eta\ne0$ take the exact scalars
$$
 u_j=L_\eta\big(Z(x_j+iy_j)/Z_\square^{m_j}\big),\qquad
 L_\eta(w)=\operatorname{Re}w+\eta\operatorname{Im}w .
 \tag{2}
$$
This is a linear readout of [P2-sample](../../glossary.md#p2-sample).
For a vacuum experiment the equality in (2) is a hypothesis after
the $N$ limit at each fixed word. Any unbounded subsequence of
$(m,x,y)=(d^3,1/d,d)$ with $d\to\infty$ works. No shared Hilbert
space with the microscopic system, rate, turn symmetry, or analytic
continuation in replica number is assumed.

**Output.** The data determine $Z_\square,\kappa,\lambda$, every distinct
dimension $\Delta_\alpha$, all signed spin multiplicities $g_{\alpha,s}$,
and the absolute trace at all real twists and positive heights. Equivalently
they determine the two commuting weight operators up to simultaneous
unitary equivalence. With the cylinder identification of the shifts they
give $c_L=12(\kappa+\lambda)$ and $c_R=12(\kappa-\lambda)$. In the ordinary
[circle](../../glossary.md#circle) convention this gives $c=12\kappa$.
Only the orientation and the marked trace law are used to interpret the
sign. The equal-charge convention agrees with [P2-FK](../../glossary.md#p2-fk),
equation (1.1). There are no imported result IDs.

**⟨1⟩1.** There are finitely many states below any fixed finite upper
bound, and at each level the other, higher levels are exponentially
smaller at large height, uniformly in the real twist.

**Proof.** Write $B(t)=\sum_\alpha g_\alpha e^{-2\pi t\Delta_\alpha}$.
At most $e^{2\pi tD}B(t)$ states have $\Delta\le D$ for any $t>0$.
Order the distinct dimensions increasingly from zero. For $y\ge t$
and a fixed level $D=\Delta_\alpha$ with next level $D'>D$,
$$
 \sum_{\Delta_\beta>D}g_\beta e^{-2\pi y(\Delta_\beta-D)}
 \le e^{2\pi tD} B(t)\,e^{-2\pi(y-t)(D'-D)}.
 \tag{3}
$$
This follows by splitting $y=t+(y-t)$. With no next level the sum is zero.
All twist factors have modulus one, and projection costs at most
$\sqrt{1+\eta^2}$. Along (1) the bound is $o(|x_j|^k)$ for every fixed
nonnegative integer $k$ at that fixed level.

**⟨1⟩2.** The data fix the normalization and the energy shift separately.

**Proof.** Define the real entire functions on the real axis
$$
 A_D(x)=\sum_s g_{\alpha,s}
   [\cos(2\pi x(s-\lambda))+\eta\sin(2\pi x(s-\lambda))],
 \qquad D=\Delta_\alpha .
$$
Here $A_D(0)=g_\alpha>0$. By ⟨1⟩1,
$u_j=Z_\square^{-m_j}e^{2\pi y_j\kappa}(g_0+o(1))$.
The data are eventually positive. In that tail take real logarithms,
first for the base and then for the energy shift,
$$
 \log Z_\square=-\lim_j m_j^{-1}\log u_j,\qquad
 \kappa=\lim_j\frac{\log u_j+m_j\log Z_\square}{2\pi y_j}.
 \tag{4}
$$
The respective discarded errors tend to zero by (1). The second limit
uses the exact value from the first.

**⟨1⟩3.** A residual after any finite number of recovered levels
determines the next dimension and its multiplicity, if it exists.

**Proof.** From $v_j=e^{-2\pi y_j\kappa} Z_\square^{m_j}u_j$ subtract the
terms $e^{-2\pi y_j E}A_E(x_j)$ for all levels already recovered, initially
none. Write $r_j$ for the result. If no levels remain it is identically
zero. Otherwise the least remaining level $D$ exists by ⟨1⟩1 and
$$
 e^{2\pi y_j D}r_j=A_D(x_j)+o(|x_j|^k)
 \quad\text{for every fixed } k\ge0 .
 \tag{5}
$$
It is eventually positive. Thus $D=-\lim_j\log r_j/(2\pi y_j)$ and
$g_\alpha=\lim_j e^{2\pi y_jD}r_j$. The zero test concerns an exact
sequence, with no assertion that finite observations decide termination.

**⟨1⟩4.** At that dimension the first $g_\alpha$ power sums of the
shifted spins can be recovered, including repetitions.

**Proof.** Write $a_k$ for the coefficient of $x^k$ in $A_D(x)$.
Starting with $a_0=g_\alpha$, compute successively
$$
 a_k=\lim_j
 \frac{e^{2\pi y_jD}r_j-\sum_{\ell<k}a_\ell x_j^\ell}{x_j^k}.
 \tag{6}
$$
Taylor's formula for the finite sum and (5) prove (6). The power sum
$\sum_s g_{\alpha,s}(s-\lambda)^k$ is $k!a_k/((2\pi)^k b_k)$ with
$b_{2l}=(-1)^l$ and $b_{2l+1}=\eta(-1)^l$. Every divisor is nonzero.
The recovery uses both quadratures in one fixed linear functional.

**⟨1⟩5.** These sums determine the complete real multiset of shifted
spins and hence the exact term to subtract.

**Proof.** For the $g_\alpha$ shifted spins $w_i$ form the formal
polynomial $\prod_i(1-w_i z)$. Its logarithm has coefficients
$-\sum_i w_i^k/k$ for $k\ge1$. Exponentiation through degree $g_\alpha$
gives all coefficients of the polynomial, including possible zeros at
the high end. Reversing with the specified degree gives the monic
$\prod_i(z-w_i)$, so repeated or vanishing roots cause no ambiguity.
At $D=0$, nonnegative weights force all spins to be zero. Thus every
shifted root there equals $-\lambda$. This fixes $\lambda$ as a real
number without a choice of logarithm of a phase. At all levels add it
back to the roots. Evaluate $A_D(x_j)$ exactly from these finite lists.

**⟨1⟩6.** The resulting list gives the claimed absolute data.

**Proof.** Iterating ⟨1⟩3–5 reaches every finite level by local finiteness.
For each state take $(h,\bar h)=((D+s)/2,(D-s)/2)$. In a joint
orthonormal eigenbasis these weights give diagonal operators with their
usual square-summability domains. Matching the bases at equal weights
gives a joint unitary intertwiner, with arbitrary unitary choices inside
each degenerate block. The recovered sum for $Z(x+iy)$ converges
absolutely at each $y>0$ by the heat hypothesis. Solving the two linear
relations for the conformal shifts gives the stated charges when that
identification holds.

**⟨1⟩QED.** Steps ⟨1⟩1–2 and ⟨1⟩3–6 give a left inverse of (2) on
the specified trace class, also after restriction to any infinite
subsequence satisfying (1).

## Scope

The order of exact limits is essential. For example, a small fixed error
in $\log Z_\square$ is multiplied by $m_j$ in (4). A fitted vacuum term
can swamp every excited level after subtraction. This theorem establishes
injectivity and an inverse on the range, without a noise guarantee or a
test of locality. Unknown twist-dependent phases invalidate (2). For an
anomalous theory the fixed lift and frame are additional data. In the
ordinary case only integral spins and $\lambda=0$ make reduction of
$x$ modulo one automatic.
