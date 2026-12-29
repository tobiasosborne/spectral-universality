# P4-HEAT · Can disconnected cuts enforce integer heat multiplicities?

**Inputs.** Start with real lengths $t>0$. Use a bosonic cylinder $C_t$
with $C_t^\dagger=C_t$ and concatenation $C_t C_s=C_{t+s}$. Write
$\operatorname{cl}$ for closing outputs against corresponding inputs.
Assume finite continuous values $q(t)=\mathcal Z(\operatorname{cl} C_t)$.
Require only the following part of [P4-positive](../../glossary.md#p4-positive).

* Arbitrary parallel finite disjoint unions of these cylinders, including
  **all** permutations of their output labels, have positive semidefinite
  trace Gram matrices $\mathcal Z(\operatorname{cl}(F_i^\dagger F_j))$.
* A closed cycle of cylinders evaluates to $q$ of its total length.
  Disjoint cycles multiply and the empty diagram has value one.

These are scalar hypotheses. [P4-RP](positivity.md) ⟨1⟩3 supplies the
first for geometric data with the indicated reflection test. No result
ID is needed for the abstract cylinder assertion. Use the bounded
self-adjoint spectral theorem, [P4-SPEC](../../glossary.md#p4-spec),
and polynomial approximation on a compact real interval.

**Output.** There is a unique locally finite measure, supported on a
discrete set bounded below, with
$$
   q(t)=\int e^{-tE}\,d\nu(E)=\sum_E d_E e^{-tE},
   \qquad d_E\in\mathbb N_{>0},\quad t>0.                       \tag{1}
$$
This means finitely many levels in every bounded energy window, with
finite positive integer weights on the support. The empty measure is
allowed. Conversely (1) with all sums finite implies the cylinder tests.
No assumed spectrum, reflection-positive functor or conformal trace law
enters the forward implication.

**⟨1⟩1.** Either $q$ vanishes identically or it is strictly positive,
log convex and satisfies $q(t)\le q(1)^t$ for $t\ge1$.

**Proof.** The one-circle kernel is $q(s+t)$, so $q(t)\ge0$. If
$q(t_0)=0$, Cauchy–Schwarz gives $q(s+t_0/2)=0$ for every $s>0$.
Iterating the vanishing on a half-line extends it to all $s>0$.
Otherwise Cauchy–Schwarz gives midpoint convexity of $\log q$ and
continuity gives convexity. Pair the $k$ cylinders of identical
length $1/2$ against themselves with a single $k$-cycle on one side.
The diagonal values are $q(1)^k$ and the pairing is $q(k)$. This gives
the bound at each integer by Cauchy–Schwarz. Interpolate by convexity.

**⟨1⟩2.** In the nonzero case put $b=\log q(1)$. There is a Hilbert
space with vectors $v_s$ spanning densely, inner products $q(s+t)$
and bounded positive shifts $S_a v_s=v_{s+a}$ with $\|S_a\|\le e^{ba}$.

**Proof.** Take the formal span of the one-cylinder symbols with the
given positive semidefinite form. A shift is symmetric and has square
$S_{2a}$. The equality $\|S_a v\|^2=\langle v,S_{2a}v\rangle$
shows that the null space is preserved. On the quotient, the numbers
$u_n=\|S_{na}v\|$ satisfy $u_n^2\le u_{n-1}u_{n+1}$ for $n\ge1$.
For any finite combination, ⟨1⟩1 gives $u_n\le K_v e^{bna}$ for
all large $n$, by expanding the squared norm. If $u_0u_1>0$, all
ratios are positive and nondecreasing. Hence $u_1/u_0\le e^{ba}$.
For $u_0u_1=0$ the bound follows by null invariance or directly.
Extend to the completion. Positivity follows by halving $a$.
Continuity of $q$ and the local bounds give strong continuity including
$S_0=1$, first on the span and then by density.

**⟨1⟩3.** Formula (1) holds with a unique positive Borel measure
supported on $[-b,\infty)$, before any assertion of discreteness.

**Proof.** The positive operator $S_1$ has no kernel. A vector it kills
is killed by all its positive roots $S_{1/n}$, which tend strongly to
one. By unique positive roots and continuity, $S_a=S_1^a$ for all
$a>0$. In the spectral resolution use $E=-\log x$ for $x>0$ in the
spectrum of $S_1$, ignoring the zero spectral projection. The scalar
measures $\nu_s$ of $v_s$ satisfy $d\nu_{s+a}=e^{-2aE}d\nu_s$.
Thus $d\nu=e^{2sE}d\nu_s$ is independent of $s$ and locally finite.
Choosing $s=t/2$ gives (1). For uniqueness push $e^{-E}d\nu$ onto
$x=e^{-E}\in[0,e^b]$. Its moments are $q(k+1)$ for integers $k\ge0$,
so polynomial density fixes this finite measure and hence $\nu$.
The same comparison works for any two bounded-below supports by taking
a common compact interval for the pushforwards.

**⟨1⟩4.** For any bounded Borel energy set $A$, its indicator is the
limit of real polynomials $p_j(e^{-E})$ with zero constant term in
$L^r(\nu)$ for every finite $r\ge1$. They may be chosen uniformly bounded
for fixed $A$.

**Proof.** Against the finite measure $x\,d\nu$ of ⟨1⟩3 approximate
$\mathbf1_A/x$ in $L^1$ by uniformly bounded continuous functions.
This is possible by regularity and clipping since the support of the
indicator stays away from $x=0$. Approximate these functions uniformly
by polynomials and multiply by $x$. This gives $L^1(\nu)$ convergence.
The common bound gives the other claims.

**⟨1⟩5.** The number $d=\nu(A)$ is a nonnegative integer for every
bounded Borel $A$.

**Proof.** For a polynomial in ⟨1⟩4 replace $x^k$ by the cylinder of
length $k$, obtaining a finite linear combination $Q_j$. Take $m$
copies and sum over all output permutations with their signs.
Expanding the nonnegative squared trace norm and dividing by $m!$ gives
$$
  \sum_{\pi\in S_m}\operatorname{sgn}(\pi)
    \prod_{\gamma\ {\rm cycle\ of}\ \pi}
    \int |p_j(e^{-E})|^{2|\gamma|}\,d\nu(E)\ \ge0 .
$$
Indeed, the two permutations enter by their relative permutation and
each cycle traverses alternating adjoint and original cylinders.
For fixed $m$ take $j\to\infty$ by ⟨1⟩4. The resulting signed cycle
polynomial is $d(d-1)\cdots(d-m+1)$. Inserting the last letter either
creates a singleton or inserts it after one of $m-1$ letters and
changes sign. This proves the formula by induction. A nonintegral $d$
violates it at $m=\lfloor d\rfloor+2$.

**⟨1⟩6.** The measure is a locally finite sum of integer atoms.

**Proof.** Every point of the support has mass at least one, by taking
decreasing bounded neighbourhoods and applying ⟨1⟩5. Local finiteness
therefore allows only finitely many support points per compact interval.
The complement is null by the countable base of the real line. Use
⟨1⟩5 also on the singletons.

**⟨1⟩7.** Conversely (1) passes the scalar tests.

**Proof.** Take $\bigoplus_E\mathbb C^{d_E}$, act by $e^{-tE}$ on
each block and tensor over the circles. The maps are trace class
at every positive time by assumption. In the energy basis the trace
of a permuted tensor product identifies one index around each cycle.
This gives exactly the stated Gram entries as Hilbert–Schmidt inner
products. Continuity follows by domination on each compact interval in
$t>0$. The zero space handles $q=0$.

**⟨1⟩QED.** Steps ⟨1⟩1–6 give necessity and uniqueness. Step ⟨1⟩7
proves sufficiency for this restricted test only. In particular
positivity of $q(s+t)$ alone would permit $q(t)=e^{-t}/2$.
The auxiliary shift space of ⟨1⟩2 is not being identified with the
physical circle. Its spectral measure determines **how many** copies
of each energy the latter must contain.
