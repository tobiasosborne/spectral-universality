# P2-A · Which rational twists separate integer spin multiplicities?

**Inputs.** In [P2-trace](../../glossary.md#p2-trace) use integral
spins and $\lambda=0$. At a fixed dimension take a known total $g>0$,
an integer $S\ge0$ bounding $|s|$ and unknown nonnegative integer
counts $n_s$, $-S\le s\le S$, of sum $g$. Their spin polynomial is
$$
 A(z)=\sum_{s=-S}^S n_s z^s .
$$
For each angle $x$ in a nonempty menu $\mathcal X\subset\mathbb Q/\mathbb Z$
observe $A(e^{2\pi i x})$. Alternatively, for **odd** reduced
denominators one may observe just $L_1(A)=\operatorname{Re}A+
\operatorname{Im}A$. A finite precision statement below concerns
absolute errors on these values at a single level. For a thermal
application take the totals from [P2-R](rectangles.md), including
an absolute calibration, and assume exact
[P2-sample](../../glossary.md#p2-sample) data at unbounded heights
for each used angle. P2-R is the only imported result.

**Output.** Let $\mathcal D$ be the set of distinct reduced denominators
in the menu together with $1$. Write $\Phi_d$ for the cyclotomic
polynomial of order $d$ and $\varphi(d)$ for its degree. For a finite
menu put
$$
 H(z)=\prod_{d\in\mathcal D}\Phi_d(z),\qquad
 b=\sum_{d\in\mathcal D}\varphi(d).
$$
Two count vectors agree in the data exactly when
$H\mid z^S(A-A')$ in $\mathbb Z[z]$. In particular the data separate
all multiplicities at every total $g$ **if and only if** $b>2S$.
For a given $g$ the exact refinement is ⟨1⟩3. One odd prime
denominator $d>2S$ therefore suffices, even at one mixed real
quadrature. Unbounded denominators separate every finite level.
No bounded set of denominators works at all dimensions on this
integer spin trace class. Uniform separation and precision costs
are given in ⟨1⟩5–6.

**⟨1⟩1.** Vanishing of an integer polynomial at one primitive
$d$-th root is equivalent to divisibility by $\Phi_d$.

**Proof.** Here are the needed elementary facts. Induction in
$z^d-1=\prod_{e\mid d}\Phi_e(z)$ and monic division give
$\Phi_d\in\mathbb Z[z]$. Let $f$ be the monic irreducible rational
factor containing a primitive root $\zeta$, integral by Gauss's lemma.
If a prime $p\nmid d$ takes it to a root $\zeta^p$ of another
irreducible factor $h$, then $f(z)\mid h(z^p)$, also integrally.
Modulo $p$ this gives $\bar f\mid\bar h^p$, so $\bar f,\bar h$ have
a common factor. Their product divides $z^d-1$, impossible since
the latter is square-free modulo $p$. Thus the roots of $f$ are
closed under all such powers, hence include every primitive root.
This proves irreducibility. Monic division gives the claim.

**⟨1⟩2.** A single mixed real value is injective on the field of
$d$-th roots for odd $d$.

**Proof.** Put $K=\mathbb Q(\zeta)$ for a primitive root.
If $w\in K$ has $\operatorname{Re}w+\operatorname{Im}w=0$ and is
nonzero, $w/\bar w=-i$ belongs to $K$. But
$K(i)=\mathbb Q(\zeta_{4d})$ has degree
$\varphi(4d)=2\varphi(d)$ for odd $d$ by ⟨1⟩1 and the Chinese
remainder theorem. Thus the kernel is zero. This argument uses
rational coefficients. It fails on the full real vector space of
multiplicities.

**⟨1⟩3.** The divisibility and total-dependent criteria are exact.

**Proof.** Write $P=z^S(A-A')$. Known total imposes $P(1)=0$.
Steps ⟨1⟩1–2 and coprimality of distinct cyclotomic polynomials over
$\mathbb Q$ give exactly $H\mid P$, integrally by monic division.
A nonzero candidate has degree at most $2S$ and coefficient sum zero.
Conversely for any such nonzero multiple define
$$
 \nu(P)=\tfrac12\sum_j |[z^j]P|.
$$
Its positive and negative coefficients separately have sum $\nu(P)$.
They supply two different count vectors after the index shift by $-S$.
Both can be padded with identical counts to total $g$ exactly when
$\nu(P)\le g$. Every collision gives such a multiple with that bound.
Thus for fixed $g$ the test is absence of any such multiple, a finite
search since each coefficient has magnitude at most $g$. For
unrestricted $g$ the polynomial $H$ itself works when $b\le2S$,
and no nonzero candidate works otherwise. For an infinite menu,
infinitely many distinct roots force $P=0$. This proves all degree
claims, including the prime choice since $1+\varphi(d)=d$ for prime
$d>1$.

**⟨1⟩4.** The same classification applies level by level to the
specified thermal data.

**Proof.** The unshifted trace $e^{-2\pi y\kappa}Z(x+iy)$ is known
after P2-R calibration. At any fixed angle subtract the previously
recovered lower **values** at that angle, then multiply by
$e^{2\pi y\Delta_\alpha}$. Along any supplied heights tending to
infinity the result tends to $A_\alpha(e^{2\pi i x})$, even if it is
zero. Indeed the tail is bounded by the higher unshifted heat at any
fixed earlier time, times $e^{-2\pi(y-t)(\Delta_{\alpha+1}-\Delta_\alpha)}$
and $e^{2\pi t\Delta_\alpha}$ for earlier time $t>0$. The same
calculation commutes with the real projection, with norm $\sqrt2$.
Take $S=\lfloor\Delta_\alpha\rfloor$. Conversely a collision in ⟨1⟩3
can be placed at one dimension $\Delta\ge S$, $\Delta>0$, together
with the same vacuum and any identical remaining spectrum. Nonnegative
weights follow from $|s|\le\Delta$. All traces on the menu then agree
at **all** heights. These constructions need no modular law.

**⟨1⟩5.** The minimum nonzero separation at a single distinguishing
angle of order $d>1$ has explicit lower bounds. For complex values
it is at least
$$
 (2g)^{-(\varphi(d)-2)/2}\quad(d>2),
 \qquad 1\quad(d=2).
 \tag{1}
$$
For the mixed real projection at odd $d>1$ it is at least
$$
 \tfrac12 (4\sqrt2\,g)^{-(\varphi(d)-1)}.
 \tag{2}
$$

**Proof.** The nonzero difference $w=A(\zeta)-A'(\zeta)$ is an
algebraic integer in $K$. The product over conjugate embeddings is
a nonzero integer, as seen also from the integer determinant of
multiplication on $\mathbb Z[\zeta]$. Every conjugate has magnitude
at most $2g$. For $d>2$ two embeddings have magnitude $|w|$, giving
(1). For $d=2$ the difference is integral. For (2) use
$U=(1-i)w+(1+i)\bar w=2L_1(w)$, nonzero by ⟨1⟩2. In $K(i)$ its
conjugates have magnitude at most $4\sqrt2\,g$ and two embeddings
give $|U|$ since $U$ is real. Apply the same determinant argument
in degree $2\varphi(d)$ and divide by two. With multiple angles
use the minimum of the applicable bounds over the nontrivial
denominators, in maximum norm.

**⟨1⟩6.** The exact adversarial error threshold for a finite
injective menu is half its minimum separation. Reducing the number
of observations can have a large precision cost.

**Proof.** With at least two candidates, let $\sigma$ be their minimum
pairwise output distance in maximum norm, using modulus for a complex
coordinate. Balls of radius $e<\sigma/2$ are disjoint, and the midpoint
of a closest pair is ambiguous at $e=\sigma/2$. For $l$ complex
coordinates, $N=\binom{g+2S}{2S}$ candidates lie in a product of
discs of radius $g$. The open product balls of radius $\sigma/2$
about them are disjoint in a product of discs of radius $g+\sigma/2$.
Comparison of volumes gives
$$
 \sigma\le\frac{2g}{N^{1/(2l)}-1}.
$$
For $l$ mixed real values the same proof with intervals gives
$2\sqrt2\,g/(N^{1/l}-1)$. These are upper bounds for the worst pair
among all count vectors, without imposing field-theoretic constraints.
With only one candidate no measurement is necessary.

**⟨1⟩QED.** Steps ⟨1⟩1–4 give the exact kernel and both quantifier
versions of injectivity. Steps ⟨1⟩5–6 delimit the precision needed
for the finite angular inverse.

## Scope

All claims concern integral spins with the indicated phase calibration.
The real part alone identifies at most the folded counts at spins
$\pm s$. The mixed real functional exploits integer arithmetic at
odd denominator. The estimates here concern *level values*, before
errors in extracting them from a sum over dimensions.
