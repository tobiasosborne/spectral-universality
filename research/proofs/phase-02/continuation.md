# P2-M · Which analytic continuation in replica order is determined?

**Inputs.** Let $\mathcal M\subset\{2,3,\ldots\}$ be unbounded.
Compare three domains for data at the orders in $\mathcal M$.

1. Sums $f(w)=\sum_{p_j>0}p_j^w$, $p_j\ge0$, $\sum p_j\le1$,
   with real logarithms of positive bases. Thermal lists are those
   of [P2-R](rectangles.md), our sole imported result.
2. General probability measures $\mu$ on $[0,1]$ giving
   $f_\mu(w)=\int p^{w-1}\,d\mu(p)$ on $\operatorname{Re}w>1$,
   the integrand zero at $p=0$. Total mass is known.
3. Arbitrary bounded holomorphic functions on $\operatorname{Re}w>1$.

For convergence questions take the matrices of P2-R with their fixed
order limits. Use [P2-trace](../../glossary.md#p2-trace) in the thermal
specialization. For background on the moment criterion see
[P2-Muntz](../../glossary.md#p2-muntz), Theorems 2.1–2.2.

**Output.** In class 1 every unbounded set determines the list of
positive entries and its holomorphic sum. Thermal sums extend uniquely
to $\operatorname{Re}w>0$ in that class. In **each** of classes 2 and
3 the necessary and sufficient condition for uniqueness throughout
the class is
$$
 \sum_{m\in\mathcal M}1/m=\infty .
 \tag{1}
$$
In class 2 this is uniqueness of the measure too. Failure can occur
even among absolutely continuous positive measures with transforms
holomorphic on $\operatorname{Re}w>0$. For unrestricted holomorphic
interpolation even all positive integers do not suffice. The convergence
and entropy assertions in ⟨1⟩5–7 distinguish exact continuation of the
limit from passage to the limit at noninteger orders.

**⟨1⟩1.** The class 1 claim holds, and the thermal continuation is
given by the heat sum.

**Proof.** P2-R ⟨1⟩2 determines the positive list. On
$\operatorname{Re}w\ge1$ the series is uniformly absolutely convergent,
and in the interior holomorphic. For the thermal list, normal
convergence holds on $\operatorname{Re}w>0$ since $\sum p_j^t<\infty$
for every $t>0$. Thus $f(w)=B(w)/B(1)^w$, where
$B(w)=\sum_\alpha g_\alpha e^{-2\pi w\Delta_\alpha}$. This is an
extension of a specified spectral sum. Adding $\sin(\pi w)$ preserves
all integer values and destroys uniqueness without any restriction
on holomorphic growth or spectral form.

**⟨1⟩2.** Condition (1) implies uniqueness in classes 3 and 2.

**Proof.** Map the half-plane to the unit disc by $z=1-2/w$.
Integer $m$ maps to $a_m=1-2/m\in[0,1)$. If a nonzero bounded
difference vanishes there, remove its finite-order zero at $0$ if
present by dividing by a power of $z$. The quotient is still bounded
and has nonzero value at zero. For any finite choice of the remaining
zeros divide further by the corresponding factors
$(a_m-z)/(1-a_m z)$. The resulting analytic function has supremum
at most the preceding bound, by the maximum principle on circles
tending to the unit circle, where each of those finitely many factors
has modulus one. Hence the nonzero value at zero before this last
division is bounded by the fixed bound times $\prod_m a_m$ over the
finite choice. Under (1) these products tend to zero. This proves
uniqueness in class 3. Class 2 transforms are bounded by one and
holomorphic there by domination on compact subsets. Equality gives
all positive integral moments, and equal masses give the constant
moment. Polynomial density on $[0,1]$ then determines the measures.

**⟨1⟩3.** If (1) fails, the selected powers and the constant miss
an integer power even in a weighted Hilbert space.

**Proof.** Let $J=\{0\}\cup\{m-1:m\in\mathcal M\}$. Choose a positive
integer $h\notin J$, possible since (1) fails. For each finite
$K\subset J$ the squared distance of $x^h$ from the powers with
exponents in $K$ in real $L^2([0,1],x^2 dx)$ is
$$
 \frac1{2h+3}\prod_{k\in K}
       \left(\frac{h-k}{h+k+3}\right)^2 .
 \tag{2}
$$
Indeed, for the orthogonal residual $r=x^h-\sum_{k\in K}c_k x^k$ the
rational function
$$
 \int_0^1 x^z r(x)x^2 dx
  =\frac1{z+h+3}-\sum_{k\in K}\frac{c_k}{z+k+3}
$$
initially for real $z\ge0$ vanishes at $z=k$ for each $k\in K$.
Its common numerator is a constant times $\prod_{k\in K}(z-k)$,
by the degree bound and residue one at $-h-3$. That residue fixes
the constant as $\prod_{k\in K}(h-k)/(h+k+3)$. Evaluation at $h$
is the squared residual norm, proving (2). The absolute factors
for $k>h$ are $1-(2h+3)/(h+k+3)$. Their deficits sum to a finite
number, so the limiting product over $J$ is positive. The distance
to the closed span is therefore positive.

**⟨1⟩4.** This failure produces the claimed positive counterexamples.

**Proof.** Let $r$ be the nonzero residual from projection onto the
closed span in ⟨1⟩3. It is orthogonal to the constant, so its positive
and negative parts have equal strictly positive integrals against
$x^2 dx$. Normalize each to get a probability density relative to
$x^2 dx$. The resulting measures have identical moments on $J$
but differ at $h$, since $\langle x^h,r\rangle=\|r\|^2>0$.
Cauchy–Schwarz bounds the transform integrals by the $L^2(x^2 dx)$
norms of these densities times that of $x^{w-1}$, finite locally for
$\operatorname{Re}w>-1/2$. Holomorphy follows by the same estimate
on smaller closed strips with logarithmic factors. Thus nonuniqueness
holds in both classes 2 and 3. The continuous measures in this argument
need not be spectral measures of density operators.

**⟨1⟩5.** The finite-matrix sums $f_N$ converge locally uniformly
on $\operatorname{Re}w>1$ to the sum of the P2-R list. Uniformity
up to the boundary on compact subsets of $\operatorname{Re}w\ge1$
holds exactly when its mass deficit $\delta$ is zero.

**Proof.** Off the boundary, $p_{j,N}\le1/j$ supplies a locally
summable majorant. At $\delta=0$, P2-R gives $\ell^1$ convergence
so the sums of the tails are uniformly small on the closed half-plane.
Each fixed entry converges uniformly on compact sets there, including
limits at zero entries by the modulus bound. If $\delta>0$ then
$f_N(1)=1$ while $f(1)=1-\delta$. Interior derivative convergence
follows by Cauchy's formula.

**⟨1⟩6.** A bound $\sup_N\sum_j p_{j,N}^t<\infty$ at $0<t<1$
extends local uniform convergence with derivatives to
$\operatorname{Re}w>t$.

**Proof.** On $\operatorname{Re}w\ge t+\epsilon$ the tail beyond
$K$ is at most $(K+1)^{-\epsilon}\sup_N\sum_jp_{j,N}^t$ by ordering.
This proves convergence by finite truncation, and Cauchy's formula
handles derivatives. In particular at the thermal limit,
$-f_N'(1)\to-f'(1)$ is entropy convergence. For convergence throughout
$\operatorname{Re}w>0$ the displayed bound for **each** $0<t<1$
is sufficient and necessary by evaluation on that real interval.

**⟨1⟩7.** At a thermal limit the exact additional condition for
entropy convergence is
$$
 \lim_{K\to\infty}\limsup_{N\to\infty}
       \sum_{j>K}-p_{j,N}\log p_{j,N}=0,\qquad 0\log0=0 .
$$

**Proof.** The limit entropy is finite by a smaller thermal time.
Each initial segment converges by continuity. Subtraction gives
necessity, and splitting at $K$ gives sufficiency. With a single
entry $1-1/\log N$ and $N$ entries $1/(N\log N)$ for $N\ge3$,
all fixed positive integer power sums tend to one. The entropy tends
to one nat while the limiting list has zero entropy. For every fixed
$0<t<1$ the small entries contribute $N^{1-t}/(\log N)^t$ to
$f_N(t)$. This is the matrix mechanism in the
[dated note, p. 5](../../2026-12-29/universality.pdf#page=5).

**⟨1⟩QED.** Steps ⟨1⟩1–4 establish the sharp uniqueness distinctions.
Steps ⟨1⟩5–7 give the separate limit and entropy conclusions.
No assumption of analytic dependence of a microscopic permutation
on a nonintegral number of copies is involved.
