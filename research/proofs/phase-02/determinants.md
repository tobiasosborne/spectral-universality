# P2-D · Can determinant zeros recover the twist and absolute scale?

**Inputs.** The first part uses the fixed-order positive matrix data of
[P2-R](rectangles.md), with ordered limit $p_j$ and deficit $\delta$,
in the [pole](../../glossary.md#pole) convention. The second part
is independent. Take any [P2-trace](../../glossary.md#p2-trace) and,
for an integer $d>1$, assume the exact complex data
$$
 M_{d,k}=\frac{Z(k/d+ik)}{Z_\square^{d^2 k}},
 \qquad k=1,2,\ldots .
 \tag{1}
$$
In the ordinary case use [P3-TORUS](../phase-03/torus.md) at periods
$(d,k+idk)$, with $4d^2 k$ copies. A fixed-word limit matching (1)
is an input. For $\lambda\ne0$ or nonintegral spins require the
**lifted** twists $k/d$ in one frame, including all full turns.
The word alone need not supply this. The only imported results are
P2-R and P3-TORUS. The determinant conventions agree with
[P5-FRED](../../glossary.md#p5-fred), (3.1)–(3.4).

**Output.** Even on sparse positive data the matrix determinants and
logarithmic derivatives converge locally uniformly, the latter off
the limiting zeros, with limits
$$
 e^{\delta z}\prod_{p_j>0}(1+z p_j),\qquad
 \delta+\sum_{p_j>0}\frac{p_j}{1+zp_j}.
 \tag{2}
$$
For (1), a single $d>1$ gives $Z_\square,\kappa$, the full total
spectrum, $\lambda\bmod d$ and the counts in each spin class modulo
$d$ at every dimension. These are exact invariants for that data
set. In particular all signed spins through $\Delta\le E$ are
resolved if $d>2E$. Any unbounded family of $d$ gives the full
oriented spectrum and both shifts. Neither a scalar modular turn
nor a separate measurement of $Z_\square$ is required.

**⟨1⟩1.** The positive determinants have the limit (2) even with
nonzero deficit.

**Proof.** Fix $|z|\le R$ and split after $J>2R$ ordered entries.
For $j>J$ use $p_{j,N}\le1/j$ and the logarithm zero at $z=0$.
The sum of logarithms on that tail differs from
$z(1-\sum_{j\le J}p_{j,N})$ by at most
$2 R^2\sum_{j>J}p_{j,N}^2\le2R^2/(J+1)$. The same bound holds
for the limiting product with its extra exponent $\delta z$,
since $\delta+\sum_jp_j=1$. The first $J$ factors converge by
P2-R. Their products and the exponentials involved are uniformly
bounded on the disc by the trace estimate and the displayed error.
Letting $J\to\infty$ proves the first limit. The convergent product
is nonzero away from its listed zeros by the tail logarithms.
Cauchy's formula and division on compact sets avoiding zeros prove
the second limit. The deficit in particular is a zero-free factor
which cannot be read from zero locations alone without trace
normalization.

**⟨1⟩2.** The data (1) are power sums of a diagonal trace-class
operator with **complex** eigenvalues.

**Proof.** On each joint block define the scalar
$$
 b_{\alpha,s}=Z_\square^{-d^2}
       e^{-2\pi(\Delta_\alpha-\kappa)}
       e^{2\pi i(s-\lambda)/d}.
 \tag{3}
$$
Direct substitution gives $\sum_{\alpha,s}g_{\alpha,s} b_{\alpha,s}^k
=M_{d,k}$ and
$$
 A_d:=\sum_{\alpha,s}g_{\alpha,s}|b_{\alpha,s}|
       =Z_\square^{1-d^2}<\infty .
 \tag{4}
$$
No finite-dimensional positive-operator identity for the skew words
was used.

**⟨1⟩3.** All eigenvalues in (3), counted with repetitions and
without a priori grouping, are recovered from the germ
$$
 D_d(z)=\exp\left(\sum_{k\ge1}
       \frac{(-1)^{k-1}M_{d,k}}{k}z^k\right).
$$

**Proof.** For $|z| A_d<1$ absolute convergence identifies the germ
with $\prod_{\alpha,s}(1+z b_{\alpha,s})^{g_{\alpha,s}}$ by the scalar
logarithm series. The product extends to the plane by (4), with
$|D_d(z)|\le e^{A_d |z|}$. Absolute convergence of logarithms of
the tail away from its factors' zeros shows that the only zeros are
at $-1/b_{\alpha,s}$ of order equal to the combined multiplicity of
all identical $b_{\alpha,s}$. They are equivalently simple poles of
$D'_d/D_d$ with those integer residues. Thus $b$ is recovered with
the **minus** reciprocal sign, including its phase.

**⟨1⟩4.** There is an iterated polynomial procedure for this
continuation, requiring no normal-family bound on skew lattice data.

**Proof.** For a fixed truncation $K$ take the degree-$K$ Taylor
polynomial of the exponential in ⟨1⟩3, using only $k\le K$. Its
coefficients are polynomials in those $K$ data. Hence fixed-word
limits as $N\to\infty$ give the true polynomial uniformly on compact
sets first. Its degree-$l$ coefficient has absolute value at most
$A_d^l/l!$ by expanding the product. The error on $|z|\le R$ is at
most $\sum_{l>K}(R A_d)^l/l!$, tending to zero as $K\to\infty$.
For any disc with zero-free boundary, Rouché's theorem gives the
correct count inside for all sufficiently large $K$, then for all
sufficiently large $N$ depending on $K$ in the fixed polynomial.
Equivalently one can take the exact order limits first. Derivatives
converge on compacta in the same iterated sense by Cauchy's formula.
No simultaneous $K,N$ rate is inferred. When $\kappa\ge0$, (4) gives
$A_d\le1$ because at least one vacuum is present.

**⟨1⟩5.** The zero list gives the absolute calibration for a single
$d>1$.

**Proof.** Sum the reciprocal moduli of the zeros with their orders.
By (3)–(4) this is $A_d$. Thus
$$
 Z_\square=A_d^{-1/(d^2-1)},\qquad
 \kappa=\frac{\log b_*+d^2\log Z_\square}{2\pi},
 \quad b_*=\max |b|.
 \tag{5}
$$
The largest modulus comes from the vacuum at dimension zero. The
dimension attached to any entry is $\log(b_*/|b|)/(2\pi)$.
Summing its multiplicities on a common radius gives the total count.
An infinite sum of exact spectral values is meant in (5), without
an automatic tail error bound for a finite set of zeros.

**⟨1⟩6.** The phases contain exactly the claimed residue data.

**Proof.** At maximal modulus all phases equal
$\xi_*=e^{-2\pi i\lambda/d}$. Each phase after division by $\xi_*$
is $e^{2\pi i s/d}$. This determines the class in $\mathbb R/d\mathbb Z$
with the combined multiplicity, and the vacuum phase gives the
corresponding class of $\lambda$. Conversely these classes and the
absolute data reconstruct (3) and hence (1). When $d>2E$ take the
unique representative in $[-E,E]$ for any spin through the cutoff,
since $|s|\le\Delta$. An unbounded set of $d$ covers every finite
cutoff and separates any two distinct real values of $\lambda$.
Explicitly $-d\operatorname{Arg}(\xi_*)/(2\pi)$ equals $\lambda$
eventually, using the principal argument.

**⟨1⟩QED.** Step ⟨1⟩1 gives the positive determinant extension.
Steps ⟨1⟩2–6 give an independent complex determinant inverse including
the scale, a continuation procedure and an exact description of
collisions at fixed denominator.

## Scope

The use of $k$ in both twist and height in (1) is essential for the
power sums. A constant nonzero twist would weight each trace once,
rather than at its $k$-th power. That situation calls for angular
coefficients, as in [the rational twist test](angles.md).
The poles of (2) describe the positive operator. Those of
$D'_d/D_d$ can leave the real axis.
