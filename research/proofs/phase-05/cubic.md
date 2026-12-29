# P5-CUBIC · How do the other poles fix a cubic oscillator and its Stokes frame?

[Register](../../dag.md) · [Quartic comparison](quartic.md) · Proposed

**Inputs.** Use $y''=6y^2+z$ on $\mathbb C$,
[P5-PII](painleve-i-ii.md) for I, [P5-POLAR](polar.md),
[P5-SECTOR](sectors.md) and [P5-SHIM](../../glossary.md#p5-shim)
Theorem 1.1. The cubic pole correspondence itself is classical.
See [P5-MAS](../../glossary.md) §3, Lemma 1 and Theorems 1–3,
and [P5-HZ](../../glossary.md#p5-hz) for the pole series.
Masoero uses the opposite sign of the time coordinate, so his
$a=-p$ here. We derive the connection in an explicit ramified frame.

Use $\lambda=w^2$ with lifted arguments and the fixed matrix and phase
$$
 T(w)=\frac{1}{\sqrt2}
 \begin{pmatrix}w^{1/2}&w^{1/2}\\w^{-1/2}&-w^{-1/2}\end{pmatrix},
 \qquad Q(w,z)=\tfrac45 w^5+zw,\qquad J=\operatorname{diag}(1,-1).
 \tag{1}
$$
Fix $w^{1/2}$ positive at positive $w$ and continue. Use all ten
successive sectors in the $w$ plane where $\operatorname{Im}Q$ has
alternating signs, starting just above the positive direction and
continuing counterclockwise. Compare right transitions keeping the
lift, including the last crossing by continuation of the displayed
powers. This list is redundant over the $\lambda$ plane.

**Output.** For the complete set of pole sites $\mathcal P$, form,
at any $p\in\mathcal P$,
$$
 \phi_{\lambda\lambda}=(4\lambda^3+2p\lambda+C_p)\phi,\qquad
 C_p=-140\sum_{b\in\mathcal P,\ b\ne p}(p-b)^{-6}.
 \tag{2}
$$
In each sector the two scalar solutions are normalized respectively by
$$
 -2^{-1/2}w^{-3/2}(1+O(w^{-1})) e^{\pm Q(w,p)} .
 \tag{3}
$$
Their right transitions are independent of $p$ and recover $y$ and
its normalized scalar. Conversely the set of all pairs $(p,C)$
whose cubic equation in (2) with constant $C$ has this marked list
is exactly the graph $(p,C_p)$ over $\mathcal P$. The data are
ordered spectral transitions, without quotient by a reordering of
the sectors or by a rotation of the deformation coordinate.

**⟨1⟩1.** At a regular time use the system
$$
 \Psi_\lambda=A\Psi,\quad
 A=\begin{pmatrix}
 -y'&2\lambda^2+2y\lambda+z+2y^2\\
 2(\lambda-y)&y'
 \end{pmatrix},\qquad
 \Psi_z=B\Psi,\quad
 B=\begin{pmatrix}0&\lambda+2y\\1&0\end{pmatrix}.
 \tag{4}
$$
Its canonical frames are $\Psi=T(I+O(1/w))e^{QJ}$.

> **⟨2⟩1.** The curvature vanishes, and
> $A^2=(4\lambda^3+2z\lambda+2H_{\rm I})I$.
>
> **Proof.** Multiply (4). The upper diagonal entry of
> $A_z-B_\lambda+[A,B]$ is $-y''+6y^2+z$, and the off-diagonal
> entries vanish. Use the Hamiltonian in P5-PII (1).
>
> **⟨2⟩2.** In the $T$ frame the hypotheses of P5-SECTOR hold with
> polynomial $Q$ in $w$.
>
> **Proof.** The coefficient $D=2wT^{-1}AT-T^{-1}T_w$ is rational
> and traceless. Its first term is $4w^4J+O(w^2)$ and the second
> subtracts the off-diagonal matrix with both off-diagonal entries
> $1/(2w)$. By ⟨2⟩1 the positive-leading eigenvalue of the first
> term is $4w^4+z+O(w^{-2})$. The subtraction changes its square
> by $O(w)$, hence the eigenvalue by $O(w^{-3})$.
>
> **⟨2⟩QED.** Apply P5-SECTOR (2) in this frame, then multiply by
> $T$. Since $A$ is entire in $\lambda$, every resulting fundamental
> matrix at fixed regular time extends as an entire matrix on the
> $\lambda$ plane. The powers in (1) specify its asymptotic frame,
> not a singularity of (4) at zero.

**⟨1⟩2.** The frames obey the time equation, so all their right
transitions are time independent.

**Proof.** Write $P=T^{-1}\Psi e^{-QJ}=I+O(1/w)$.
On strict interior subsectors $P_w=O(w^{-2})$ and $P_z=O(w^{-1})$
by Cauchy's estimates, locally uniformly in regular time. From
$P_w=DP-P Q_wJ$, the off-diagonal entries of $P$ are $O(w^{-2})$
since $D=4w^4J+O(w^2)$. Also $T^{-1}BT=wJ+O(w^{-1})$.
Thus $P_z-T^{-1}BT P+P Q_zJ=O(w^{-1})$. The matrix
$\Psi^{-1}(\Psi_z-B\Psi)$ is constant in $w$ by compatibility,
and after conjugation by $e^{QJ}$ it tends to zero on rays with
both signs of $\operatorname{Re}Q$. It is zero. Right transitions
therefore stay constant by differentiation.

**⟨1⟩3.** For a pole $p$ and $t=z-p$, write
$y=t^{-2}-(p/10)t^2-t^3/6+h t^4+O(t^5)$.
At that pole the bottom component $f$ of each column has residue
$\phi(\lambda)$ solving
$$
 \phi_{\lambda\lambda}=(4\lambda^3+2p\lambda-28h)\phi .
 \tag{5}
$$

> **⟨2⟩1.** The top component is $f_z$, and locally
> $f=\phi/t-\lambda\phi t/2+d t^2+O(t^3)$.
>
> **Proof.** From (4), $f_{zz}=(\lambda+2y)f$.
> In the Frobenius expansion with exponent $-1$ the multiplier at
> index $n$ is $n(n-3)$. The right side after subtracting $2t^{-2}f$
> has coefficient function $\lambda+O(t^2)$ with zero linear term.
> Thus the first correction vanishes, the second is $-\lambda\phi/2$
> and the resonance at index three is compatible. Both $\phi,d$
> are free. The series converges locally uniformly on compact
> $\lambda$ sets by the regular singular series recurrence. Explicitly
> at any sufficiently small radius, weighting coefficients by that
> radius to their index bounds each later coefficient by the previous
> maximum times a fixed summable-coefficient norm divided by $n(n-3)$.
> The two leading choices have nonsingular Wronskian, so expansion
> coefficients for the continued frame are holomorphic in $\lambda$.
>
> **⟨2⟩2.** The constant term of $H_{\rm I}$ is $-14h$, and its
> leading term is $t^{-1}$.
>
> **Proof.** In $\tfrac12(y')^2-2y^3-zy$ the constant contributions
> are $-8h,-6h,0$. The residue is one by P5-PII ⟨1⟩5.
>
> **⟨2⟩QED.** The bottom row of
> $\Psi_{\lambda\lambda}=(A_\lambda+A^2)\Psi$ gives
> $f_{\lambda\lambda}=2f_z+(4\lambda^3+2z\lambda+2H_{\rm I})f$.
> The double terms cancel and the simple terms give (5) since
> the constant term of $f$ vanishes. By P5-PII (4),
> $-28h=C_p$.

**⟨1⟩4.** The residues have exactly (3), with the original right
transitions.

**Proof.** Let $\epsilon=1,-1$ for columns one and two. On a
fixed small time circle around $p$ the normalization of ⟨1⟩1 gives
$$
 f e^{-\epsilon Q(w,z)}
 =\frac{\epsilon}{\sqrt2} w^{-1/2}(1+O(w^{-1})).
$$
The estimate is uniform in time on the circle. Near a moving sector
boundary use the neighbouring frame on the other side. Its triangular
transition after conjugation by $e^{QJ}$ differs from identity by
$O(e^{-c|w|^5})$ there, since $\operatorname{Re}Q$ has stable sign
and size in a narrow angular neighbourhood of each boundary direction.
Thus the estimate holds on the closed sectors at $p$ by continuation.
The constant Laurent coefficient in time on the left is
$-\epsilon w\phi e^{-\epsilon Q(w,p)}$ by ⟨1⟩3.
Taking the circle mean proves (3). The two scalar solutions are
independent by the opposite exponential behaviours and uniquely
normalized in each sector. Taking residues commutes with the right
transitions by ⟨1⟩2.

**⟨1⟩5.** The marked jumps identify a regular-time system (4)
uniquely.

**Proof.** At a common regular time compare two canonical systems
with the same jumps. Their ratio $\Psi_2\Psi_1^{-1}$ is entire in
$\lambda$ since their determinants are the constant $\det T=-1$.
It equals $T(I+O(1/w))T^{-1}$ on every exterior sector, with jumps
cancelled. Its diagonal tends to one, its lower left entry tends
to zero, and its upper right entry stays bounded. Liouville permits
only a constant upper unitriangular matrix. Conjugating $A$ by such
a matrix with upper entry $d$ adds $2d(\lambda-y)$ to its first
diagonal entry. The form (4) forces $d=0$. Reading $y,y'$ and
using ODE uniqueness gives the same solution. Equivalently solve
the marked factorization with these asymptotics, entire frames and
the indicated diagonal convention. Existence for data in the image
comes from ⟨1⟩1. Once recovered, use P5-PII (1) for the scalar.

**⟨1⟩6.** Every pair $(p,C)$ occurs at a pole of some solution
of I, so no additional pairs can enter a given fibre.

**Proof.** Prescribe $h=-C/28$ and write $y=t^{-2}+t^2u$.
The equation becomes
$t^2u''+4tu'-10u=p+t+6t^4u^2$. The multiplier on Taylor degree
$n$ is $(n+5)(n-2)$. Fix $u_0=-p/10$, $u_1=-1/6$ and $u_2=h$.
Above these indices, inversion of this multiplier has norm at most
$1/8$ in the absolutely summable coefficient norm with weights $r^n$.
The remaining map is contraction on a fixed ball containing the
initial polynomial in its interior for small enough $r$, since
multiplication by $t^4$ supplies $r^4$ and the norm is submultiplicative.
It gives a unique convergent expansion. P5-SHIM continues it globally
from a nearby regular point. By ⟨1⟩3–4 its oscillator has the same
data as the solution. If these equal the target list, compare at
a common regular time by ⟨1⟩5. Then (2) gives the forced constant.

**⟨1⟩QED.** Steps ⟨1⟩1–4 transfer the full normalized frames at
each pole. Steps ⟨1⟩5–6 give the inverse and the graph statement.
For the constant in (2), multiply the error in P5-POLAR (3)–(4)
with $m=6$, $\rho=5/2$ by $140$. A wave experiment must independently
supply the deformation coordinate and identify the observed pole
set. No rotation or relabelling of its sectors has been inferred
from positions in uncalibrated laboratory units.
