# P2-Q · Can two twists per height certify all low signed spins?

**Inputs.** An integral-spin [P2-trace](../../glossary.md#p2-trace)
with $\lambda=0$ and known absolute spin convention. Fix $E\ge0$.
Assume the following simultaneous enclosures are valid.

* **Spectrum.** There are exactly $r$ distinct dimensions through $E$,
  with totals $g_i$ and centres $D_i\in[0,E]$ all distinct,
  $|\Delta_i-D_i|\le\rho_i$, $1\le i\le r$. All other dimensions
  are at least $E_+>E$. Include the vacuum. These are inputs from a
  total-spectrum certificate, including a decision on distinct levels.
* **Heat.** For some $t>0$ supply
  $B(t)=\sum_\alpha g_\alpha e^{-2\pi t\Delta_\alpha}\le H_t$.
  One may take $t=1$, $H_1=1/v$ given a vacuum weight lower bound $v>0$.
* **Angles.** Set $S=\lfloor E\rfloor$. For $S=0$ every spin is zero.
  Otherwise choose an odd prime $d>2S$, an integer $T\ge t$, and use
  $y_k=T+k$ for $0\le k<r$. Put $m_k=d^2 y_k$. At this index take
  [P3-periods](../../glossary.md#p3-periods) with $a=d y_k$ and
  $b=0,1$. Use either complex values $L(w)=w$, $C=1$, or
  $L(w)=\operatorname{Re}w+\operatorname{Im}w$, $C=\sqrt2$.
  The supplied real or complex numbers $\widehat X_k$ have errors
  at most $\epsilon_k$ against
  $$
   X_k=L\left(\frac{Z(1/d+i y_k)}{Z(i y_k)}\right).
   \tag{1}
  $$
  This can use two limits of [P2-sample](../../glossary.md#p2-sample)
  with the **same index**. Finite errors must include all microscopic
  and statistical errors. Step ⟨1⟩1 also permits a direct ratio.

Imports are [P2-A](angles.md), [P2-R](rectangles.md) for the vacuum
weight convention, and [P3-TORUS](../phase-03/torus.md) for the
geometry. No uniformity over unbounded orders is assumed.

**Output.** Define $q_i=e^{-2\pi D_i}$, $l_i=\max(0,D_i-\rho_i)$ and
$$
 \begin{aligned}
 \widehat B_k&=\sum_i g_i q_i^{y_k},\\
 U_k&=\sum_i g_i\,2\pi y_k\rho_i e^{-2\pi y_k l_i}
       + H_t e^{-2\pi(y_k-t)E_+},\\
 P_i(q)&=\prod_{j\ne i}\frac{q-q_j}{q_i-q_j}
       =\sum_{k=0}^{r-1}p_{ik} q^k,\\
 R_i&=q_i^{-T}\sum_{k=0}^{r-1}|p_{ik}|
                 (\widehat B_k\epsilon_k+2 C U_k).
 \end{aligned}
 \tag{2}
$$
In the complex case use $\sigma_i=(2g_i)^{-(d-3)/2}$ and in the
mixed real case $\sigma_i=\tfrac12(4\sqrt2\,g_i)^{-(d-2)}$.
If $2R_i<\sigma_i$, every signed multiplicity at level $i$ is uniquely
determined. A nearest-candidate rule is given in ⟨1⟩4. There are at most
$2r$ torus words beyond the total-spectrum inputs, with at most
$4d^2(T+r-1)$ copies in any one. Absolute $Z_\square$ and the vacuum
energy are unnecessary. These error bounds can succeed for every fixed
separated finite list if the spectral and readout enclosures can be made
sufficiently tight.

**⟨1⟩1.** The matched pair cancels common factors, and additive
tolerances transfer to (1).

**Proof.** By P3-TORUS ⟨1⟩4,6 the two periods give the claimed words
and moduli. In P2-sample the factors $Z_\square^{-m_k}$ and
$e^{2\pi y_k\kappa}$ are common. The unshifted numerator has modulus
at most $B(y_k)$, so $|X_k|\le C$. Suppose real $b>0$ and scalar
$a$ in the projected channel have $a/b=X_k$, as for the two
normalized samples after projection of the numerator. For estimates
with $|\hat a-a|\le e_a$ and $|\hat b-b|\le e_b$ use
$$
 \left|\hat a/\hat b-X_k\right|\le (e_a+C e_b)/|\hat b|
 \quad\text{if } \hat b\ne0 .
$$
One can take a real part for the reference. The same calculation works
for a direct pair of raw amplitudes sharing a common **positive**
scale with calibrated error bounds around the ideal pair. An unknown
common phase instead requires complex division before projection,
with cost $C(e_a+e_b)/|\hat b|$ for complex input errors. There is no
relative-error requirement at a zero of a skew trace.

**⟨1⟩2.** The heat and energy uncertainties cost at most $U_k$ before
projection.

**Proof.** The mean-value theorem bounds the change in each Boltzmann
factor by $2\pi y_k\rho_i e^{-2\pi y_k l_i}$. The angular value
$A_i=\sum_s g_{i,s}e^{2\pi i s/d}$ has modulus at most $g_i$.
Above the window split time into $t$ and $y_k-t$ to get the second
term of $U_k$. These estimates bound $|B(y_k)-\widehat B_k|$ and the
error in replacing the unshifted skew numerator by $\sum_i A_i q_i^{y_k}$.
Thus
$$
 \left|\widehat B_k\widehat X_k-\sum_i L(A_i)q_i^{T+k}\right|
 \le \widehat B_k\epsilon_k+2 C U_k.
 \tag{3}
$$
Here one $C U_k$ comes from the denominator times $|X_k|\le C$ and
one from projection of the numerator error.

**⟨1⟩3.** A finite polynomial separates the total-dimension blocks.

**Proof.** Since $P_i(q_j)=\delta_{ij}$, multiply (3) by $p_{ik}$,
sum over $k$ with the triangle inequality and divide by $q_i^T$.
Then
$$
 \widehat A_i=q_i^{-T}\sum_k p_{ik}\widehat B_k\widehat X_k
 \quad\text{satisfies}\quad
 |\widehat A_i-L(A_i)|\le R_i .
 \tag{4}
$$
The coefficient cost obeys
$\sum_k|p_{ik}|\le\prod_{j\ne i}(1+q_j)/|q_i-q_j|$ by expanding
the factors. Thus dimension separation enters explicitly.

**⟨1⟩4.** The alleged errors force the integer counts.

**Proof.** Enumerate all $2S+1$ nonnegative integer entries of sum
$g_i$ as candidate vectors, excluding spins known impossible if desired.
For each evaluate its projected value at $1/d$. By P2-A ⟨1⟩3,5 the
values of any two candidates are at least $\sigma_i$ apart, since
$\varphi(d)=d-1$. The actual vector is in this list. Under the strict
test its value is the unique nearest one to (4). A singleton list is
already decided. This gives a finite search, without asserting a fast
decoder. With certified interval arithmetic one must include rounding
in the radii, or refine until the strict inequalities are certified.

**⟨1⟩5.** The sufficient test can be met in the order of choices stated.

**Proof.** At exact centres with zero radii and readout errors the
remaining contribution to $R_i$ is at most
$$
 2 C H_t e^{2\pi t E_+}
 \left(\sum_k|p_{ik}|\right)e^{-2\pi T(E_+-D_i)}.
$$
This tends to zero for the fixed, separated list. Choose $T$ large
enough for a strict margin at all levels, then hold all these orders
fixed. The expressions (2) are continuous at the true distinct centres.
They retain the strict margin for sufficiently accurate enclosures
and measurements. No limit in $T$ at fixed noise is justified.

**⟨1⟩6.** A positive lower bound on the vacuum weight can be obtained
from one bounded-error rectangular moment.

**Proof.** By P2-R the individual vacuum weight is
$p^{(0)}=1/B(1)$. For any $m>1$,
$\sum_j p_j^m\le(p^{(0)})^{m-1}$ since $\sum_jp_j=1$.
A strictly positive lower endpoint $M_m^-$ gives
$v=(M_m^-)^{1/(m-1)}$. This supplies $H_1$ without assuming the
central charge. It supplies no level gap.

**⟨1⟩QED.** Steps ⟨1⟩1–4 certify the inverse and the copy bound
follows from the specified indices. Steps ⟨1⟩5–6 give feasibility and
an admissible heat input.

## Scope

The two-angle design trades the number of angular settings for precision.
P2-A ⟨1⟩6 shows why a mixed real value can require very fine precision.
A full Fourier grid can be preferable. The bound assumes correct
grouping of total levels and a gap to the unresolved tail. It does
not certify exact ranks of Virasoro Gram matrices from approximate
dimensions.
