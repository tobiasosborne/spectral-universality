# P2-R · What exactly do sparse rectangles determine?

**Inputs.** Let $\mathcal M\subset\{2,3,\ldots\}$ be any unbounded set.
For each fixed $m\in\mathcal M$ suppose
$$
 M_m=\lim_{N\to\infty}\operatorname{Tr}\Omega_N^m
$$
exists for positive matrices of trace one, in arbitrary dimensions.
For three arcs this is the [R1](../replicas.md) ratio at fixed positive
arc fractions. No thermal interpretation is needed in the first part.
For the second part take either these limits or directly given numbers
$M_m=Z(im)/Z_\square^m$ from a [P2-trace](../../glossary.md#p2-trace).
The latter equality is an additional physical hypothesis if starting from
matrices. Equal-charge specializations use
[circle](../../glossary.md#circle). Optional calibrations are specified
below. No simultaneous $N,m$ limit is used.

**Output.** The limits determine a unique nonincreasing summable list
$p_j\ge0$, padded by zeros, of sum $1-\delta\le1$. The ordered matrix
eigenvalues converge coordinatewise, in every $\ell^r$, $1<r<\infty$,
and in the supremum norm to this list. Convergence in $\ell^1$ holds
exactly when $\delta=0$. All higher integral moments converge. The
positive measure determined at the limit is
$\delta\,\delta_0+\sum_{p_j>0}p_j\delta_{p_j}$.

For thermal data $\delta=0$. Rectangles determine exactly the total
dimensions and multiplicities in this trace class, including the number
of vacua. They determine neither the spin assignment nor the offsets as
free trace parameters. A scalar turn near the square, **or** one extra
nonredundant imaginary-axis ratio, gives $\kappa$ and $Z_\square$.
At equal central charges this also gives $c$.

**⟨1⟩1.** Every subsequence of the matrices has a further subsequence
with coordinatewise limiting eigenvalues representing the sparse data.

**Proof.** Pad the decreasing eigenvalue lists $p_{j,N}$ by zeros,
starting at $j=1$. Then $p_{j,N}\le1/j$. Successive extraction in
$[0,1]$ and diagonal selection give the coordinates $p_j$. Finite sums
give $\sum_jp_j\le1$. For each $m>1$ the majorant $j^{-m}$ permits
passage to the limit in the sum of powers. In particular
$M_m=\sum_jp_j^m$ for $m\in\mathcal M$.

**⟨1⟩2.** On nonnegative nonincreasing lists of sum at most one the
sparse data determine every positive entry with repetitions.

**Proof.** Subtract from $M_m$ the powers of the entries already found.
If the remainder $R_m$ is zero for one measured order, positivity
terminates the list. Otherwise let $p>0$ be the largest remaining
entry. Since $p^m\le R_m\le p^{m-1}$, the exact formula is
$$
 p=\lim_{\mathcal M\ni m\to\infty}R_m^{1/m},\qquad
 \#\{j:p_j=p\}=\lim_{\mathcal M\ni m\to\infty}R_m/p^m .
$$
For the second limit sum $(p_j/p)^m$ on the remainder with summable
majorant $p_j/p$. Remove that entire block. Any given positive entry
has finitely many larger entries, so the procedure reaches it. Set
$\delta=1-\sum_jp_j$.

**⟨1⟩3.** All claimed convergence statements follow, including the
measure at zero.

**Proof.** Uniqueness in ⟨1⟩2 makes every subsequential limit from
⟨1⟩1 the same, proving full coordinate convergence. The uniform tail
bound $1/j$ and summability of $j^{-r}$ prove the stated norm limits.
The $\ell^1$ distance is at least $\delta$. Its upper limit is at most
$1-\sum_{j\le K}p_j+\sum_{j>K}p_j$ for each fixed $K$ by splitting
off the first $K$ terms. Thus it tends to $\delta$. For a continuous
function $f$ on $[0,1]$ integrate against
$\sum_j p_{j,N}\delta_{p_{j,N}}$ by writing
$$
 f(0)+\sum_j p_{j,N}(f(p_{j,N})-f(0)).
$$
The tail after $K$ is bounded by the modulus of continuity of $f$ at
$1/(K+1)$. Passing first in $N$, then in $K$, gives the output measure.
All integral moments with $m>1$ converge by ⟨1⟩1.

**⟨1⟩4.** Every such list with its prescribed deficit occurs for some
sequence of density matrices.

**Proof.** Retain its first $N$ entries. Split $1-\sum_{j\le N}p_j$
equally among $N$ additional entries. Their contribution at order
$m>1$ is at most $N^{1-m}$, and the retained powers increase to the
desired sum. Use diagonal matrices. This converse is for matrices,
without requiring a three-arc realignment.

**⟨1⟩5.** The thermal specialization gives a complete invariant of
the total spectrum.

**Proof.** Put $B(y)=\sum_\alpha g_\alpha e^{-2\pi y\Delta_\alpha}$
for $y>0$. The normalized list has $g_\alpha$ entries
$p^{(\alpha)}=e^{-2\pi\Delta_\alpha}/B(1)$ and sum one. It represents
$M_m=B(m)/B(1)^m$. Apply ⟨1⟩2 also when only the exact thermal numbers
are supplied. The largest entry $p^{(0)}$ fixes $B(1)=1/p^{(0)}$ and
$$
 \Delta_\alpha=\frac{\log(p^{(0)}/p^{(\alpha)})}{2\pi}.
$$
The repetitions are $g_\alpha$. Equality of total spectra conversely
gives equal rectangular data. Varying either offset, or redistributing
spins at a fixed dimension subject to $|s|\le\Delta_\alpha$, has no
effect on those numbers. This ambiguity concerns the unconstrained
trace class.

**⟨1⟩6.** A scalar turn gives an internal absolute calibration.

**Proof.** Assume $Z(iy)=Z(i/y)$ in a neighbourhood of $y=1$. Termwise
differentiation is justified by any smaller positive heat time, since
a polynomial in $\Delta$ times a strictly decaying exponential is bounded.
The derivative at $1$ vanishes by the turn. Thus
$$
 \kappa=\frac{\sum_\alpha g_\alpha\Delta_\alpha e^{-2\pi\Delta_\alpha}}
                    {B(1)},\qquad
 Z_\square=e^{2\pi\kappa}B(1).
 \tag{1}
$$
This first derivative constraint is the one in
[P2-Hell](../../glossary.md#p2-hell), §2.2, used here *after* exact
spectral recovery. A scalar turn on the full two-dimensional trace near
$i$ also makes its $x$ derivative vanish. With joint data it gives
$\lambda=\sum_{\alpha,s}s g_{\alpha,s}e^{-2\pi\Delta_\alpha}/B(1)$
since the differential of $\tau\mapsto-1/\tau$ at $i$ is minus the
identity. The last expression needs the spin information.

**⟨1⟩7.** A single additional normalized height with $y\ne m$ suffices
without the turn.

**Proof.** If the positive datum $R=Z(iy)/Z_\square^m$ is supplied,
$$
 2\pi(y-m)\kappa=\log R-\log B(y)+m\log B(1).
$$
For $y=m$ this equation is independent of $\kappa$, proving necessity
of the stated distinction among such extra heights. For $y=1,m=2$
it is the rotated-square calibration $R=1/Z_\square$ of the
[dated note, p. 8](../../2026-12-29/universality.pdf#page=8).

**⟨1⟩QED.** Steps ⟨1⟩1–4 classify sparse limits of positive matrices.
Steps ⟨1⟩5–7 identify the exact rectangular information and the two
alternative calibrations. In the equal-charge cylinder convention put
$c=12\kappa$.

## Scope

The positive measure here has the special integer multiplicities of
eigenvalues. An arbitrary positive measure on $[0,1]$ need not be of this
form. The unbounded set of orders can have a convergent reciprocal sum.
Uniqueness uses the discrete list, without claiming density of those
monomials for general measures. No eigenvector identification with the
microscopic Hilbert spaces, entropy convergence or rate follows.
