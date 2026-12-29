# P8-SEW · How can noisy closed surfaces isolate specified joint grades on many seams?

[Register](../../dag.md#p8-sew) · [Interface](INTERFACE.md)

**Inputs.** In a [P4-representation](../../glossary.md#p4-representation)
with [P4-radial](../../glossary.md#p4-radial) and ordinary
[circle](../../glossary.md#circle) convention, take a fixed closed
matching $\Gamma$ with $\ell\ge1$ oriented edges. Allow repeated
vertices, adjoints, disconnected diagrams and self-edges. Suppress
bare loops or handle their specified finite grades by the known
dimensions. The tensor at a vertex is a Hilbert–Schmidt map. Use
a known $B\ge\prod_v\|T_v\|_{\rm HS}$, for instance from upper
bounds on the reflected doubles by [P4-SEW](../phase-04/sewing.md)
step 2. Use the action of cylinders in
[P4-CIRCLE](../phase-04/circle.md) (7). No point insertions on
the measured closed surfaces are needed.

Alternatively start directly with the following scalar moment model.
Index a common orthonormal basis by $j$ with weights $p_j>0$,
$\sum p_j=1$, and integral spins $s(j)$. In the physical case
$p_j=e^{-2\pi(\Delta_j-c/12)}/Z(i)$. An index tuple $\mathbf j$
chooses a state independently on each edge. Its coefficient
$A_{\mathbf j}$ is the product of the indicated vertex entries,
or any complex array with $|A_{\mathbf j}|\le B$. The desired sum
restricts every edge to a specified weight and spin. Assume all
spins at each specified weight lie in $[-S_0,S_0]$.

* **Localization.** For edge $e$ give a rational centre
  $c_e\in(0,1]$ within $\rho/4$ of the target weight, with all
  other distinct weights at distance $\ge3\rho$ from $c_e$.
  Take $0<2\rho<\min_e c_e$ and $0<a\le\min_e(c_e-2\rho)$.
  These coarse windows and signed counts may come from
  [P8-CIRCLE](circle.md). No accuracy in the centres beyond these
  fixed margins will enter.
* **Data.** Choose integer $d>2S_0$, total order $M\ge\ell$ and
  supply a [spectral box](../../glossary.md#p8-box) through $M$.
  For every positive integer tuple $\mathbf k$ with
  $|\mathbf k|=\sum_e k_e\le M$, supply the normalized complex
  numbers at all twists $b_e=0,\ldots,d-1$
  $$
    Y_{\mathbf k,\mathbf b}=\sum_{\mathbf j}A_{\mathbf j}
        \prod_e p_{j_e}^{k_e} e^{2\pi i b_e s(j_e)/d}.           \tag{1}
  $$
  These are obtained by inserting cylinders of length $2\pi k_e$
  with the indicated twists, and multiplying the closed scalar by
  $R_*^{|\mathbf k|}$ for $R_*=1/Z(i)$. Denote the absolute
  error after the Fourier projection in step 1 by $\delta_{\mathbf k}$.
  All errors are simultaneous. The physical supply of these smooth
  scalar estimates has to be justified separately.

**Output.** With
$$
 R=1/a,\quad K=\lceil2/a\rceil,\quad
 \mu=e^{-2/a}(\rho/8)^K,\quad
 S=\sum_{k\le M}\epsilon_k R^k/k,\quad C=B R^\ell e^{\ell R},
$$
let $D_*$ bound the P8-COUNT (2) determinant error at $R$.
Set
$$
 \begin{aligned}
 T_Q &= C\,\frac{(\ell R)^{M-\ell+1}}{(M-\ell+1)!},\\
 E_Q &= T_Q+C(e^{\ell S}-1)
         +e^{\ell(R+S)}\sum_{\mathbf k}\delta_{\mathbf k}R^{|\mathbf k|},\\
 E_H &= (2/\mu)^\ell E_Q+
       C\mu^{-\ell}\left[(1-D_*/\mu)^{-\ell}-1\right].
 \end{aligned}                                                \tag{2}
$$
When $D_*<\mu/2$, the algorithm below with any integer $J\ge1$
recovers the specified **contracted entry of the graded diagram**
with absolute error at most
$$
 (\rho R)^\ell E_H+
 B(8R)^\ell\left[\left(1+\frac{2}{2^J-1}\right)^\ell-1\right].  \tag{3}
$$
It uses $d^\ell\binom M\ell$ smooth values and one common spectral
box. The total additional cylinder length per value is $\le2\pi M$.
Equations (2)–(3) separate spectral, amplitude, series and quadrature
errors. Step 6 gives sharper tails and resources. No positive sign
is assumed on the diagram values.

**⟨1⟩1.** In the geometric setting (1) holds, and projecting to
residues $s_e^{\rm tar}\bmod d$ gives
$$
 Y_{\mathbf k}=\sum_{\mathbf j}' A_{\mathbf j}\prod_e p_{j_e}^{k_e}.
$$
The prime restricts the spin on each edge to the specified residue.

**Proof.** In a graded orthonormal basis the cylinder is diagonal.
Each entry of a vertex has modulus bounded by its Hilbert–Schmidt
norm. The absolute series in (1) is bounded by
$B\prod_e\sum_j p_j^{k_e}\le B$, including on self-edges.
Use the Fourier average with coefficients
$d^{-\ell}\exp(-2\pi i\sum_e b_e s_e^{\rm tar}/d)$.
It has coefficient absolute sum one. High grades may alias and
are retained until step 4. For raw smooth amplitudes with errors
$\delta_{\rm cl}$ and $R_*\ge u>0$ estimated to error $\delta_*$
at a positive centre $\widehat R_*$, one valid normalized radius is
$$
 |\widehat R_*|^{|\mathbf k|}\delta_{\rm cl}
       +B[(1+\delta_*/u)^{|\mathbf k|}-1].
$$
Subtract first at fixed estimated scale. Take an upper bound over
twists, adding projection arithmetic error, for $\delta_{\mathbf k}$.

**⟨1⟩2.** Define the sign-adjusted determinant and generating functions
$$
 D(z)=\prod_j(1-p_jz),\qquad
 H(\mathbf z)=\sum_{\mathbf k\ge\mathbf1}
       Y_{\mathbf k}\mathbf z^{\mathbf k},\qquad
 Q(\mathbf z)=H(\mathbf z)\prod_e D(z_e).
$$
Here $D(z)$ uses the negative of the argument of
[P8-COUNT](count.md). The function $Q$ is entire, with no terms
having a zero coordinate exponent. Its coefficient norm at common
radius $R$ is at most $C$ and the total-degree tail above $M$ is
bounded by $T_Q$ in (2).

**Proof.** On the unit polydisc expand the geometric series and
cancel the selected factor **once per edge**, including when
several states have the same weight. Thus
$$
 Q(\mathbf z)=\sum_{\mathbf j}' A_{\mathbf j}
  \prod_e\left[p_{j_e} z_e\prod_{i\ne j_e}(1-p_i z_e)\right].
$$
For positive exponent tuple $\mathbf n$ the absolute coefficient
is bounded by $B\prod_e 1/(n_e-1)!$ since $\sum p_j=1$.
This also gives normal convergence on all compact sets and the
coefficient norm bound by summing. The total degree $\ell+t$
contributes at most $B R^\ell(\ell R)^t/t!$ by the multinomial
theorem. Sum the remaining tail as in P8-COUNT step 1.

**⟨1⟩3.** Compute $\widehat D$ by P8-COUNT (1) with alternating
signs in $z$. Compute $\widehat Q$ by multiplying the observed
projected series by $\prod_e\widehat D(z_e)$ and retaining total
degree $\le M$. Then $|\widehat Q-Q|\le E_Q$ on the radius-$R$
polydisc. On the product of annuli
$\rho/2\le |x_e-c_e|\le2\rho$, with $\mathbf z=\mathbf x^{-1}$
coordinatewise, the quotient
$\widehat H=\widehat Q/\prod_e\widehat D(z_e)$ differs from $H$
by at most $E_H$.

**Proof.** Through total degree $M$ the product of estimated
determinants is the exact product times the exponential of
$-\sum_{e,k\le M}(y_k-s_k)z_e^k/k$. On the exact observations
the determinant error therefore multiplies the **entire** numerator
in step 2. Weighted absolute coefficient sums cost
$C(e^{\ell S}-1)$ for this part. The product multiplying the
observation errors costs at most $e^{\ell(R+S)}$ through degree
$M$ by the same formal identity. Add the true tail. This argument
avoids charging the amplification $R^M$ twice.

On the annuli each $|x_e|\ge a$ and $|x_e|\le2$, and each weight
is at distance $\ge\rho/4$. As in [P8-SEP](separated.md) step 2,
$|D(1/x_e)|\ge\mu$. The estimated factors are within $D_*$.
Divide the numerator error by the estimated product and use
$|D/\widehat D-1|\le (D_*/\mu)/(1-D_*/\mu)$ for the remaining
product error. This gives (2).

**⟨1⟩4.** Evaluate on $x_e=c_e+\rho u_e$, $u_e^J=1$, and take
the uniform average of
$$
 \widehat H(\mathbf x^{-1})\prod_e \rho u_e/x_e.                \tag{4}
$$
This has the claimed error (3).

**Proof.** The exact average over continuous unit circles extracts
$\prod_e dx_e/(2\pi i x_e)$ against $H(\mathbf x^{-1})$. The
meromorphic continuation there is the series of
$A_{\mathbf j}\prod_e p_{j_e}/(x_e-p_{j_e})$ over the primed
indices, absolutely convergent on the annuli by step 1 and the
distance bound. Each contour picks out the weight inside with
residue one in its scalar factor including $1/x_e$.
The residue restriction modulo $d$ is exact at these weights
because $d>2S_0$. Thus the remaining sum is exactly the target
joint-grade contraction.

The exact integrand in (4) has modulus at most $B(8R)^\ell$
on $1/2\le|u_e|\le2$. Indeed each denominator has modulus at
least $\rho/4$ and $|\rho u_e/x_e|\le2\rho R$. By Cauchy's
formula its Laurent coefficient at $\mathbf m\in\mathbb Z^\ell$
has modulus at most $B(8R)^\ell 2^{-\sum_e |m_e|}$.
The finite average retains multiples of $J$ in each coordinate.
Sum that geometric majorant excluding zero. Step 3 on the unit
circles supplies the other term of (3).

**⟨1⟩5.** The quadrature after forming rational complex intervals
can be carried out without numerical complex roots of unity.

**Proof.** For rational complex centres of the projected data
and rational $c_e,\rho$, write $\widehat Q=\sum_{\mathbf n}
\widehat q_{\mathbf n}\mathbf z^{\mathbf n}$.
Precompute the constant coefficient modulo $u^J-1$ of
$$
 \frac{\rho u\,x^{M-n}}{x P(x)},\qquad
 x=c_e+\rho u,\quad P(x)=x^M\widehat D(1/x),
 \qquad 1\le n\le M
$$
for each edge. The denominator is invertible there by step 3.
Multiply one coefficient per edge for each $\mathbf n$, then
sum with $\widehat q_{\mathbf n}$. The reduction identity in
P8-SEP step 4 gives exactly (4). With
$P_M=\binom M\ell$ positive tuples, coefficient multiplication
truncated successively per edge needs $O(\ell M P_M)$ operations.
There are at most $\ell M$ cyclic systems of order $J$, each
solvable by $O(J^3)$ operations after forming the polynomial
reductions, for example in $O(M^2+J^2)$ further operations each.
Fourier projection before this step takes $O(\ell d^\ell P_M)$
complex arithmetic operations for one grade tuple with precomputed
phases. Include the outward error of that projection in step 1.

**⟨1⟩6.** An earlier heat bound $\sum_j p_j^\sigma\le H_\sigma$
for $0<\sigma\le1$ permits
$$
 T_Q\le B R^\ell\sum_{t>M-\ell} R^t
                   \left(\frac{(\ell H_\sigma)^t}{t!}\right)^{1/\sigma}.
                                                               \tag{5}
$$
For a fixed diagram, windows, norms and spin bound, accuracy
$\xi\downarrow0$ with $L=\log(1/\xi)$ can be achieved with
$J=O(1+L)$ and
$$
 M=(1+o(1))L/\log L
$$
from trace alone. Under (1) of P8-CIRCLE one can take
$M=(4A_0+o(1))L/(\log L)^2$ for the same $A_0>0$.
In both cases common additive radii on the normalized inputs
in (1) and the spectral box can be taken with
$\log(1/\epsilon)=L+M\log R+O(\log M)$.

**Proof.** Use the earlier heat majorant of P8-COUNT step 1 in
each factor of step 2. After summing at total degree $\ell+t$,
bound the sum of $1/\sigma$ powers by the $1/\sigma$ power of
their sum and apply the multinomial theorem. This gives (5).
For trace alone the log tail is at most $-M\log M+O(M)$ for
fixed parameters. For (1) of P8-CIRCLE choose
$\sigma=2A_0/\log(M-\ell+1)$ for large $M$. The first tail term
has log bounded above by
$-M(\log M)^2/(4A_0)+O(M\log M)$. Subsequent ratios are bounded
by $R(\ell H_\sigma/(M-\ell+2))^{1/\sigma}=o(1)$.
The determinant tails obey the same respective upper estimates.
Choose the order with slack as in P8-CIRCLE step 6 or
[P8-LOW](lower.md) step 2 at $r=1$, making both tails $o(\xi)$.
There are at most $M^\ell$ tuples. Common errors equal to a
small fixed multiple of $\xi R^{-M} M^{-\ell-1}$ now suffice in
(2)–(3). Choose $J$ by the geometric error in (3).
The number of tuples follows by summing positive compositions.

**⟨1⟩QED.** Steps 1–4 prove the certificate, step 5 gives the
finite arithmetic, and step 6 gives resources at fixed data.
When a diagram has no edges its scalar is already the requested
value. Without positive trace input or an alternative bound on
the infinite sums, the cancellation estimates need not apply.
The order $M$ charges cylinder lengths, not a Belyi degree.
Geometric approximation, normalization and shot costs enter before
(1). The sign, phases and possible zero values of the projected
coefficients require no nonvanishing hypothesis.
