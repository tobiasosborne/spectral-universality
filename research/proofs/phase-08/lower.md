# P8-LOW · How many rectangular orders and digits are necessary?

[Register](../../dag.md#p8-low) · [Count theorem](count.md)

**Inputs.** Fix the following constants before taking the accuracy
$\eta\downarrow0$. All logs are natural.

* Take $0<a<1$, an integer $r\ge1$ with $ra<1$, and $0<h\le a/4$.
  The unknown is an ordered positive trace-one spectrum padded with
  zeros. For all $t\in[a,1]$ assume at most $r$ entries in
  $[t-h,t+h]$. The target is the ordered list $\max(p_j,a)$ in
  sup norm. It suffices to report the first $\lceil 1/a\rceil$
  entries. This loss resolves clusters as lists, with repetitions.
* Let $\beta\ge1$, $A>0$, with $A\ge1$ when $\beta=1$.
  Assume the uniform tail envelope
  $p_j\le C\exp(-A(\log j)^\beta)$. For the lower bound allow
  $C\ge\exp(A(\log(r+J+1))^\beta)$, $J=\lceil8/a\rceil$.
  For $A=\beta=1$ any $C\ge1$ suffices, by the trace. In this case
  if $1/a$ is nonintegral and $r=\lfloor1/a\rfloor$, sufficiently
  small fixed $h$ makes the local count automatic.
* Optionally prescribe the largest weight to be a known simple
  $v>a+2h$ with $v+ra<1$. Without this option one may still require
  the largest weight simple.
* The oracle gives selected scalar power sums $s_k$ as in
  [P8-box](../../glossary.md#p8-box), with $s_1=1$ exact.
  Let $M_*(\eta)$ be the least maximum index sufficient for
  uniform error $\le\eta$ with exact replies. Let $d_*(\eta)$
  be the supremal common deterministic absolute error on $s_k$,
  $k\ge2$, allowing uniform recovery to error $\eta$ with any
  finite number of queries of any orders. The adversary may use
  consistent fixed errors. The estimates below apply even if
  the lower-bound experiment gives the entire infinite noisy sequence.

**Output.** Define $L=\log(1/\eta)$ and
$$
 F(L)=\frac{rL}{A(\log L)^\beta}.
$$
Then
$$
 \begin{aligned}
 M_*(\eta)&=F(L)\left(1+
    \frac{\beta^2\log\log L+O(1)}{\log L}\right),\\
 \log(1/d_*(\eta))&=rL+\log(1/a)\,F(L)\left(1+
    \frac{\beta^2\log\log L+O(1)}{\log L}\right).             \tag{1}
 \end{aligned}
$$
The same upper design achieves both expansions. Constants are uniform
over the class at the fixed parameters. In the rectangular model the
largest simultaneous copy count is four times the maximum order.
The hard instances have finite rank with a common tail bound and can
have an identical known vacuum. They are spectral examples. A modular
or field-theoretic realization would be an additional claim.

For context [P8-AOSS, §3 and Lemma 3.8](../../glossary.md#p8-aoss)
uses Chebyshev polynomials in a finite-degree largest-root problem.
Here the low-weight cloud and a separate cluster have different scales.
The proof controls **all** the higher power sums.

**⟨1⟩1.** There is a constant $B$ such that at $R=1/a$ the true
determinant remainder through degree $M$ satisfies, for all large $M$,
$$
 T_M\le\exp\{-A M(\log M)^\beta+B M(\log M)^{\beta-1}\}.     \tag{2}
$$

**Proof.** For $A=\beta=1$ use the factorial bound in
[P8-COUNT](count.md) step 1 and $\log n!\ge n\log n-n$.
Otherwise take $z_n=\exp(A(\log n)^\beta)/C$ and
$u_n=A\beta(\log n)^{\beta-1}>1$ for large $n$. In
$\log D(z_n)$, the first $n$ terms are bounded in sum by
$n\log 2+u_n(n\log n-\log n!)$ by the mean value theorem.
For $j>n$ use $\log(1+z_np_j)\le(n/j)^{u_n}$ by convexity
in $\log j$. The sum is at most $n/(u_n-1)$. Since
$[z^n]D(z)\le D(z_n)z_n^{-n}$, the $n$th term at $R$ has the
displayed form with a fixed constant. The derivative of the bounding
exponent tends to $-\infty$. Sum an eventual geometric majorant
and enlarge the constant. This gives an effective bound, e.g.
one may take $D(z_{M+1})(R/z_{M+1})^{M+1}$ as a tail bound directly
when $z_{M+1}>R$ by positivity, using the same product estimate.

**⟨1⟩2.** For a sufficiently large fixed $D_0>0$ take
$$
 n_\pm=F(L)\left(1+
  \frac{\beta^2\log\log L\ \pm D_0}{\log L}\right)
$$
rounded up for $+$ and down for $-$. Then $M=n_+$ and
$\epsilon_k=c_0\eta^r a^M$ for a sufficiently small fixed $c_0>0$
suffice.

**Proof.** Substitution gives
$$
 A n_\pm(\log n_\pm)^\beta
  =rL\left(1+\frac{\pm D_0+\beta\log(r/A)+o(1)}{\log L}\right).
$$
Indeed $\log n_\pm=\log L-\beta\log\log L+\log(r/A)+o(1)$.
The error term in (2) is $O(L/\log L)$, so take $D_0$ large enough
that $T_M=o(\eta^r)$. The weighted noise sum of P8-COUNT is at most
$c_0\eta^r/(1-a)$. For small enough $c_0$ condition (4) there holds,
since its right side is a fixed positive multiple of $\eta^r$ for
small $\eta$. The local count hypothesis supplies the indicated $r$.
Use its returned intervals. The upper bound on $M_*$ and the upper
bound on $\log(1/d_*)$ follow.

**⟨1⟩3.** Put $n=n_-$ and
$\tau=c\exp[-A(\log(n+r+J+1))^\beta]$ for a small fixed $c>0$.
Then $n\tau\le c$ eventually. For the monic polynomial
$$
 Q_n(x)=2(\tau/4)^n T_n^{\rm Ch}\big((2x-3\tau)/\tau\big),
 \qquad T_n^{\rm Ch}(\cos\theta)=\cos(n\theta),
$$
the $n$ roots lie in $(\tau,2\tau)$ and the values alternate with
magnitude $2(\tau/4)^n$ at $n+1$ successive extrema including endpoints.
Moreover, for fixed $B_0>0$, with $D_0$ sufficiently large,
$$
 (\tau/4)^n \gg B_0^n\eta^r,\qquad
 e^{-4c/a} a^n\le Q_n(x)\le 2a^n
 \quad(a\le x\le a+B_0\eta)                                 \tag{3}
$$
eventually, where $\gg$ in this display means the ratio tends to infinity.

**Proof.** The leading Chebyshev coefficient is $2^{n-1}$ by the
cosine recurrence. Zeros and extrema follow directly from the angles.
For the first estimate in (3) use the minus expansion in step 2.
Replacing $n$ inside the logarithm by $n+r+J+1$ costs
$O((\log n)^{\beta-1})$ in the exponent, and any fixed exponential
factor costs $O(n)$. Both fit the margin by enlarging $D_0$.
For the second use the root product between $(a-2\tau)^n$ and
$(a+B_0\eta)^n$, with $n\eta\to0$.

**⟨1⟩4.** There are monic polynomials $P_z$ of degree $d=n+r$ for
$0\le z\le1$, differing only in their constant terms, each with
$n$ real roots in $(\tau,2\tau)$ and $r$ real roots just above $a$.
The ordered large roots at $z=0,1$ differ by more than $2\eta$.

**Proof.** Put $U(y)=\prod_{j=1}^r(y-4j)$ and
$I_j=[4j-1,4j+1]$. Choose $0<\kappa<e^{-4c/a}/2$ and then
$H>4\max_{\cup I_j}|U'|/\kappa$. Write $\lambda=H\eta$ and take
$$
 P_z(x)=Q_n(x)\lambda^r U((x-a)/\lambda)+z\,b,\qquad
 b=\kappa\lambda^r a^n .                                    \tag{4}
$$
All constants here are chosen before the final choice of $D_0$.
On $\tau\le x\le2\tau$ the monic cluster factor has modulus at least
$(a/2)^r$ eventually. The alternating values in step 3 dominate $b$.
At $x=a+\lambda y$ with $y$ an endpoint of $I_j$, the unperturbed
values also dominate $b$ by (3) with $B_0\ge (4r+1)H$ and $|U(y)|\ge1$.
There are thus at least $n+r$ roots in disjoint open intervals and
these exhaust the degree. At $z=1$ each cluster root has
$|U(y)|\ge\kappa/2$ by (3), so $|y-4j|\ge\kappa/(2\max_{\cup I_j}|U'|)$
within its interval. The choice of $H$ proves the displacement.

**⟨1⟩5.** Add identical supplementary roots to obtain two admissible
trace-one spectra (and the same for every intermediate $z$).

**Proof.** Their original mass is $3n\tau/2+ra+2r(r+1)\lambda$,
independent of $z$ by the coefficient of degree $d-1$.
Adjoin $v$ when prescribed. Choose $c$ small enough to leave uniformly
positive residual mass and put it equally on $J$ further weights.
These are $\le a/8$ and eventually $>2\tau$. All repeated supplementary
weights are below the local-count window. The optional vacuum is
separated by more than $2h$ for sufficiently small $\eta$, and in
its absence the largest cluster root is simple. The fixed prefix
satisfies the stated envelope by the choice of $C$, and the cloud does
by the choice of $\tau$ with $2c\le C$. For the trace-only envelope
use $jp_j\le1$. In the automatic local-count case choose $h$ with
$(r+1)(a-h)>1$.

**⟨1⟩6.** If $\Delta s_k$ denotes the difference of the endpoint
spectra's power sums, then for constants $C_1<\infty$ and $q>1$
independent of $\eta$,
$$
 \Delta s_k=0\quad(k<d),\qquad
 |\Delta s_k|\le C_1 k\, b\, q^{-(k-d)}\quad(k\ge d).          \tag{5}
$$
In particular $\sup_k|\Delta s_k|=O(d\eta^r a^n)$.

**Proof.** Write $B_z(u)=u^dP_z(1/u)$, the product of $1-u x_j(z)$
over just the moving roots. Its constant term is one and
$\partial_z B_z=b u^d$. For power sums of those roots, differentiate
the formal identity $-\log B_z(u)=\sum_{k\ge1}s_k^{\rm mov}(z)u^k/k$.
The derivative is $-b u^d/B_z(u)$. All coefficients of $1/B_z$ are
nonnegative and $1/B_z(q)$ is uniformly bounded for any fixed
$1<q<2/(1+a)$ once $\eta$ is small. Indeed $x_j(z)\le(1+a)/2$
and the sum of roots is at most one, so
$-\sum\log(1-qx_j(z))\le q/(1-q(1+a)/2)$.
Bound each coefficient at $q$ and integrate in $z$. Supplementary
roots cancel. The geometric decay gives the supremum bound.

**⟨1⟩7.** These pairs force the reverse sides of (1).

**Proof.** Even exact replies at all indices $<d$ coincide. With
noisy data the midpoint of the two sequences is legal whenever
the error radius is at least half the supremum in step 6. The
clipped target lists in step 4 have disjoint closed $\eta$-balls,
so neither adaptive orders nor randomized decisions with both
success probabilities $>1/2$ can solve the common transcript.
This gives $M_*\ge d$ and
$\log(1/d_*)\ge rL+n\log(1/a)-O(\log n)$.
Since $\log n=o(F(L)/\log L)$, step 2 gives the two expansions.

**⟨1⟩QED.** Steps 1–2 and 3–7 prove both sides including the
second term in the order and the precision loss from the floor.
The same proof for $\beta=1$ works under a single heat bound
$\sum p_j^{1/A}\le H$ in place of the sorted envelope when $H$ is
sufficiently large. The bound implies $p_j\le H^A j^{-A}$, and the
construction uses at most $r+J+1+(2c)^{1/A}$ in this heat sum.
The exponents in (1) are for **fixed** $a,h,r,A,\beta,C$.
There is no uniform extrapolation of its asymptotic notation to a
moving cutoff. P8-COUNT gives nonasymptotic sufficient conditions
at each cutoff. Finite upper resources with a known gap are treated
separately. An assumed finite heat trace at each positive time
without numerical bounds admits all the finite-rank pairs above.
