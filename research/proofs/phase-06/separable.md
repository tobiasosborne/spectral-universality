# P6-SEP · When does a replica table have a vector after the dimension bound is removed?

**Inputs.** The full complex table of [P6-ARC](arc.md), without any
dimension data. Keep its tests 1–2 (diagonal normalization, positive type,
disjoint multiplication). For $J=A,B,C$, let $b_J(r)$ be the entry for
a single $(r+1)$-cycle in arc $J$, other arcs idle, with $b_J(0)=1$. Set
$$
a_J(k)=\sum_{r=0}^k(-1)^r\binom{k}{r}b_J(r).
$$
All scalars here are raw, dimensionless contractions. The single-colour
spectral argument follows [Okounkov, pp. 13–14 and §§2.1–2.3](https://arxiv.org/pdf/math/9803037#page=13).
For the forward three-colour construction see
[Neretin, §§4.1–4.2](https://arxiv.org/pdf/0909.4739#page=9).
We give the joint compression argument below. No classification of
spherical functions of the threefold group is assumed.

**Output.** The tests 1–2 and
$$
                \lim_{k\to\infty}a_A(k)=\lim_{k\to\infty}a_B(k)=0
                \tag{T}
$$
are necessary and sufficient for **one** unit vector in the Hilbert tensor
product of three separable spaces to realize the whole table. Any two
arcs suffice. The third then also passes (T). Under the tests there are
probability measures $\mu_J$ on $[-1,1]$ determined by the moments $b_J$.
For $0<\delta<1$ put $\eta=\mu_A([0,\delta))+\mu_B([0,\delta))$.
If (T) holds and $\eta<1$, one finite vector of dimensions at most
$D,D,D^2$, $D=\lfloor1/\delta\rfloor$, approximates **every** $n$-copy
entry within $2(1-(1-\eta)^n)\le 2n\eta$ simultaneously. This is
useful at bounded $n$. There is no uniform small error claimed at all $n$.

**⟨1⟩1.** A vector realization implies the tests and (T).

**Proof.** The permutation operators of P6-ARC act also on Hilbert tensor
products. A cycle measures $\operatorname{Tr}\rho_J^{r+1}$ for the
one-arc reduction $\rho_J$, by expansion in Schmidt bases, or by norm
approximation by finite tensors. Thus $\mu_J=\sum_i p_i\delta_{p_i}$
for the nonzero Schmidt weights $p_i$ with repetitions. Then
$a_J(k)=\int(1-x)^k d\mu_J\to0$ by dominated convergence.

**⟨1⟩2.** The tests 1–2 construct commuting self-adjoint contractions
$T_{Ji}$ for every arc and every positive slot $i$. They are permuted
by the corresponding arc action on indices.

> **⟨2⟩1.** The group of triples of finitely supported permutations acts
> unitarily by $\pi$ with cyclic unit vector $\xi$ and coefficient
> $\phi(g)=\langle\xi,\pi(g)\xi\rangle=w(g^{-1})$.
>
> **Proof.** Test 2 makes identity padding consistent. Complete the span of
> group symbols with Gram matrix $[\phi(g^{-1}h)]$ after removing its
> null space. Left translation preserves this form, positive by test 1
> and transposition. The identity symbol is fixed by all simultaneous
> permutations, hence $\phi$ is invariant under their conjugations.
>
> **⟨2⟩2.** The weak limit
> $T_{Ji}=\lim_{m\to\infty}\pi((i,m)_J)$ exists.
>
> **Proof.** Between two finite translates of $\xi$ the entries stabilize
> once $m$ leaves their supports and $i$, by simultaneous conjugation.
> The uniform operator norm bound one extends convergence to all pairs.
> Self-adjointness and covariance under $\pi(g)$ follow by testing matrix
> entries and taking $m$ outside the support of $g$.
>
> **⟨2⟩QED.** By covariance a transposition fixes $T_{J'i'}$ under
> conjugation when it leaves slot $i'$ in colour $J'$ alone. Take the
> weak limit again for a different colour or a different slot. Multiplication
> by a fixed bounded operator on either side is weakly continuous.

**⟨1⟩3.** Write $\phi(X)=\langle\xi,X\xi\rangle$ also for bounded operators.
The $\xi$-spectral law $\mu_J$ of $T_{Ji}$ has moments $b_J(r)$. For
$s\in S_n$ and indicators $f_i$ of closed intervals or points (also for
polynomials),
$$
\phi\left(\pi(s_J)\prod_{i=1}^n f_i(T_{Ji})\right)
 =
 \prod_{c\in\mathrm{Cycles}(s)}
 \int x^{|c|-1}\prod_{i\in c}f_i(x)\,d\mu_J(x).
 \tag{1}
$$
For several colours, products of permutations and filters on disjoint
**sets of slots** have factorizing expectations, even if the colours
occur in both sets.

**Proof.** Evaluate a monomial in the $T$'s by successive weak limits,
one occurrence at a time, keeping all other operators fixed at each
limit. This gives the eventually constant coefficient obtained with
distinct fresh slots, all outside the original support. Indeed any two
such lists are related by simultaneous conjugation fixing the old slots.
A transposition from $i$ to a fresh slot inserts that slot into the
cycle containing $i$. This proves the moment assertion and (1) by
test 2, including fixed points. With several colours and disjoint original
sets choose the fresh slots disjoint as well, and again use test 2.
Extend first by linearity and uniform polynomial approximation to
continuous functions, then by bounded pointwise approximation to
the indicators, using the spectral theorem. This uses no simultaneous
weak limit of products. Polynomial density gives moment uniqueness.

**⟨1⟩4.** For $J=A,B$, $\mu_J$ is concentrated on $(0,1]$, with finitely
many atoms in $[\delta,1]$ of weights $m_x x$, $m_x\in\mathbb N_{>0}$.
There is no other mass there.

> **⟨2⟩1.** There is no mass at zero or on $[-1,0)$.
>
> **Proof.** The nonnegative integrand in
> $a_J(k)=\int(1-x)^k d\mu_J$ equals one at zero and grows to infinity
> at each negative point. Use (T) and Fatou's lemma.
>
> **⟨2⟩2.** Every closed subinterval $I\subset[\delta,1]$ of positive
> measure has measure at least $\delta$.
>
> **Proof.** Insert $f_1=f_2=1_I$ in (1). The projection onto both
> filtered slots commutes with the swap. Its product with the alternating
> projection has expectation
> $(\mu_J(I)^2-\int_I x\,d\mu_J)/2\ge0$. This gives the claim. Every
> point in the support of the restricted measure therefore has mass
> at least $\delta$ by shrinking intervals, so the support is finite.
>
> **⟨2⟩3.** For an atom $x>0$, $m=\mu_J(\{x\})/x$ is integral.
>
> **Proof.** Filter each of $r$ slots at $x$ and alternate them. Equation
> (1) gives expectation $x^r\binom mr\ge0$ for every $r$. Indeed
> $\sum_{s\in S_r}\operatorname{sgn}(s)m^{\#\mathrm{cycles}(s)}
> =m(m-1)\cdots(m-r+1)$, by inserting the last letter alone or after
> any preceding letter. A positive noninteger fails at $r=\lfloor m\rfloor+2$.
>
> **⟨2⟩QED.** Combine ⟨2⟩1–3. In particular
> $d_J=\sum_{x\ge\delta}m_x\le D$.

**⟨1⟩5.** Filter simultaneously in arcs $A,B$. Put
$$
 E_{Jn}=\prod_{i=1}^n1_{[\delta,1]}(T_{Ji}),\qquad
 E_n=E_{An}E_{Bn},\qquad q=\phi(E_1).
$$
If $\eta<1$, the table $w_n^\delta(g)=q^{-n}\phi(E_n\pi(g^{-1}))$
passes all of P6-ARC in dimensions $d_A,d_B,d_Ad_B$.

> **⟨2⟩1.** This is a normalized, multiplicative positive table.
>
> **Proof.** The commuting projections give $q\ge1-\eta>0$. By ⟨1⟩3,
> $\phi(E_n)=q^n$, and disjoint blocks factor even with the filters
> inserted. The projection commutes with every triple on the first $n$
> slots. Hence the coefficient comes from the unit vector
> $q^{-n/2}E_n\xi$, invariant under simultaneous permutations there.
>
> **⟨2⟩2.** For $J=A,B$ the alternating projection on $r=d_J+1$
> slots kills $E_r\xi$.
>
> **Proof.** By (1) the expectations
> $\phi(\pi(s_J)E_{Jr})$ equal ordinary traces of the place permutations
> weighted by $R_J^{\otimes r}$, where $R_J$ has eigenvalues $x\ge\delta$
> with multiplicities $m_x$. Indeed the cycle factor of length $\ell$
> is $\sum m_x x^\ell$. The alternating trace vanishes by dimension.
> The commuting product of the alternating projection and $E_{Jr}$
> therefore kills $\xi$, and the other arc filter commutes with both.
>
> **⟨2⟩3.** Arc $C$ satisfies the dimension test at $d_Ad_B+1$.
>
> **Proof.** At that order take the cyclic span of the filtered vector
> under the three permutation groups. The argument of P6-ARC ⟨1⟩3,
> nested ⟨2⟩1, applies separately to $A,B$ by ⟨2⟩1–2 here. Their joint
> group algebra action factors through the two place actions of dimensions
> $d_A,d_B$. The simultaneous $AB$ alternator thus acts by zero, since
> the product slots have dimension $d_Ad_B$. On the filtered vector
> $\pi(s_C)$ agrees with the inverse simultaneous $AB$ permutation.
> Alternation is unchanged by inversion.
>
> **⟨2⟩QED.** Steps ⟨2⟩1–3 prove the claim. Both $d_J$ are positive
> since $q>0$.

**⟨1⟩6.** A finite vector $u_\delta$ attains the claimed error.

**Proof.** Apply P6-ARC to ⟨1⟩5. The original coefficient is the sum
of $q^n w_n^\delta(g)$ and a complementary coefficient bounded by
$1-q^n$, since $E_n$ reduces $\pi(g)$. Use $|w_n^\delta(g)|\le1$.

**⟨1⟩7.** Along a sequence $\delta\downarrow0$, arc basis choices make
a subsequence of these vectors converge in norm.

**Proof.** By ⟨1⟩4, $\eta\to0$. For $A,B$ the size-weighted eigenvalue
measures of the reductions converge weakly to $\mu_J$ by ⟨1⟩6 on each
cycle and polynomial density on $[0,1]$. Given $\epsilon>0$, choose a
small continuity threshold $s>0$ with $\mu_J([0,s])<\epsilon$ for
both arcs. Eventually all but $2\epsilon$ of each marginal trace lies
in the first $\lfloor1/s\rfloor$ descending eigenvalues. The product
of those two spectral subspaces therefore captures at least $1-4\epsilon$
of the $AB$ trace. By Schmidt decomposition and the variational principle
the same is true of the first $\lfloor1/s\rfloor^2$ eigenvalues on $C$.
Embed all three eigenbases in $\ell^2$ in decreasing order, choosing
ties arbitrarily. Projection to the resulting finite box loses squared
norm at most $8\epsilon$ by the union bound. Finite-dimensional compactness
and a diagonal subsequence now give norm convergence.

**⟨1⟩QED.** The norm limit in ⟨1⟩7 is a unit vector. Independent basis
changes preserve the entries. At each fixed $n$, tensor powers and their
unitary coefficients are norm continuous. Use ⟨1⟩6 to identify every
coefficient, then ⟨1⟩1 for the remaining arc and necessity.

## Limits of this criterion

For a finite error budget the tail in the theorem obeys
$\eta\le(a_A(k)+a_B(k))/(1-\delta)^k$ under (T). Testing (T) itself
can require the whole sequence. The zero-purity example of P6-ARC is
a pointwise limit of physical vectors and fails (T). Testing just one
arc would allow a fixed product leg and a maximally entangled pair of
diverging rank on the other two. A trace-bearing tensor factorization of
arcs is a particular target. This theorem does not impose it on the
local algebras of a continuum vacuum.
