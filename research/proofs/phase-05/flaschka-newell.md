# P5-FN · Do pole sites and marked spectral data determine each other for Painlevé II?

[Register](../../dag.md) · [Pole inverse](painleve-i-ii.md) · Proposed

**Inputs.** Let $q''=zq+2q^3+\alpha$ be meromorphic on $\mathbb C$,
with regular base time $z_*$ and initially unknown $\alpha$. Fix
the spectral coordinate $\lambda$, ordered Pauli matrices
$$
 X=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
 Y=\begin{pmatrix}0&-i\\i&0\end{pmatrix},\quad
 J=\operatorname{diag}(1,-1)
$$
(local matrix letters), and the following Flaschka–Newell convention
$$
 \begin{aligned}
 A&=-i(4\lambda^2+z+2q^2)J
       +(4\lambda q-\alpha/\lambda)X-2q'Y,\\
 B&=-i\lambda J+qX,\qquad
 Q=-i(4\lambda^3/3+z\lambda).
 \end{aligned}
 \tag{1}
$$
This agrees with [P5-LW](../../glossary.md#p5-lw) (1.5)–(1.8)
when $\alpha=0$. The residue sign corresponds to $+\alpha$ in this
nonlinear equation. Use [P5-PII](painleve-i-ii.md),
[P5-SECTOR](sectors.md) and [P5-LEVELT](levelt.md). Order the six
exterior sectors counterclockwise starting about the positive real
$\lambda$ ray, with boundaries $Q\in\mathbb R$. Continue sector zero
to the origin along a chosen path with fixed log branch. The other
times considered avoid poles.

**Output.** The full unlabelled pole set, equivalently the zero divisor
of the scalar in P5-PII (1), determines finite spectral data and is
recovered from them, on the image of this system. The marked list is

* $\alpha$ and the six right Stokes matrices $S_1,\ldots,S_6$,
  with the order and normalization above,
* at $\lambda=0$ the P5-LEVELT filtration for exponents
  $\{\alpha,-\alpha\}$ and $M=(S_1\cdots S_6)^{-1}$.

The second entry has a free line only for distinct congruent exponents
and scalar $M$. The equivalent local connection matrix is recovered
modulo P5-LEVELT (3) and its nilpotent intertwining condition.
The entire list is identified under simultaneous sign change
$\alpha\mapsto-\alpha$, $S_j\mapsto J S_j J$, with the local flag
transported by $J$. Choosing $q$ at one nonzero regular point or
specifying a nonzero signed $\alpha$ fixes the sign. No overall
diagonal conjugation remains with the ordered Pauli frame fixed.
There is an actual one-parameter failure of inversion if the exceptional
line is dropped.

**⟨1⟩1.** There is a direct map from the pole set to the marked list.

**Proof.** P5-PII recovers $(q,\alpha)$ modulo sign and hence $q,q'$
at $z_*$. Direct multiplication gives
$$
 A^2=\left(-(4\lambda^2+z)^2+4H_{\rm II}
               +\alpha^2/\lambda^2\right)I .
 \tag{2}
$$
Thus the eigenvalue tending to $Q_\lambda$ differs from it by
$O(\lambda^{-2})$. Use P5-SECTOR ⟨1⟩1–3 to construct the canonical
frames $\Psi_j$ by integrals and continuation. There are no finite
singularities other than a possible simple pole at zero. The first
jump, across positive real $Q$, is lower unipotent, and the triangular
types alternate. The product determines the monodromy about zero.
Apply P5-LEVELT to the residue $-\alpha X$ in the basis continued
from $\Psi_0$. This recovers (or independently calculates) the
local connection class. When $\alpha=0$ the origin is ordinary.
Replacing $(q,\alpha)$ by $(-q,-\alpha)$ conjugates $A,B$ by $J$,
so uniqueness sends $\Psi_j$ to $J\Psi_j J$ and gives exactly the
stated action.

**⟨1⟩2.** The list is independent of the regular time, with the paths
transported continuously.

> **⟨2⟩1.** The compatibility identity is
> $A_z-B_\lambda+[A,B]=2(zq+2q^3+\alpha-q'')Y$.
>
> **Proof.** Multiply the three matrices in (1), using
> $[X,Y]=2iJ$ and its cyclic variants. The $\lambda q'$ terms and
> the $qq'$ terms cancel separately.
>
> **⟨2⟩2.** Every canonical frame obeys $\partial_z\Psi_j=B\Psi_j$.
>
> **Proof.** By ⟨2⟩1,
> $C=\Psi_j^{-1}(\partial_z\Psi_j-B\Psi_j)$ is constant in
> $\lambda$. Write $P=\Psi_je^{-QJ}=I+O(1/\lambda)$.
> Locally in time, Cauchy's estimates on strict interior subsectors
> give $P_z=O(1/\lambda)$ and $P_\lambda=O(1/\lambda^2)$
> by P5-SECTOR ⟨1⟩4 and the uniform sector bounds.
> The equation $P_\lambda=AP-P Q_\lambda J$ gives
> $$
> P_\lambda=4\lambda(BP-P Q_z J)+O(1)
> $$
> since the remaining coefficient terms are bounded. Hence
> $e^{QJ}C e^{-QJ}=P^{-1}(P_z-BP+P Q_zJ)=O(1/\lambda)$.
> Interior rays with either sign of $\operatorname{Re}Q$ force
> every entry of $C$ to vanish.
>
> **⟨2⟩QED.** The time equations in ⟨2⟩2 cancel in the right
> transitions. Near zero the transport equation in $z$ has coefficient
> $B$ holomorphic through $\lambda=0$, so transport multiplies a
> continued frame on the left by a holomorphic invertible germ.
> P5-LEVELT preserves the flags. Local constancy extends along every
> regular time path with the chosen markings.

**⟨1⟩3.** Conversely there is at most one pair of base values $q,q'$
for a signed list, and a normalized inverse procedure.

**Proof.** At $z_*$ solve the linear Riemann–Hilbert problem with
these jumps and asymptotic normalization P5-SECTOR (2), asking that
the continued first frame at zero be in the local class given by
P5-LEVELT (1)–(3). Equivalently cut the punctured plane along the
six exterior curves extended inward with fixed homotopy classes.
Require analytic invertible frames and no other singularities.
P5-SECTOR ⟨1⟩5 gives uniqueness by the entire ratio argument. For
data in the image existence follows from ⟨1⟩1. Form
$A=\partial_\lambda\Psi_j\,\Psi_j^{-1}$ and read $q$ from the
linear coefficient of $X$ divided by four and $q'$ from the constant
coefficient of $Y$ divided by $-2$. Solve the resulting initial-value
problem. Uniqueness and the meromorphic identity theorem give the
original solution. Its poles and the normalized scalar are given
by continuation and P5-PII (1).

For candidate lists outside a known image, require the stated
factorization, the exact shape (1) with the recovered coefficients
and a global meromorphic continuation of the nonlinear initial data.
These tests are sufficient by the direct construction and sector
uniqueness. They are a solvability criterion, with no assertion of
factorization at a prescribed time for an arbitrary tuple.
Only the list, coordinate, and regular base time enter this inverse.

**⟨1⟩4.** For $\alpha=1/2$ the invariant line may be essential even
among solutions of the specified nonlinear equation.

> **⟨2⟩1.** At a fixed $z_*$ every $q_*\in\mathbb C$ gives a
> meromorphic Riccati solution $q'=q^2+z/2$ of II. All have $M=-I$.
>
> **Proof.** Put $q=-u'/u$, $u''=-zu/2$, $u(z_*)=1$,
> $u'(z_*)=-q_*$. The linear solution is entire and differentiation
> gives the stated II equation. Use ordered eigenvectors
> $(1,-1)^t,(1,1)^t$ for the residue, of exponents $1/2,-1/2$.
> The only possible positive resonant entry in P5-LEVELT is the
> first-row second-column entry of the constant term of $A$ in
> this basis. It is $i(2q'-z-2q^2)=0$. Hence $N=0$, so (2) of
> P5-LEVELT gives scalar $-I$.
>
> **⟨2⟩2.** All these solutions have identical Stokes matrices.
>
> **Proof.** The symmetry $-X A(-\lambda)X=A(\lambda)$ and
> $Q(-\lambda)=-Q(\lambda)$ give $S_{j+3}=X S_j X$ by uniqueness
> of the normalized frames. Therefore
> $(S_1 S_2 S_3 X)^2=-I$. This matrix before squaring has determinant
> $-1$. Its eigenvalues must coincide, since opposite roots of $-1$
> would give determinant one. It is diagonalizable since the roots
> are simple, so $S_1 S_2 S_3=\pm i X$. For lower, upper, lower
> unitriangular factors their three off-diagonal entries must all
> equal that same $\pm i$, by multiplication. The sign is constant
> by holomorphic dependence on $q_*$ from P5-SECTOR ⟨1⟩4 and
> connectedness of $\mathbb C$.
>
> **⟨2⟩QED.** The base values in ⟨2⟩1 differ while all jumps and
> $M$ agree by ⟨2⟩2. Thus the missing lines must be different by
> ⟨1⟩3. At this fixed nonzero $\alpha$ the unlabelled pole sets
> are different by P5-PII.

**⟨1⟩QED.** Steps ⟨1⟩1–3 give the two exact directions, scalar
normalization, sign and local gauges and time invariance. Step
⟨1⟩4 proves a loss of information from forgetting the filtration.
A physical parameter identification and any absolute end models
for scalar connection constants are additional inputs.
