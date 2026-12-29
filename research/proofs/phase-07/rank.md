# P7-RANK · Which weighted Airy kernels have a finite Cauchy numerator?

**Standing.** Proposed obstruction and construction. This specifies
the representation being tested. The rank of a separated numerator,
the matrix size of a jump problem, and the number of spectral poles
are three distinct quantities.

**Inputs.** Use any complex measure $\mu$ of
[P5-weight](../../glossary.md#p5-weight), with one finite positive
exponential tilt. In unshifted coordinates write
$$
 L_\mu(x,y)=\int\operatorname{Ai}(x+r)\operatorname{Ai}(y+r)\,d\mu(r).
$$
Use [P5-AENT](../phase-05/airy-growth.md) and
[P5-POS](../phase-05/airy-positive.md) for entireness, the row
transform and the full Airy involution on Schwartz functions and
tempered distributions. Fix **any** nonconstant rational $p=P/Q$
with coprime polynomials and degree $d=\max(\deg P,\deg Q)$.
Test on an open real rectangle avoiding its poles. Separation rank
is the least number of products of a function of $x$ and a function
of $y$ with the given sum, or infinity if there is no such finite
representation. One may multiply by arbitrary nowhere-zero separate
scalar factors on the rectangle.

**Output.** The rank of $(p(x)-p(y))L_\mu(x,y)$ is finite exactly when
$$
 d\mu(r)=\sum_{j=1}^m
   \big(\alpha_j 1_{r\ge c_j}\,dr+\beta_j\delta_{c_j}(dr)\big)
 \tag{1}
$$
for distinct real $c_j$ and nonzero pairs $(\alpha_j,\beta_j)$.
The rank in this case is exactly
$$
 2d\,\#\{j:\alpha_j\ne0\}
       +2\,\#\{j:\alpha_j=0,\ \beta_j\ne0\}.
 \tag{2}
$$
For $p(x)=x$ every such kernel even admits a finite numerator
$f(x)^T g(y)$ with dual rational equations $f'=A f$, $g'=-A^T g$,
possibly in a nonminimal dimension. In contrast, any positive
filling in the XXZ crossover with $\kappa>0$ has infinite direct
numerator rank for every rational $p$. A distinct obstruction for
the dual representation is given in ⟨1⟩6.

## Proof

**⟨1⟩1.** If the numerator has finite rank on the rectangle,
the entire function
$$
 N(x,y)=(P(x)Q(y)-Q(x)P(y))L_\mu(x,y)
$$
has finite separation rank on the full real plane.

**Proof.** Multiplication by the denominators and nonzero separate
factors preserves rank on the rectangle. All minors of order one
above that rank vanish there and hence everywhere by successive
one-variable continuation. The largest nonzero minor realizes
the rank, since its columns span every other column by solving
at its selected rows and using the next minors. This argument
also applies to almost-everywhere separated formulas by continuity
of the minors. The zero kernel is immediate.

**⟨1⟩2.** Finite rank implies that the differential operator
$$
 \mathcal T=P(\mathcal D)\,M_\mu\,Q(\mathcal D)
             -Q(\mathcal D)\,M_\mu\,P(\mathcal D),
 \qquad \mathcal D=\partial_r^2-r ,
 \tag{3}
$$
has formal transpose of finite rank on compactly supported smooth
tests as a distribution-valued map. Here $M_\mu u=u\mu$.

**Proof.** Fix $y$ and write $H_y(r)=\operatorname{Ai}(y+r)$.
By P5-POS (3) the Airy transform in $x$ takes the column of $L_\mu$
to $H_y\mu$. Multiplication by $x$ becomes $\mathcal D$ by
the Airy equation, first on Schwartz functions and then by duality.
Also $\mathcal D H_y=yH_y$. Thus the transform of $N(\cdot,y)$
is $\mathcal T H_y$. These columns exist as tempered distributions:
the positive exponential tilt controls the negative tail, and
$H_y$ and its derivatives have arbitrarily fast exponential decay
on the positive tail. There is no need to assume that $\mu$ itself
is tempered.

For any compact smooth test $\varphi$, the scalar function of $y$
given by pairing $\mathcal T H_y$ against $\varphi$ is the Airy
transform in $y$ of $\mathcal T^t\varphi$. This last distribution
is compactly supported. The functions so obtained lie in a fixed
finite-dimensional space by ⟨1⟩1, taking a basis of columns and
pairing its transformed columns with the test. The Airy involution
is injective on the compact distributions by P5-POS ⟨1⟩1. This
proves the assertion.

**⟨1⟩3.** A finite-rank operator in ⟨1⟩2 forces $\mu'$ to have
finite support.

**Proof.** By exchanging $P,Q$ or subtracting a constant multiple
of one from the other, assume degrees $m_1>m_2\ge0$. This only
changes (3) by an overall nonzero constant. Let the leading
coefficients be $b_1,b_2$. The highest possible nonzero differential
coefficient in (3), at order $2(m_1+m_2)-1$, is
$2(m_1-m_2)b_1 b_2\mu'$. Indeed the top terms of order
$2(m_1+m_2)$ cancel, each polynomial in $\mathcal D$ has vanishing
next-to-top derivative coefficient, and hitting the multiplier once
gives the claimed coefficient. This distributional product rule
holds on compact smooth inputs.

On any open interval where $\mathcal T^t$ vanishes on all compact
tests, (3) vanishes there as a distributional operator. Its
coefficients vanish there: insert a cutoff times $e^{u r}$, with
cutoff one near a given compact subinterval, multiply the result
locally by $e^{-u r}$ and compare polynomial coefficients in $u$.
In particular $\mu'$ vanishes on that interval. Infinitely many
support points of $\mu'$ would therefore give arbitrarily many
disjoint intervals, each with a nonzero output of $\mathcal T^t$
supported in it. The outputs are independent, contradicting ⟨1⟩2.
A measure with zero distributional derivative on each complementary
interval is a constant density there, by testing primitives of
zero-integral functions. The far left density is zero by the
tilt. Removing the resulting jumps leaves a measure on the finite
set, necessarily atomic. This is (1).

**⟨1⟩4.** Formula (1) gives exactly the rank (2).

> **⟨2⟩1.** One site contributes
> $$
> \frac{P(x)Q(y)-Q(x)P(y)}{x-y}
> \big(u(x)v(y)-v(x)u(y)\big)
> $$
> to $N$, with $u(x)=\operatorname{Ai}(x+c_j)$ and
> $v(x)=\alpha_j u'(x)-\beta_j(x+c_j)u(x)$.
>
> **Proof.** Integrate the Wronskian derivative for the step density
> and use the point evaluation for the atom. The polynomial divided
> difference has degree at most $d-1$ in each variable and its
> coefficient matrix in degrees $0,\ldots,d-1$ is invertible.
> Indeed choose a generic constant $c$ with $P-cQ$ of degree $d$
> and $d$ simple roots. Excluded finite critical values come from the
> finitely many zeros of $P'Q-PQ'$ and possible degree loss. At those
> $d$ roots in the first argument the divided differences are nonzero
> multiples of $(P(y)-cQ(y))/(y-x)$, independent by evaluation at
> the roots.
>
> **⟨2⟩2.** Each site with $\alpha_j\ne0$ contributes an invertible
> skew block of size $2d$ on the functions $x^l u,x^l v$,
> $0\le l<d$. For a pure atom the expression reduces to the skew
> block on $P u,Q u$ of size two. All these function lists together
> are independent on every real interval.
>
> **Proof.** The block statement follows from ⟨2⟩1. At one site with
> a nonzero step, a polynomial combination divided by $u$ is a
> polynomial plus $\alpha_j$ times a polynomial times $u'/u$.
> Unless both vanish, it has a nonzero leading integer or half-integer
> power at positive infinity, since $u'/u\sim-\sqrt{x+c_j}$
> by [P7-Ai](../../glossary.md#p7-ai). The two powers cannot cancel
> at leading order. For an atom use independence of $P,Q$. Between
> sites, the smallest shift has exponentially slower decay than
> every later shift up to any polynomial by the same asymptotic.
> Remove it successively. Interval independence follows by entireness.
>
> **⟨2⟩QED.** The combined coefficient matrix has full block rank.
> Independent finite functions admit an invertible sampling matrix,
> so this rank is also a lower bound for any separated description.
> Undoing the denominators gives (2).

**⟨1⟩5.** The stated rational dual closure exists for $p(x)=x$.

**Proof.** At a nonzero step use $f=(u,v)^T$ and $g=J f$, with
$J$ as in [P7-JUMP](jump.md). The change from $(u,u')^T$ to $f$
is polynomial with constant nonzero determinant $\alpha_j$.
Thus its transformed Airy connection is rational and traceless,
and $g$ solves the negative transpose equation. For a pure atom
write $U=(u,u')^T$, $U'=B U$ and $C=\operatorname{diag}(\beta_j,0)$.
Use the block system $\operatorname{diag}(B,-B^T)$ and its dual,
with initial solutions $(U,0)^T$ and $(0,U)^T$ understood as block
columns. Gauge the first by
$\left(\begin{smallmatrix}I&0\\x C&I\end{smallmatrix}\right)$
and the second by the inverse transpose. Their cross pairing at
$x,y$ is $\beta_j(x-y)u(x)u(y)$ as required. Take direct sums.
All changes are polynomial with polynomial inverses.

**⟨1⟩6.** The pure exponential profile admits a dual, rank-two
numerator without rational dual closure in the direct coordinates
of that dual kernel.

**Proof.** For $\gamma>0$ the determinant also has kernel
$D(x,y)=e^{-\gamma(x+y)/2}L_{\rm Airy}(s+x,s+y)$ on $x,y>0$,
where $L_{\rm Airy}$ denotes the unweighted Airy compression,
by the cyclic factorization in P7-JUMP. Its numerator for $p(x)=x$
is separated of rank two by the Wronskian formula and the nonzero
separate multipliers. If a representation
$(x-y)D(x,y)=f(x)^Tg(y)$ of any finite size had
$f'=A f$, $g'=-A^T g$ for one rational matrix $A$, then
$(\partial_x+\partial_y)D$ would have finite rank on every
pole-free open subrectangle by expanding
$(A(x)-A(y))/(x-y)$ entrywise after clearing denominators.
But the actual derivative equals
$$
 -\gamma D-e^{-\gamma(x+y)/2}\operatorname{Ai}(s+x)\operatorname{Ai}(s+y).
$$
For real $s$ the first term has infinite rank, since the Gram vectors
of the unweighted Airy compression at any finite list of distinct
positions are independent by the same translate argument as in
⟨1⟩4. Analyticity gives the same obstruction on any open rectangle.

**⟨1⟩QED.** Steps ⟨1⟩1–4 give the exact direct rank classification.
Step ⟨1⟩5 supplies rational dual equations in the finite class and
⟨1⟩6 separates a different rank notion. The profile of
[P7-front](../../glossary.md#p7-front) has a genuinely varying
density for every $\nu>0,\kappa>0$, so fails (1). This excludes
the specified direct Cauchy representations and the rational dual
ansatz of ⟨1⟩6. It leaves open more general finite-dimensional
descriptions of the same scalar determinant.
