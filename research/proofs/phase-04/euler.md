# P4-EULER · What does sphere calibration actually identify?

**Inputs.** Use [P3-TRIPLE](../phase-03/triples.md) ⟨1⟩1–3,
[replica](../../glossary.md#replica) and [P4-frame](../../glossary.md#p4-frame).
Label the three ordered junctions by $p=1,2,3$. Suppose for each fixed
connected $n$-sheeted word $f$ of genus $g$,
$$
Y_{f,N}:=\frac{W_{f,N}}{K_{f,N}}=
  \left(\prod_{p}\prod_{\gamma\ {\rm at}\ p} r_{p,|\gamma|,N}\right)
  \left(\frac{Z_f}{S^n}+o_f(1)\right),\qquad S>0.                 \tag{1}
$$
Here $K_{f,N}\ne0$ is **known** for each experiment and includes conversion
to the fixed smooth frame, $Z_f$ is the unknown unnormalized connected
amplitude there and $Z_f=S$ for every sphere. The unknown nonzero local
numbers $r_{p,k,N}$ may be complex and cutoff dependent, with
$r_{p,1,N}=1$. They must be common to all occurrences of $(p,k)$,
including the auxiliary words, at the same $N$. The error is additive
inside the parentheses, with one common size sequence and arc fractions.
No uniform lower bound on $r$ or $K$ is assumed. The reference sphere
in the denominator has the same frame throughout. These are hypotheses
on the measurement map. No nonvanishing of $Z_f$ at positive genus.

**Output.** For any fixed $f$, add at most $3(m-1)+\max(m-2,0)$ sphere
words of degree at most $m$, where $m$ is the largest cycle length.
A Laurent monomial in their measured $Y$'s times $Y_{f,N}$ converges to
$z_f=Z_f/S^{1-g}$. One needs neither a logarithm nor a sign choice.
In the exact factor model the remaining positive Euler scale is genuinely
invisible, even within unitary sewing theories. One absolute positive
sphere number fixes it. The residual local sign after this fix has no
effect on any closed word.

**⟨1⟩1.** Put $x_{p,k}=r_{p,k,N}S^{-(k-1)/2}$ and temporarily suppress
$N$. Then (1) takes the form
$$Y_f=\prod_{p,\gamma}x_{p,|\gamma|}\ (z_f+o_f(1)).$$

**Proof.** By P3-TRIPLE the total ramification
$R=\sum_{p,\gamma}(|\gamma|-1)=2n+2g-2$ is even. Thus the product of the
powers of $S$ in the $x$'s is $S^{1-g-n}$. Absorb a fixed factor of
$S$ raised to a fixed power in each error.

**⟨1⟩2.** Three two-junction sphere words per $2\le k\le m$ give
the products $D_{pq,k}=x_{p,k}x_{q,k}$ for $p<q$, up to multiplicative
$1+o(1)$. For each $3\le k\le m$ one further sphere word gives
$T_k=x_{1,k-1}x_{2,2}x_{3,k}$ with the same type of error.

**Proof.** Put a $k$-cycle and its inverse at $p,q$, with identity at the
other junction. For $T_k$ use $(1\,\cdots\,k-1)$, $(k-1\,\,k)$ and the
inverse of their product. That product is a $k$-cycle. In both tests the
triple acts transitively on $k$ letters, has ramification $2k-2$ and
therefore gives a sphere. Use ⟨1⟩1 with $z=1$. The sphere words are
eventually nonzero even when their magnitudes tend to zero.

**⟨1⟩3.** Every required product in ⟨1⟩1 is a Laurent monomial in the
exact $D$'s and $T$'s.

**Proof.** Write $u_k=x_{3,k}$ and
$$
b_{1,k}=D_{12,k}/D_{23,k},\qquad
b_{2,k}=D_{12,k}/D_{13,k},\qquad b_{3,k}=1.
$$
Then $x_{p,k}=b_{p,k}u_k$,
$u_2^2=D_{13,2}D_{23,2}/D_{12,2}$ and
$u_k=T_k/(b_{1,k-1}u_{k-1}b_{2,2}u_2)$ for $k\ge3$.
Recursively substituting expresses $u_k$ as a Laurent monomial times
$u_2^{e_k}$, with $e_2=1$ and $e_k=-e_{k-1}-1\equiv k-1\bmod 2$.
The total power is even by ⟨1⟩1. Replace it by a power of $u_2^2$.
For $m=1$ use the empty product.

**⟨1⟩4.** Divide $Y_f$ by that monomial evaluated on the sphere
experiments at the **same** cutoff.

**Proof.** Each auxiliary input has relative error $o(1)$ by ⟨1⟩2.
A fixed finite product with fixed integer exponents has relative error
$o(1)$ also for negative exponents. The quotient is
$(z_f+o_f(1))/(1+o(1))$. This is an additive conclusion at $z_f=0$.
There is no bound here for finite measurement noise in a small denominator.

**⟨1⟩5.** The positive scale is not recoverable in (1), and the algebraic
sign left after fixing it is harmless.

**Proof.** For any $t>0$ take
$$
 S'=tS,\qquad Z_f'=t^{1-g} Z_f,\qquad
 r'_{p,k,N}=t^{(k-1)/2} r_{p,k,N}.
$$
⟨1⟩1 makes every leading measurement unchanged. The resulting error in
(1) is still $o_f(1)$. This ambiguity exists on actual functors as well.
Tensor the theory with one complex line on each circle and the scalar
$t^{\chi(M)/2}$ on every surface $M$. Gluing circles adds Euler
characteristics, cylinders have exponent zero, conjugation preserves the
real factor, and disjoint unions multiply. This preserves unitarity,
continuity and the closed Weyl law. Different sphere numbers forbid a
unitary monoidal isomorphism preserving closed scalars. With $S$ fixed
and zero errors, the recursion in ⟨1⟩3 has just two choices for $u_2$
when $m\ge2$. Changing it negates $x_{p,k}$ exactly for even $k$.
The total sign is $(-1)^R=1$. The assertion about signs concerns the
formal complex parameters. Further physical constraints may select one.

**⟨1⟩QED.** Steps ⟨1⟩2–4 give the claimed measurement and cost.
Step ⟨1⟩5 proves the ambiguity and the one-scalar repair. Thus within
(1) the remaining *closed amplitude* ambiguity is exactly the Euler
factor on measured connected surfaces, including zeros. To extend this
statement to all metrics apply [P4-CLOSED](closed.md) under its separate
hypotheses. One cannot infer (1) from sphere data alone.

### Why the scale matters

The norm squared of the state of a cap is the value of its particular
double, which can differ from $S$ by a known Weyl factor. Euler
normalization acts by $t^{1/2}$ on a disc state and $t^{-1/2}$ on a
pair of pants product, preserving the unit law. It is necessary to
specify the unit convention before reporting absolute product tensors.
Any calibrated connected value of nonzero amplitude with $g\ne1$ can
instead fix $S$ using the positive real root of $Z_f/z_f=S^{1-g}$.
Tori alone cannot do so.
