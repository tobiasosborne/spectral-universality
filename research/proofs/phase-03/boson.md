# P3-BOSON · Do compact-boson probes distinguish the unmarked sources?

**Inputs.** Let $r\ge1$ be the number of real compact bosons.
Use connected oriented surfaces with the fixed smooth frames of
[P4-frame](../../glossary.md#p4-frame). For a genus-$h$ surface $Y$
write its normalized period matrix as $\Omega=X+iV$, with real
symmetric $X$ and positive definite $V$. Use
[P3-RR](../../glossary.md#p3-rr), same notes §12, Theorems 12.16–17
and 12.19, and [P3-Torelli](../../glossary.md#p3-torelli).
Vary a positive real symmetric $r\times r$ matrix $G$ and a real skew
matrix $B$. The physical input is precisely the following scalar formula,
in units $\alpha'=1$, as in [P2-Nar](../../glossary.md#p2-nar)
§3.1 (3.1), Appendix (A.22)–(A.24). With $w_p,n_p\in\mathbb Z^h$
and $v_p=n_p+\sum_q B_{pq}w_q$, take
$$
U_{G,B}(Y)=C_r(Y)
\sum_{n,w}\exp\left[-\pi\sum_{p,q}
  \big((G^{-1})_{pq}v_p^t Vv_q+G_{pq}w_p^t Vw_q\big)
       +2\pi i\sum_p n_p^t Xw_p\right].                               \tag{1}
$$
Assume this defines the same scalar in all symplectic bases with the
appropriate nonzero oscillator prefactor $C_r(Y)$, independent of
$G,B$ in the chosen period basis. Require $C_r(\bar Y)=\overline{C_r(Y)}$
in conjugate bases for the reflection assertion. A sphere contributes
one. Any extra target-dependent Euler factor has to be fixed in (1)
or cancelled in the ratios. For the transfer conclusion use
[P3-TRANSFER](transfer.md) and [P3-FREE](free.md). No assumption about
an average over parameters, realization on a spin chain or convergence
of a path integral is needed for the series argument.

**Output.** For any finite set of pairwise nonisomorphic oriented compact
curves of genera at most $H$, the functions
$(G,B)\mapsto U_{G,B}(Y)$ are complex linearly independent when
$r\ge2H$. Restriction to any nonempty open parameter set suffices.
Reflection gives conjugation. In particular at the bases of P3-FREE
and degree bound $D$, **one fixed rank**
$r\ge2(1+D(g-1))$ suffices for linear independence of all the ordered
transfer words on these probes. This holds both before and after the
replica division by $U_{G,B}(\text{base})^{\text{total degree}}$,
on open sets off the denominator zeros. The empty word is allowed.

**⟨1⟩1.** Poisson summation in momentum gives a joint expansion by
a real positive Gram form and a signed integral alternating form.
Put $u=(w,b)\in\mathbb Z^{2h}$ and define
$$
\begin{aligned}
H_Y(u,u')&= w^t V w'+(b-Xw)^t V^{-1}(b'-Xw'),\\
E(u,u')&=w^t b'-b^t w'.
\end{aligned}
$$
Then with $C'_r(Y)=C_r(Y)(\det V)^{-r/2}$ one has
$$
\frac{U_{G,B}(Y)}{(\det G)^{h/2}} =
C'_r(Y)\sum_{u_1,\ldots,u_r}
 e^{-\pi\operatorname{tr}(G Q)}\,
 e^{-2\pi i\sum_{p<q}B_{pq}J_{pq}},
\qquad Q_{pq}=H_Y(u_p,u_q),\quad J_{pq}=E(u_p,u_q).                 \tag{2}
$$

**Proof.** Write $A=G^{-1}\otimes V$, $s_p=\sum B_{pq}w_q$ and
$z_p=Xw_p$. The Fourier coefficient at $b$ of the periodized Gaussian
$e^{-\pi(n+s)^t A(n+s)+2\pi i n^t z}$ is
$(\det A)^{-1/2}e^{-\pi(b-z)^tA^{-1}(b-z)+2\pi i(b-z)^ts}$
by translation and the Gaussian integral. Its absolutely convergent
Fourier series at zero gives the summation identity.
Here $z^ts=0$ by skew symmetry. The $b^ts$ term gives the minus sign
in (2), and the determinant gives the displayed powers.
All real-parameter sums converge locally normally by positive definite
Gaussian bounds, including the sum over $w$. They are real analytic
since a small complex neighbourhood of each real parameter preserves
a positive lower bound on the real part of the quadratic decay form.
For the conjugate curve use periods $-\bar\Omega$ with the second
half of the homology basis reversed. Equation (1) is then conjugated.

**⟨1⟩2.** At fixed genus, a linear relation forces cancellation of
the coefficient of every pair $(Q,J)$ in (2).

**Proof.** Analytic continuation over the connected real parameter domain
extends an identity on any open set. Divide out the common determinant
power. Fourier projection in the independent $B_{pq}\bmod1$ fixes $J$.
Choose $G_0>0$ so distinct $Q$'s have distinct traces against it,
avoiding countably many proper hyperplanes. At $G=tG_0$, the exponents
$\pi\operatorname{tr}(G_0 Q)$ are locally finite with finite counts
of tuples, by positivity. Isolate the least exponent by multiplying by
its inverse exponential and sending $t\to\infty$, with dominance from
the sum at $t=1$. Remove that term and repeat in increasing order.

**⟨1⟩3.** Each curve of genus $h$ has a pair $(Q,J)$ distinguishing
it from **all** other oriented curves of that genus.

**Proof.** Take an ordered integral basis in the first $2h$ slots,
zeros in any remaining slots. A tuple on another curve with the same
pair must also start with an integral basis, since the determinant
of the alternating matrix on these slots is one and would be the
square of the index. The resulting integral isomorphism preserves
both $H_Y$ and $E$. Under $u\mapsto b-\Omega w$ these are the real
and imaginary parts of the Hermitian form
$\bar z^t V^{-1} z'$ on the period lattice. Thus the isomorphism
preserves the complex structure as well (multiplication by $i$ is
specified by the two forms). It gives an isomorphism of principally
polarized Jacobians. By Torelli the oriented curves are isomorphic.
For $h=1$ the Jacobian itself is the curve after choosing any origin,
and $h=0$ has a single class. Each selected pair occurs a finite positive
number of times, so the nonzero prefactor and ⟨1⟩2 force its coefficient
in a relation to vanish.

**⟨1⟩4.** Distinct powers of $\det G$ can be separated even in finite
linear combinations of products of these probes.

**Proof.** At fixed $B,G_0$ and $G=tG_0$, expand the products of (2).
There are finitely many powers $t^{r h'/2}$ where $h'$ is the sum
of the genera of the factors. Below any fixed exponential cost only
finitely many tuples occur. At the smallest cost divide by its exponential
and the largest power of $t$, and send $t\to\infty$. The remaining
exponential tail tends to zero faster than any fixed power by the
positive gap to the next cost and absolute summability at $t=1$.
Remove that power's coefficient and continue down the finite power list
and then up the costs. Thus in an identity the terms for each total
genus vanish separately. This proves the first assertion by ⟨1⟩2–3.

**⟨1⟩5.** The same probes detect every nonzero linear combination of
transfer words in the output.

**Proof.** Before normalization the words are linear combinations of
a finite list of source values of genus at most $1+D(g-1)$. Their
grouped coefficient matrix has full row rank by P3-FREE ⟨1⟩5. After
normalization, clear the common denominator by multiplying by
$U_{G,B}(\text{base})^D$. In a term of degree $m$ this inserts $D-m$
base factors. Its total genus is
$$
1+m(g-1)+(D-m)g=1+Dg-m.
$$
By ⟨1⟩4 each $m$ therefore vanishes separately in any relation.
Divide out its common base factors, allowed on a nonempty open set
since (1) is strictly nonzero at $B=0$. Now use the fixed-genus result
and full row rank again. This proof needs the rank bound only for
one **connected** source at a time. Any target-dependent nonzero
Euler multiplier cancels since the lifted Euler characteristic
multiplies by $m$.

**⟨1⟩QED.** The expansion and the distinguishing coefficient in
⟨1⟩1–3, followed by ⟨1⟩4–5, prove all assertions.

## Interpretation

One varies the target data of the compact bosons at fixed rank. This is
a test of claimed universal identities across theories. It is not a
protocol for varying the dynamics of one unknown vacuum. The proof uses
the signed skew coupling. Replacing the sum by an average over $B$ would
remove the full-rank alternating coefficient used in ⟨1⟩3. A finite list
of parameter choices with nonsingular evaluation matrix exists by linear
independence, without a lower bound here on its smallest singular value.
