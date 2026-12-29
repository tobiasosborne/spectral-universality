# P8-ORBIT · How many noisy closed contractions determine a joint tensor orbit?

[Register](../../dag.md#p8-orbit) · [Interface](INTERFACE.md)

**Inputs.** Take a finite nonempty family of $V$ labelled tensors
as in [P4-diagrams](../../glossary.md#p4-diagrams), with at most
$l$ ordered ports per tensor. The colour dimensions $d_a$ are
positive integers, $d=\max(1,\max_a d_a)$ with $d=1$ for no colours.
Include the reflected tensors by complex conjugation and reversal
of signs. The original, unreflected entries form
$X\in W=\mathbb C^N$, $N=\sum_v\prod_{i\text{ at }v}d_{a(i)}$.
Use norm $\|X\|^2=\sum_v\|X_v\|_{\rm HS}^2\le1$ and the single
graded basis group $K=\prod_a U(d_a)$ acting by its defining or
dual representations at each port. For a known bound $B>0$ in
place of one divide the tensors by $B$, a degree-$j$ value by
$B^j$ and the target error by $B$. Each measured number is a
complete contraction of labelled vertices and their reflected copies
with all ports paired, including self-edges. Disconnected diagrams
are allowed. A degree counts all vertex occurrences, never bare
wire loops. Assume a true tensor family, or the hypotheses yielding
one in [P4-ORBIT](../phase-04/orbit.md). A noisy finite table alone
need not be realizable.

**Output.** For $0<e\le1$ put
$$
 n=2N,\quad q=n+1,\quad m=\lceil128/e\rceil,\quad
 J=2q(m-1),\quad
 L=(20N)^{mq}d^{lJ/4},\quad
 \sigma=\frac{4^{-q}(1+2m)^{-n}}{2L}.                        \tag{1}
$$
If two unit-ball families differ by $<\sigma$ in each contraction
through degree $J$, then
$$
 \operatorname{dist}_K(X,Y)=\min_{k\in K}\|kX-Y\|<e .
$$
There is a finite rational reconstruction to that accuracy from
errors $\le\sigma/4$ per complex number with exact rational centres.
One may reduce $\sigma$ by replacing $lJ/4$ in the denominator
by its ceiling. Step 6 gives costs. These conservative bounds are
uniform over stabilizers, vanishing entries and coincident singular
values. They require a single basis action across all vertices.

**⟨1⟩1.** If $\rho$ is a unitary representation of a finite group
$G$ on dimension $D$ and $A$ belongs to the linear span of the
$\rho(g)$, there is a presentation
$$
 A=\sum_g a_g\rho(g),\qquad \sum_g |a_g|\le\sqrt D\,\|A\|_{\rm HS}.
                                                               \tag{2}
$$

**Proof.** Split orthogonally into inequivalent irreducibles $\rho_i$
of dimensions $h_i$ repeated $b_i$ times, using invariant orthogonal
complements. On each family $A$ acts as $A_i$ repeated $b_i$ times.
Take
$$
 a_g=|G|^{-1}\sum_i h_i\operatorname{Tr}(\rho_i(g)^*A_i).
$$
Averaging $\rho_i(g)M\rho_j(g)^*$ gives an intertwiner, zero for
inequivalent irreducibles and the scalar $\operatorname{Tr}(M)/h_i$
times identity within one. This follows by invariant kernels and
images and by taking an eigenvalue of any commuting endomorphism.
Apply the averaging formula to matrix units. It gives the claimed
presentation and $|G|\sum_g|a_g|^2=\sum_i h_i\|A_i\|_{\rm HS}^2$.
Use $h_i\le D b_i$ and Cauchy–Schwarz. The estimate does not invert
a singular Gram matrix of permutations.

**⟨1⟩2.** The Haar average over $K$ of a degree-$j$ coordinate
monomial in entries and their conjugates is a linear combination
of degree-$j$ contractions with coefficient absolute sum at most
$d^{lj/4}$.

**Proof.** Regard the selected coordinates as a unit coordinate
functional on the tensor product of the $j$ vertex spaces,
using reflected spaces for conjugates. Haar averaging projects
orthogonally onto invariant functionals. An imbalance of port
signs in any colour gives zero by its scalar phase. Otherwise
reorder into an endomorphism space on
$\bigotimes_a(\mathbb C^{d_a})^{\otimes k_a}$, where $k_a$
counts positive ports of colour $a$. The reordering identifies
the functional norm with Hilbert–Schmidt norm. By
[P4-ORBIT step 2](../phase-04/orbit.md) or
[P4-SW, Theorem 2.1 and Proposition 2.2](../../glossary.md#p4-sw)
the invariant space is the span of place permutations, the image of
$G=\prod_a\mathfrak S_{k_a}$. The projection has norm at most one.
Use (2) with $D=\prod_a d_a^{k_a}\le d^{lj/2}$. Undoing the
reordering gives exactly the wire pairings. Repeated vertices can
be evaluated at the same tensor after this multilinear calculation.

**⟨1⟩3.** For $0\le t\le2$ use the nonnegative polynomial in
$t^2$ of degree $m-1$
$$
 F_m(t)=\frac{1-T_m(1-t^2/2)}{m^2(t^2/2)},\qquad F_m(0)=1,
$$
where $T_m(\cos\phi)=\cos(m\phi)$. Then
$$
 F_m(t)\le\min(1,4/(m^2t^2)),\qquad
 F_m(t)\ge1/4\quad(0\le t\le1/m).
$$
For each fixed $Y$ in the ball the invariant polynomial
$$
 P_Y(X)=\int_K F_m(\|X-kY\|)^q\,dk                          \tag{3}
$$
is a linear combination of contractions through degree $J$
with coefficient absolute sum at most $L$.

**Proof.** Take $\phi=2\arcsin(t/2)$. The ratio is
$(\sin(m\phi/2)/(m\sin(\phi/2)))^2$. The upper bounds follow
from the geometric sum and $|\sin|\le1$. For $t\le1/m$,
$m\phi/2\le\pi/4$, so $\sin x\ge 2x/\pi$ there gives the lower
bound. The numerator polynomial in $u=t^2/2$ vanishes at zero.
In coefficient absolute sum, $\|T_m(1-u)\|_1\le 5^m$ by
$T_{j+1}=2x T_j-T_{j-1}$. Removing the zero constant and dividing
by $m^2u$ bounds the coefficient sum of $F_m$ in $u$ by $10^m$.
By unitary invariance (3) also averages $F_m(\|kX-Y\|)^q$.
Before averaging, substitute $u=\|X-Y\|^2/2$, of coefficient
sum $\le(N+2\sqrt N+1)/2\le2N$ in formal entries and conjugates
of $X$. Submultiplicativity and step 2 give (1).

**⟨1⟩4.** Let $\mu$ be the invariant probability on the orbit of
$Y$, and $b=\mu(\overline B(Y,1/m))$. Then
$$
 b\ge(1+2m)^{-n},\qquad
 \mu(\overline B(X,R))\le(1+2mR)^n b\quad(R\ge0).
$$

**Proof.** A maximal subset of the orbit inside the latter ball
with mutual distances $>1/m$ has at most $(1+2mR)^n$ points by
packing disjoint radius-$1/(2m)$ Euclidean balls. It covers that
part of the orbit by closed radius-$1/m$ balls. Each has mass $b$
by transitivity. For the first bound use $X=0$, $R=1$.

**⟨1⟩5.** If $\operatorname{dist}_K(X,Y)\ge e$ then
$P_Y(Y)-P_Y(X)\ge 4^{-q}b/2$.

**Proof.** The first term is at least $4^{-q}b$. Split the orbit
about $X$ into shells with distances in $[2^j e,2^{j+1}e)$ for
$j\ge0$. By steps 3–4 and $me\ge128$,
$$
 P_Y(X)
 \le b\sum_{j\ge0}(5\cdot 2^j me)^n
                    \left(\frac{4}{(2^j me)^2}\right)^q
 \le 2 b\,5^n 4^q(me)^{n-2q}.
$$
Relative to $4^{-q}b$ this is at most
$32(80/128)^n/128^2<1/2$. Step 3 now implies a difference
of at least $\sigma$ in one of the contractions. This proves
separation.

**⟨1⟩6.** A direct search uses at most
$$
 Q=\sum_{j=1}^J (2V)^j(lj)!                                 \tag{4}
$$
queries and $(2H+1)^n$ candidate points for
$H=\lceil 4\sqrt n\,J d^{lJ/4}/\sigma\rceil$, or larger integer.

**Proof.** Choose ordered labelled or reflected vertices, then
a bijection of equal-colour opposite ports. This gives (4) even
with overcounting. A contraction of degree $j$ has Lipschitz
constant at most $j d^{lj/4}$ on the unit ball. As a functional
on an unsymmetrized tensor product its norm is the square root
of the number of wire index choices, at most $d^{lj/4}$.
Telescope the tensor product. Round each real coordinate of $X$
toward zero on the grid $H^{-1}\mathbb Z$ so the point stays
inside the unit ball. Its distance is at most $\sqrt n/H$.
Thus some grid point has all residuals against the observations
at most $\sigma/2$. Take any such point. Its contraction differences
from $X$ are at most $3\sigma/4$ and step 5 applies.

Use exact rational comparisons of squared complex residuals
with rational conservative tolerances. One may increase $H$ to
use $n$ and $d^{\lceil lJ/4\rceil}$ in place of irrational bounds.
Per point, direct summation takes
$O(n+Q(1+J)(1+l)d^{\lceil lJ/2\rceil})$ arithmetic operations
after enumerating the matchings. The products have common denominator
$H^j$, and their sums have bit lengths
$O(J(\log(2H)+l\log(2d)))$ before comparing to the input rationals.
Include the measurement and tolerance bit lengths for these comparisons.
The search need only retain one candidate at a time.

**⟨1⟩QED.** The representation bound in steps 1–2 and the localized
polynomial in steps 3–5 imply the stated noisy orbit theorem. Step 6
makes reconstruction finite. It gives an approximate representative
of the common orbit, without claiming that the rounded entries obey
exact sewing relations. The degree bound is a sufficient one. Its
dependence on accuracy can be removed for fixed signatures by a
different argument.
