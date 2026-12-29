# P8-SEWLOW · Are the cylinder orders and precision losses necessary?

[Register](../../dag.md#p8-sewlow) · [Graded sewing](sew.md)

**Inputs.** In the scalar model of [P8-SEW](sew.md) fix
$\ell\ge1$ independent edges, zero spins, known trace-one spectrum
and $|A_{\mathbf j}|\le1$. On each edge the target is the same
simple weight $b$ with $0<b<1/2$. All other weights are at
distance $\ge g$ from $b$ for a fixed sufficiently small $g>0$.
Allow a fixed larger vacuum $v>b+g$ with $v+b<1$.
Use the sorted envelope of [P8-LOW](lower.md) with $a=b,r=1$,
its stated lower-bound constants and parameters $A,\beta$.
Assume $g<b/2$. The oracle gives just the numbers
$Y_{\mathbf k}$ in (1) of P8-SEW at arbitrary positive integer
lengths, without insertions of extra copies of the unknown vertex.
Recover the selected scalar to absolute error $\xi$ uniformly.
Use the same notions of minimal maximum **total** order and
supremal common deterministic error as in P8-LOW, replacing the
query index by $|\mathbf k|$. The minimum is over protocols,
with the supremum of resource use over spectra and arrays.

**Output.** Both expansions of P8-LOW (1) hold with $a=b,r=1$
and $L=\log(1/\xi)$. The lower bound persists even requiring
$\sum_{\mathbf j}|A_{\mathbf j}|\prod_e p_{j_e}^{-u}\le1$ for
any prescribed finite $u\ge0$. For fresh signs of mean a chosen
quadrature of $Y_{\mathbf k}/2$, the log optimal worst-case expected
shot count at fixed failure probability $0<\alpha\le1/4$ equals
twice the expansion for log inverse precision with the same order
of remainder. Step 5 gives the corresponding sharp constant for a
uniform high-temperature heat bound. No claim concerns unrestricted
sewing access or realizability as geometric CFT vertices.

**⟨1⟩1.** With $F(L)$ and $n_\pm$ of P8-LOW step 2 at $r=1$,
$M=n_+$ suffices with common noise $c_0\xi b^M M^{-D}$ for
suitable fixed $c_0>0,D>0$.

**Proof.** In P8-SEW take $c_e=b$, $\rho=1/M$ and $a=b-2/M$
for sufficiently large $M$. The separation hypotheses hold,
$\mu^{-1}$ grows only polynomially in $M$ and $(b/a)^M=O(1)$.
For the numerator tail, bound the absolute coefficient of each
factor in P8-SEW step 2 at exponent $j+1$ by $p_i e_j$ before
summing $i$, using the full elementary symmetric coefficient $e_j$.
Thus the total tail is bounded by the degree-above-$M-\ell$ tail
of $R^\ell D_+(R)^\ell$, where $D_+(z)=\prod_i(1+p_i z)$ and
$R=1/a$ is bounded. The proof of P8-LOW step 1 applies to the
$\ell$-fold product. In its product estimate multiply the log
bound by $\ell$ before subtracting $n\log z_n$. For $A=\beta=1$
use $\ell^n/n!$ instead. This preserves
$-A M(\log M)^\beta+O(M(\log M)^{\beta-1})$. Hence both tails
are $o(\xi M^{-D'})$ for every fixed $D'$ with a sufficiently
large plus constant. The spectral data are exact, and
$O(M^\ell)$ amplitude errors enter. P8-SEW (2)–(3) with $D$
large and $J=O(1+L)$ give the claim. With real input constants
use exact data or interval refinements with the same slack.

**⟨1⟩2.** There is an admissible finite spectrum containing $b$,
$n=n_-$ light weights $x_i$ and other fixed-count weights, with
a signed array on the first edge satisfying
$$
 a_b=2\xi,\qquad
 \sum_{x\in\{b,x_1,\ldots,x_n\}} a_x x^k=0\quad(0\le k<n).
                                                               \tag{1}
$$
Its weighted absolute sum tends to zero even with the penalty $x^{-u}$.

**Proof.** Use the light roots of $Q_n$ in P8-LOW step 3 at
$a=b,r=1$, including the choice of $\tau$ there. Retain the single
target $b$ exactly, add the optional vacuum and the equal residual
weights as in its step 5. Take $c$ small enough for positive
residual mass. The other weights are either at most $b/8$ or the
specified vacuum for all sufficiently large $n$. Define
$$
 P(x)=(x-b)Q_n(x),\qquad a_x=2\xi\,Q_n(b)/P'(x)
$$
on the selected $n+1$ simple roots. Interpolate the polynomial
$z^k$ at these roots and compare the degree-$n$ coefficient.
This proves (1). At a light root $x_i$,
$$
 |Q_n'(x_i)|\ge 4 n(\tau/4)^n/\tau
$$
by differentiating $\cos(n\theta)$ with respect to $\cos\theta$.
Use $|x_i-b|\ge b/2$, $0<Q_n(b)\le b^n$ and $x_i>\tau$.
The resulting weighted sum is bounded by a fixed constant times
$\xi(b^{-u}+ b^n\tau^{1-u}(4/\tau)^n)$.
This tends to zero by the minus margin in P8-LOW step 3,
since $|\log \tau|=O((\log n)^\beta)=o(n)$. This calculation is
uniform for each fixed $u$.

**⟨1⟩3.** All remaining moments of this array have modulus
$\le C_1 \xi b^n$ uniformly in order. The construction extends to
$\ell$ edges with the target coefficient $2\xi$ unchanged.

**Proof.** The partial fraction expansion of $1/P$ at infinity
gives
$$
 \sum_{k\ge0}\left(\sum_x a_x x^k\right) z^k
     =\frac{2\xi Q_n(b)z^n}{\prod_x(1-zx)} .
$$
The reciprocal product has nonnegative coefficients and value at
one at most $\exp(1/(1-b))$ using $\sum_x x\le1$ and $x\le b$.
On all other edges put just the indicator of the index of $b$.
This multiplies the weighted sum by the fixed factor
$b^{-u(\ell-1)}$ and the readings by powers of $b$. Thus all
nonzero readings require $|\mathbf k|\ge n+\ell-1$.
These coefficients are realizable by a diagonal finite operator
on $\ell$ input and $\ell$ output copies closing each output to its
corresponding input, with zero elsewhere. The stated norm bound
also allows fixed positive shortening in the diagonal weight scale.
It does not require the vertex to come from a surface.

**⟨1⟩4.** The arrays of opposite signs give the sharp bounds.

**Proof.** Their targets are separated by $4\xi$. By steps 2–3
both transmit exactly the zero sequence below the specified order
and both can return zeros at all orders with errors $C_1\xi b^n$.
Combining with step 1 absorbs the polynomial factor in
$O(F(L)/\log L)$ in log precision as in P8-LOW step 7.
Apply [P8-RAW](raw.md) (2) to the opposite sign oracles, whose
per-shot mean difference is at most $C_1\xi b^n$ and means have
modulus at most $1/2$. This gives the lower shot bound.
For the upper, use P8-RAW step 1 with $O(M^\ell)$ coordinates
and the precision of step 1. Its log overhead is $O(\log M)$
at fixed confidence, proving the assertion.

**⟨1⟩5.** Replace the sorted envelope by
$\sum_j p_j^t\le U e^{A_0/t}$ for all $0<t\le1$ with $A_0>0$
and sufficiently large $U$. The same expansions hold for this
class with $\beta=2$ and $A=1/(4A_0)$. This heat-only replacement
also holds in P8-LOW at general $r$ and P8-SEP for the separated
class with their interior assumptions.

**Proof.** For the upper tail use P8-SEW (5) or [P8-CIRCLE](circle.md)
step 6. The same choice $\sigma=2A_0/\log n$ gives the leading
coefficient $-1/(4A_0)$ of $n(\log n)^2$ in the log remainder
with $O(n\log n)$ error, exactly the precision needed in the
expansion of $n_+$. For all the lower constructions the fixed
prefix contributes at most its length. With $2c\le1$ the light
cloud contributes at most
$$
 n\exp[-t(\log n)^2/(4A_0)]\le e^{A_0/t}
$$
by completing the square. Take $U$ at least the fixed prefix
length plus one. For P8-LOW use its actual perturbed roots, all
still below $2\tau$, and for [P8-SEP](separated.md) its step 6.

**⟨1⟩QED.** The upper and lower bounds apply to a linear amplitude
oracle on a prescribed spectrum. They show that even earlier heat
bounds of the modular strength need not improve the order beyond
the stated coefficient. The examples have no modular turn
requirement, and the lower bounds do not cover additional nonlinear
probes on the same tensors.
