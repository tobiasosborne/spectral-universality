# P5-DIV · What extra data turn a divisor into a normalized observable?

[Register](../../dag.md) · [Conventions](../../glossary.md) · Proposed

**Inputs.** In a fixed holomorphic line with specified frames over a
connected complex manifold, take the Cartier divisor of a nonzero
meromorphic section. Thus one knows local defining meromorphic functions
modulo multiplication by holomorphic units, including all orders.
[P5-MALG](../../glossary.md) gives context for this distinction. No
Riemann–Hilbert existence theorem is imported.

For the inversion below take a global frame over $\mathbb C^k$,
$1\le k<\infty$, a holomorphic representative $\mathcal T$ and a
regular nonzero basepoint, translated to $0$. Assume the **growth input**
$$
 \log^+|\mathcal T(z)|\le C(1+\|z\|^d),\qquad C<\infty,\quad d\in\mathbb N.
$$
One may use any known larger positive integer $d$. Supply either the
value and positive-order log derivatives through total degree $d$ at
$0$, or growth-compatible calibrations on rays as specified below.
For each connection ratio specify the two frames, model functions,
paths, branches and nonzero limiting behaviour. All input here is exact.
There are no imported result IDs.

**Output.** The ambiguity before calibration is the group of global
holomorphic units in the section problem. In the growth class it is
exactly $\exp P$, $\deg P\le d$ (no prescribed common constant $C$).
There is a reconstruction by convergent products in one variable and
restriction to lines in several variables. One nonzero limiting
normalization on a ray suffices in one variable. For a finite set of
directions in several variables the corresponding criterion is
injectivity of evaluation in each homogeneous degree $1,\ldots,d$.
The resulting scalar gives connection ratios when the indicated
asymptotics exist.

**⟨1⟩1.** Two sections in the stated line with the same divisor differ by
a global holomorphic unit.

**Proof.** Their local ratios extend as units by the Cartier condition,
and the frame changes cancel. Conversely any such unit preserves the
divisor. A nontrivial loop need not admit a single-valued logarithm of
the ratio. For example $z$ is a unit on $\mathbb C^\times$. If a flat
structure has not been specified, the divisor cannot determine its
holonomy. On the universal cover of $\mathbb C^\times$ the functions
$e^{\alpha w}$, $z=e^w$, give nowhere-zero equivariant sections with
multipliers $e^{2\pi i\alpha}$.

**⟨1⟩2.** On each fixed line $z=tv$, $v\ne0$, let $f(t)=\mathcal T(tv)$.
Its zeros $a$ are counted with order. For $n>d$,
$$
 [t^n]\log f(t)=-\frac1n\sum_a a^{-n}.
 \tag{1}
$$
The sum is absolutely convergent.

> **⟨2⟩1.** On a circle of radius $R$ free of zeros, the mean of
> $\log|f|$ equals $\log|f(0)|+\sum_{|a|<R}\log(R/|a|)$.
>
> **Proof.** Divide by $\prod_{|a|<R}R(t-a)/(R^2-\bar a t)$, whose
> boundary modulus is one. The quotient has a holomorphic logarithm
> through the closed disc. Apply the mean value identity to its real
> part.
>
> **⟨2⟩2.** The zero count in $|t|\le R$ is $O_v(1+R^d)$ and the mean
> of $|\log|f||$ on the circle is $O_v(1+R^d)$ for zero-free circles.
>
> **Proof.** For the count use ⟨2⟩1 at a zero-free radius between $2R$
> and $3R$. Every inner zero contributes at least $\log 2$. For the
> mean absolute value, twice the positive part minus the signed value
> gives the absolute value. Apply the growth bound and ⟨2⟩1.
>
> **⟨2⟩3.** At degree $n>0$ the log of the quotient in ⟨2⟩1 contributes
> $O_v((1+R^d)R^{-n})$ to the coefficient at the origin.
>
> **Proof.** Integrate its real part against $2e^{-in\theta}/R^n$
> with normalized angular measure and use ⟨2⟩2.
>
> **⟨2⟩QED.** The log of each removed factor contributes
> $(-a^{-n}+\bar a^n/R^{2n})/n$. The sum of the second terms is
> $O_v((1+R^d)R^{-n})$ by ⟨2⟩2. The first terms converge absolutely
> by dyadic summation for $n>d$. Send $R\to\infty$ in ⟨2⟩3.

**⟨1⟩3.** The growth-class ambiguity is precisely the asserted polynomial
exponential, and a calibrated log jet reconstructs the observable.

**Proof.** The quotient in ⟨1⟩1 has a holomorphic logarithm on
$\mathbb C^k$. Its homogeneous components above degree $d$ vanish
on every line by ⟨1⟩2, hence vanish identically. Conversely a polynomial
exponential of the stated degree preserves the order bound. On a given
line write $c_j=[t^j]\log f(t)$ and use
$$
 f(t)= f(0)\exp\left(\sum_{j=1}^d c_j t^j\right)
 \prod_a\left(1-\frac{t}{a}\right)
 \exp\left(\sum_{j=1}^d\frac{(t/a)^j}{j}\right).
 \tag{2}
$$
The log of a tail factor is $O_d(|t/a|^{d+1})$ for $|a|>2|t|$.
The product converges locally uniformly by ⟨1⟩2. Its log coefficients
give (1), and the identity theorem extends the equality. The basepoint
avoids any line contained in the divisor. Pullback includes tangency
multiplicities. Values on lines, or polarization of (1) at each degree
and the entire Taylor series of $\mathcal T$, give the multivariate
reconstruction. The estimates for fixed $n>d$ above are uniform on the
unit sphere of directions with the fixed growth constant and base value.

**⟨1⟩4.** Let $V$ be a nonempty finite set of nonzero directions, and
specify $\mathcal T(rv)/m_v(r)\to b_v\in\mathbb C^\times$ as
$r\to+\infty$ for every $v\in V$. Each $m_v$ is continuous and nonzero
eventually. These data fix the scalar exactly when every homogeneous
polynomial of each degree $1,\dots,d$ vanishing on $V$ is zero.

**Proof.** Divide the product in (2), omitting the prefactor, by $m_v$
on a sufficiently far tail. A continuous log there equals
$-\sum_{j=1}^d c_j r^j+O(1)$ because the prescribed ratio has a
nonzero limit. Descending in degree, divide by the highest remaining
power of $r$, take the limit and subtract that term. This gives
the $c_j$ independently of log branch. The remaining multiplicative
limit fixes $\mathcal T(0)$ using $b_v$. Interpolate the homogeneous
jets and use ⟨1⟩3. Conversely $\exp P$ for any nonzero vanishing
homogeneous polynomial of an allowed degree is invisible along all
the rays. For $k=1$ any one nonzero direction passes the test.

**⟨1⟩5.** Suppose scalar representatives $f_i$ obey
$f_i(z_i(R))/m_i(R)\to C_i\in\mathbb C^\times$ on the chosen ends,
$i=1,2$. On a zero- and pole-free path from $z_1(R)$ to $z_2(R)$
let $J(R)$ be the product of exponentiated integrals of $d\log f$
on frame segments and of the scalar frame transition ratios
$f_{\rm new}/f_{\rm old}$ at switches. Then
$$
 \frac{C_2}{C_1}=\lim_{R\to\infty}J(R)\frac{m_1(R)}{m_2(R)} .
 \tag{3}
$$

**Proof.** The product telescopes at finite $R$. Branches on covers
must use the specified lift. Multiplying both sections by a common
constant leaves (3) invariant. A general unit with different limiting
values instead changes the ratio by their quotient. If the two relative
model errors are bounded by $\eta_i$ at that $R$, $\eta_1<1$, the
relative error in (3) is at most $(\eta_1+\eta_2)/(1-\eta_1)$.

**⟨1⟩QED.** Steps ⟨1⟩1–4 classify and remove the ambiguity under the
respective inputs, and ⟨1⟩5 gives the calibrated connection ratios.

## Limits of this inference

The positive real asymptotics to every algebraic order alone do not
replace the growth bound. The factor $\exp(e^{-z})$ preserves them and
all zeros while changing the scalar. A unit that tends to one at positive
infinity and to $e$ at negative infinity is
$\exp(\exp(-e^z))$. These are scalar connection constants. They neither
supply an auxiliary ODE nor identify its Stokes matrices. Even the
Fredholm product convention needs the variable specified. In
$\det(I+zA)$ for fixed trace-class $A$, the eigenvalue product
[P5-FRED](../../glossary.md) already fixes the prefactor. This argument
does not apply with $z$ moving the endpoint of $A$.
