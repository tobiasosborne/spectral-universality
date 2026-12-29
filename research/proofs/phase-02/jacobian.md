# P2-J · How many exact scalars identify a smooth family locally?

**Inputs.** Let $U\subset\mathbb R^r$ be open, $r\ge1$. On it take
a family of reduced heat sums
$$
 B_u(y)=\sum_{a\in I}\exp(-2\pi y E_a(u)),\qquad y>0,
$$
where $I$ is finite or countable, each $E_a\ge0$ is $C^1$ and one label
is identically zero. Repetitions are allowed. On compact subsets require
locally uniform absolute summability of
$(1+\|dE_a\|)e^{-2\pi t E_a}$ for each $t>0$. Observations are
$$
 M_m(u)=C_m B_u(m)/B_u(1)^m,\qquad m\in\{2,3,\ldots\},
 \tag{1}
$$
where the positive $C_m$ are known and independent of $u$. This includes
[P2-trace](../../glossary.md#p2-trace) rectangles with a common oscillator
factor removed. Fix $u_*\in U$. Group the labels there by equal value
$D_j=E_a(u_*)$ in increasing order and put
$$
 g_j=\#\{a:E_a(u_*)=D_j\},\qquad
 b_j=g_j^{-1}\sum_{a:E_a(u_*)=D_j}dE_a(u_*).
$$
No imported result IDs. All derivatives below are in the parameters.

**Output.** The rank of the differentials of the whole rectangular
family, or of any unbounded subset, is $\dim\operatorname{span}\{b_j\}$.
If it equals $r$ there is an $m_*(u_*)$ such that **any** $r$ distinct
orders at least $m_*(u_*)$ form local $C^1$ coordinates at $u_*$.
The neighbourhood may depend on the orders. In such a neighbourhood
fewer than $r$ real $C^1$ scalar queries, even chosen adaptively, cannot
identify the parameters everywhere. This is a local statement about
exact data. The large-order Jacobian can be extremely small.

**⟨1⟩1.** Up to nonzero row factors, the differentials of (1) are
$$
 F_m=\sum_j v_j e^{-m t_j},\qquad
 v_j=g_j(b_j-\beta),\quad t_j=2\pi D_j,\quad
 \beta=\frac{\sum_jg_j b_j e^{-t_j}}{\sum_jg_j e^{-t_j}}.
 \tag{2}
$$
The vectors $v_j$ span exactly the span of the $b_j$.

**Proof.** The summability assumptions justify differentiation at
$u_*$. Indeed $d\log M_m=-2\pi m F_m/B_{u_*}(m)$. All labels vanishing
at $u_*$ have a local minimum there, so $b_0=0$ and $v_0=-g_0\beta$.
Thus every $b_j$ belongs to the span of the $v_j$ and conversely.
The sums are in finite-dimensional spaces. Also
$\sum_j\|v_j\|e^{-t_j}<\infty$ and each bounded interval contains
only finitely many $t_j$ by finiteness of $B_{u_*}(1)$.

**⟨1⟩2.** On any unbounded subset the $F_m$ span the same subspace.

**Proof.** If a linear functional annihilates them but misses some
$v_j$, choose the first such $j$. Multiply its value on (2) by
$e^{mt_j}$ and take $m\to\infty$ along the subset. Dominated convergence
from ⟨1⟩1 leaves just its nonzero value on $v_j$, a contradiction.
This proves the rank assertion including rank zero.

**⟨1⟩3.** For any fixed $a_1<\cdots<a_r$ and strictly decreasing
positive integers $m_1>\cdots>m_r$, the determinant
$T=\det[e^{-m_i a_j}]_{i,j=1}^r$ satisfies
$$
 c(a)e^{-\sum_i m_i a_i}\le |T|
 \le r!\,e^{-\sum_i m_i a_i}
 \tag{3}
$$
with $c(a)>0$ independent of the orders.

> **⟨2⟩1.** The determinant is nonzero.
>
> **Proof.** A nonzero real combination of $k$ distinct real exponentials
> in one real variable has at most $k-1$ distinct real zeros. Divide by
> the first exponential, differentiate to remove the constant, and use
> Rolle's theorem inductively, starting with a single term. A null vector
> would give $r$ zeros at the distinct $m_i$.
>
> **⟨2⟩2.** After division by the exponential in (3) the determinant is
> bounded above in modulus by $r!$ and away from zero.
>
> **Proof.** A permutation $\pi$ in the determinant has relative exponent
> cost
> $$
> \sum_i m_i(a_{\pi(i)}-a_i)
> =\sum_{l<r}(m_l-m_{l+1})
>    \sum_{i\le l}(a_{\pi(i)}-a_i).
> $$
> Each inner sum is nonnegative, vanishing exactly if $\pi$ preserves
> that initial segment. This proves the upper bound. On a hypothetical
> sequence with quotient tending to zero, pass to a subsequence where
> each of the finitely many positive integer gaps is fixed or tends
> to infinity. In the limit only permutations preserving every cut at a
> diverging gap survive. The normalized determinant factors into normalized
> determinants on the resulting consecutive blocks. Within each block
> the gaps are fixed, and a common shift of its orders cancels from the
> normalized determinant. Each block therefore contributes a fixed
> nonzero value by ⟨2⟩1, also for singleton blocks.
>
> **⟨2⟩QED.** The contradiction in ⟨2⟩2 proves (3).

**⟨1⟩4.** In full rank the first independent rows from the ordered
list $(v_j)$ give the dominant term in the determinant of $F_{m_i}$,
uniformly as $\min_i m_i\to\infty$ over distinct orders.

**Proof.** Let $k_l$ be the first index at which the rank of the initial
segment reaches $l$, $1\le l\le r$. Expand the determinant of rows
$F_{m_i}$ by multilinearity, ordering $m_1>\cdots>m_r$. Group distinct
indices $J=(j_1<\cdots<j_r)$ to get
$$
 \sum_J \det[e^{-m_i t_{j_l}}]_{i,l}\,
           \det[v_{j_l}]_{l=1}^r .
 \tag{4}
$$
The products of summable norms in ⟨1⟩1 justify the expansion.
Nonzero terms have $j_l\ge k_l$ for every $l$. For $J=K=(k_1,\ldots,k_r)$
divide by $\exp(-\sum_i m_i t_{k_i})$. By (3) the magnitude stays above
a fixed positive constant. The sum of magnitudes of all other terms
after this division is bounded by
$$
 r!\sum_{\substack{J\ne K\\j_l\ge k_l}}
 \left(\prod_l\|v_{j_l}\|\right)
 e^{-(\min_i m_i)\sum_l(t_{j_l}-t_{k_l})}.
$$
Each exponent gap in the sum is strictly positive in total. At minimum
order one the bound is finite by ⟨1⟩1. Hence it tends to zero by
dominated convergence, with no restriction on the ratios of the orders.

**⟨1⟩5.** The rank bound is also a local lower bound for deterministic
identification in full rank.

**Proof.** By ⟨1⟩4 and the inverse function theorem, any indicated
$r$ orders give local coordinates. Start inside one such coordinate
neighbourhood. On a connected open parameter patch, fix the next query
specified by the earlier transcript. If its differential vanishes
everywhere on the current patch it is constant there. Otherwise take a
point of nonzero differential and restrict to a small connected piece
of its level manifold through this point, using the implicit function
theorem. The transcript is now fixed on a patch of dimension decreased
by at most one. Iterate using local coordinates on the current manifold.
With fewer than $r$ real queries some transcript thus retains a
positive-dimensional family. Decisions based on previous answers need
no continuity, since the next query is fixed along that family. Complex
values count as at most two real queries.

**⟨1⟩QED.** Steps ⟨1⟩1–2 give the exact differential rank. Steps
⟨1⟩3–5 give eventual invertibility and the matching local lower bound.

## Scope

When the rank drops this differential test makes no assertion about
nonlinear injectivity. Degenerate levels contribute their **mean**
differential. Replacing it by a list of independently labelled slopes
could overestimate the rank. Infinite-precision encodings by discontinuous
scalar probes are outside the query model.
