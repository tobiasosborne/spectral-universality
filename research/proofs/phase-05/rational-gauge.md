# P5-GAUGE · Which continuous jump profiles reduce to a rational spectral equation?

[Register](../../dag.md) · [Two-line problem](two-lines.md) · Proposed

**Inputs.** In [P5-RH](two-lines.md) fix $b$ and nonzero profile
$h$ on $R$, meaning not identically zero. At one regular cut use
$\Phi=\Gamma e^{-s\lambda J/2}$ with jumps
$I-h(\lambda)E_{12}$ and $I+h(-\lambda)E_{21}$. A permitted
**common right frame** is a locally analytic invertible matrix $W$
continued along specified paths on the complement of finitely many
points off both lines, with $W'W^{-1}$ single-valued rational.
It is regular on each line and the same germ is used on its two
banks. Its purpose is to make the two jumps of $\Phi W$ constant
along their respective lines. Frame branches at punctures must be
retained. A further single-valued rational left gauge, regular and
invertible on the lines, is allowed. No rank change or independent
change on the individual banks is allowed in this criterion.

**Output.** The **largest class for these frames** consists exactly
of nowhere-zero line functions with
$$
 \frac{h'(\lambda)}{h(\lambda)}=r(\lambda)\quad(\lambda\in R),
 \qquad r\in\mathbb C(\lambda),\qquad r(-\lambda)=r(\lambda)
 \tag{1}
$$
where the derivative on $R$ is $(1/i)d/dk$ at $\lambda=b+ik$,
and $r$ has no poles on the lines. The data are a rational function
and one nonzero scalar value modulo the global sign. They give a
rank-two rational spectral equation, the full marked jumps, and the
normalized determinant on all cuts. In particular a polynomial
$r$ means $h=\kappa e^P$ with $P$ odd polynomial. In the globally
meromorphic case the full form is
$$
 h(\lambda)=\kappa e^{P(\lambda)}
      \prod_{a\in A}\left(\frac{\lambda-a}{\lambda+a}\right)^{m_a},
 \quad P(-\lambda)=-P(\lambda),\quad m_a\in\mathbb Z .
 \tag{2}
$$
Here $A$ is finite and contains one representative of each used
nonzero sign pair, with no factor zero or infinite on the lines.
Throughout, retain the decay and growth tests of P5-RH.
This criterion is intrinsic to the scalar divisor by that inverse.

**⟨1⟩1.** A reducing frame forces (1), even if general nondiagonal
frames are permitted.

**Proof.** The jumps of $\Phi W$ are $W^{-1}J_i W$ for the original
jump matrices $J_i$. A zero of $h$ would give an identity jump at
one point and hence on the entire line, impossible. Write
$B=W'W^{-1}$. Differentiation gives $J_i'=[B,J_i]$.
For the right jump the diagonal part forces $B_{21}=0$ along
$R$, and for the left it forces $B_{12}=0$ along $L$. By rationality
these entries vanish identically. Thus on $R$ one must have
$h'/h=B_{11}-B_{22}$. On $L$ one must have
$h'(-\lambda)/h(-\lambda)=B_{11}-B_{22}$ by the chain rule.
The difference is rational and therefore even. A common left
multiplier cancels from the jumps. The trace of $B$ contributes
only a common scalar to the right frame.

**⟨1⟩2.** For (1), take $P_0$ a primitive of $r$ with $P_0(b)=0$
on chosen lifts and let $W=\exp(P_0 J/2)$.

**Proof.** On $R$, $h(\lambda)e^{-P_0(\lambda)}$ is constant.
On $L$, $h(-\lambda)e^{P_0(\lambda)}$ is constant by evenness.
These are exactly the two coefficients after right conjugation,
with the original minus sign on the upper jump. Other choices of
integration path multiply the frame by constant diagonal matrices
specified by the periods. This accounts for branch cuts. With a
chosen lift (1) determines $h$ on the whole line by a single
integration and one value. The sign corresponds to conjugation by
$J$ in P5-RH.

**⟨1⟩3.** A rational spectral system results.

**Proof.** In the frame of ⟨1⟩2 its coefficient is
$$
 \mathscr A=\Gamma_\lambda\Gamma^{-1}
       +\tfrac12(r-s)\Gamma J\Gamma^{-1}.
 \tag{3}
$$
It is analytic through the lines by constant jumps and through
artificial branch cuts by constant right monodromy. At any finite
puncture the pole order is at most that of $r$ since $\Gamma$ is
regular and invertible in its domain. The expansion at infinity
from P5-RH ⟨1⟩3 including derivative bounds gives polynomial growth.
Thus (3) is rational. Its time coefficient is (4) of P5-RH since
$W$ is independent of time. At a finite pole the explicit local
solution is a holomorphic invertible prefactor times diagonal
exponentials and powers from the primitive. There are no additional
sector jumps in that local frame. Transition to any continued
frame keeps the ordered jumps and branch multipliers. This also
proves isomonodromy directly at regular cuts. The normalized inverse
at all other cuts is P5-RH (1)–(3) with $h$ from ⟨1⟩2.

**⟨1⟩4.** Equation (2) is exact for globally meromorphic $h$.

**Proof.** The meromorphic logarithmic derivative agrees everywhere
with $r$ by the identity theorem. Its finite poles are simple with
nonzero integer residues equal to orders. Evenness excludes a
simple pole at zero and makes opposite residues negatives. Removing
the logarithmic derivatives of the finite factors in (2) leaves an
even polynomial. Its primitive vanishing at zero is odd. Quotient
by the corresponding expression has zero log derivative, giving the
constant. Differentiation proves the converse. Without global
meromorphicity one keeps (1), which also allows diagonal branch
powers and finite exponential singularities.

**⟨1⟩5.** The allowed profiles admit composable multiplications
and shifts, with restrictions on which data are accessible.

**Proof.** For $h_1,h_2$ on the same line the product has log
derivative $r_1+r_2$, a product base value and still satisfies the
growth hypotheses by the Schwartz bounds and the moment bound
on either factor. The corresponding profiles convolve on the
real line, since $e^{bx} f_j(x)$ are Schwartz and the convention
of P5-RH (1) is Fourier inversion with negative phase.
Multiplication by $e^{-t\lambda}$ changes $r$ by $-t$ and
$f(x)$ to $f(x+t)$ for any fixed complex $t$. Multiplication by
one factor in (2) adds the two indicated logarithmic poles with
opposite residues. It has a permitted inverse on the same line.
These products and reversals compose before solving (2) of P5-RH.
Signs of input profiles combine into a single global sign. A sum
of two profiles would in general require their **relative** sign.
A reciprocal is allowed as a new profile only if it passes the
decay tests.

**⟨1⟩QED.** The two jump lines force and suffice for the common
gauge in ⟨1⟩1–2. Steps ⟨1⟩3–5 give the finite spectral construction,
the meromorphic subclass and the indicated operations. For example
$h(\lambda)=\exp(\lambda^3/3+\epsilon\lambda^2)$ with real
$0<\epsilon<b$ passes the line bounds since the real quadratic decay
on $b+ik$ is $-(b+\epsilon)k^2$, yet its log derivative is not even.
This example already has a finite formula. Failure of this particular
gauge test is therefore insufficient to prove that every possible
finite construction fails.
