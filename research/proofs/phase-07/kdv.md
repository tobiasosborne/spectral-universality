# P7-KDV · From spectral additions to normalized nonlinear waves

**Standing.** Proposed. [P5-CCR](../../glossary.md#p5-ccr),
Assumptions 1.1 and Theorem 1.3, gives the KdV equation for a
nondecreasing profile in its stated real class. The pure-wall
exponential weight decreases on the positive half-line. The argument
here proves the needed extension directly, including complex signed
additions and their composition. For the weighted kernel and Airy
estimates use [P5-weight](../../glossary.md#p5-weight) and
[P5-AENT](../phase-05/airy-growth.md) ⟨1⟩1–2. The time below is
positive **wave time**, distinct from chain time.

**Inputs.** Let $\sigma$ be a locally finite complex measure on
$[r_0,\infty)$, $r_0$ finite real, with
$\int e^{-br}\,d|\sigma|(r)<\infty$ for some $b>0$. Use spatial
coordinate $x\in\mathbb R$, wave time $\tau>0$, complex spectral
marks $z,w$. On $L^2((-\infty,x])$ use the bilinear pairing
$(u,v)=\int u v$ and define
$$
\begin{aligned}
 f_z(y,\tau)&=\tau^{1/6}\operatorname{Ai}(\tau^{2/3}z-y\tau^{-1/3}),\\
 A_\sigma&=\int f_r\otimes f_r^T\,d\sigma(r),\qquad
 Q_\sigma=\det(I+A_\sigma),\qquad B=(I+A_\sigma)^{-1},\\
 U_\sigma&=\frac{x}{2\tau}+\partial_x^2\log Q_\sigma,\qquad
 \phi_z=(B f_z)(x),\qquad I_{zw}=(f_z,B f_w).
\end{aligned}
\tag{1}
$$
Evaluate $B f_z$ using the continuous representative $f_z-A_\sigma B f_z$.
Use meromorphic identities at zeros of $Q_\sigma$. The asymptotic
normalization is $Q_\sigma\to1$, $\partial_x Q_\sigma\to0$ as
$x\to-\infty$ at fixed $\tau$. The determinant also equals
$\mathcal D_{\mu_\tau}(s,-1)$ with
$s=-x\tau^{-1/3}$,
$\mu_\tau=\tau^{2/3}(r\mapsto\tau^{2/3}r)_*\sigma$.

**Output.** The potential $U=U_\sigma$ and normalized waves satisfy
$$
 U_\tau+2U U_x+\tfrac16 U_{xxx}=0,\qquad
 \phi_{z,xx}=(z-2U)\phi_z,\qquad
 \phi_{z,\tau}=-\tfrac23(z+U)\phi_{z,x}+\tfrac13 U_x\phi_z .
 \tag{2}
$$
Addition of $c\delta_r$, with $c\in\mathbb C$ and $r$ real, acts by
$$
\begin{aligned}
 S&=1+c I_{rr},& Q^+&=Q S,& U^+&=U+\partial_x^2\log S,\\
 \phi_z^+&=\phi_z-\frac{c\phi_r I_{rz}}{S},&
 I_{zw}^+&= I_{zw}-\frac{c I_{zr} I_{rw}}{S}.
\end{aligned}
\tag{3}
$$
The additions commute, the inverse subtracts the mass, and equal
spectral marks fuse by adding their coefficients. The formulas
compose as meromorphic identities, also through intermediate zeros
by continuation. Finite quadrature approximations as specified in
⟨1⟩1 below give the continuous version, locally uniformly with
derivatives away from the zero divisor.

## Proof

**⟨1⟩1.** All the data in (1) are well defined off the divisor,
have the stated normalization, and admit approximation by finite masses.

**Proof.** Move $y$ to the half-line by $y=x-\tau^{1/3}u$.
The unitary Jacobian and the two factors $\tau^{1/6}$ give exactly
$\mu_\tau$ in the determinant. On compact real $x,\tau$ sets with
$\tau>0$, the vertical Airy contour in P5-AENT ⟨1⟩1 gives integrable
bounds for every fixed derivative. One can choose arbitrarily fast
exponential decay in $r,u\ge0$ by increasing the vertical line's
positive real part. Polynomial derivative costs are harmless.
The estimates also apply for compact complex $x,z,w$ with $\tau$
kept positive and, as $x\to-\infty$, give uniform exponential
decay in $|x|$ for bounded imaginary part. This gives trace-norm
convergence for the rank-one integral and its derivatives, also
$L^2$ convergence for each boundary row. In particular $Q\to1$
with vanishing derivatives of positive order at the left. The
Fredholm determinant is entire in $x$ and nonzero far to the left.
The inverse is meromorphic by analytic Fredholm inversion. Equivalently,
near any point split off a finite-rank part so the remaining analytic
perturbation of identity is invertible, then use a finite Schur
complement.

Truncate the measure at $R$, partition $[r_0,R]$ into intervals of
mesh at most $\delta\le1$ and put each interval's mass at any point
of it, with endpoints assigned once. Uniform trace-norm continuity
on compact $r$ sets and the common exponential tail majorant give
convergence as $R\to\infty$, $\delta\to0$, also for boundary rows
and derivatives. Inversion and determinant continuity give the same
convergence of (1) on compact sets avoiding zeros.

**⟨1⟩2.** Formula (3) and its composition rules hold exactly.

**Proof.** Apply the rank-one determinant and inverse formulas to
$I+A_\sigma+c f_r f_r^T$ and use the symmetry of $B$ under
transpose. For a finite list this gives
$Q^{\rm new}/Q=\det[\delta_{ij}+I_{r_i r_j}c_j]$ by the finite
matrix determinant identity. Any order of Schur complementation
computes the same inverse of the sum on a common zero-free domain
near $-\infty$. This proves commutation, fusion and cancellation
there and hence by meromorphic continuation. The same argument
and ⟨1⟩1 handle quadrature limits of additions.

**⟨1⟩3.** Suppose the wave equations in (2) hold. For finite mass
data constructed from the vacuum by (3), the auxiliary bilinear
integrals on a far left interval satisfy
$$
\begin{aligned}
 (I_{zw})_x&=\phi_z\phi_w,\quad
 (z-w)I_{zw}=\phi_{z,x}\phi_w-\phi_z\phi_{w,x},\\
 (I_{zw})_\tau&=\tfrac23\big(\phi_{z,x}\phi_{w,x}
                       +(U-z-w)\phi_z\phi_w\big).
\end{aligned}
\tag{4}
$$

**Proof.** For zero measure the first equation is endpoint differentiation.
It propagates under (3) by the quotient rule, since $S_x=c\phi_r^2$.
All the quantities vanish sufficiently fast at the left end except
the linear background of $U$. Differentiate the two remaining
right sides in $x$ and apply (2) to get respectively
$(z-w)\phi_z\phi_w$ and $(\phi_z\phi_w)_\tau$. The constants of
integration are zero by the left normalization and decay. The
identities are used at each stage after the wave equations have
been established at that stage.

**⟨1⟩4.** A mass addition preserves the wave equations.

> **⟨2⟩1.** Write $v=\phi_r$, $b=c v/S$, $p=S_x/S=bv$,
> $q=p_x=2b v_x-p^2$. Then $b$ satisfies the two equations for
> spectral value $r$ with potential $U+q$.
>
> **Proof.** Differentiate $b$ and use
> $b_x=c v_x/S-pb$, $v_{xx}=(r-2U)v$. Then
> $b_{xx}=(r-2U-2q)b$. For the time equation substitute
> $S_\tau=2c(v_x^2+(U-2r)v^2)/3$ from (4) into
> $b_\tau=c v_\tau/S-b S_\tau/S$. Collecting terms with
> $q_x=2 b_x v_x+2(r-2U-q)p$ gives
> $b_\tau=-2(r+U+q)b_x/3+(U_x+q_x)b/3$.
>
> **⟨2⟩2.** For $\psi=\phi_z$, $J=I_{rz}$, the transformed
> $\psi-bJ$ satisfies the new equations at $z$.
>
> **Proof.** Apply $\partial_x^2-z+2(U+q)$ to $\psi-bJ$ and use
> ⟨2⟩1 and (4). The result is
> $2q\psi-(r-z)bJ-2b_xv\psi-bv_x\psi-bv\psi_x=0$ by the
> Wronskian relation and $q=(bv)_x$. Apply
> $3\partial_\tau/2+(z+U+q)\partial_x-(U_x+q_x)/2$ instead.
> After substituting $(r-z)J=v_x\psi-v\psi_x$, the coefficients
> of $\psi_x,\psi$ are respectively
> $q-b_xv-bv_x$ and
> $-q_x/2+b_xv_x-(2U+q-r)bv$, both zero. No division by $r-z$
> was used.
>
> **⟨2⟩QED.** The base $U=x/(2\tau)$, $\phi_z=f_z(x,\tau)$
> satisfies both equations by $\operatorname{Ai}''(u)=u\operatorname{Ai}(u)$.
> Starting there, ⟨1⟩3 and ⟨2⟩1–2 give induction over the finite
> additions.

**⟨1⟩5.** The potentials obey KdV and the conclusions extend to
the continuous input.

**Proof.** Compare $\partial_\tau\phi_{z,xx}$ with
$\partial_x^2\phi_{z,\tau}$ using the wave equations. Their difference
reduces to $-2(U_\tau+2UU_x+U_{xxx}/6)\phi_z$. A nontrivial wave
exists on the far left since its finite transformation from $f_z$
has exponentially small relative correction there. Explicitly at a
fixed real $z$, with all masses real in position, $f_z$ is positive
and increasing sufficiently far left. In each finite step (4) bounds
$|I_{rz}|$ by $C f_z(x)\int_{-\infty}^x |f_r(y)|\,dy$ when the old
waves are bounded there by twice their bare values, and $b$ decays
there. This proves $\phi_z/f_z\to1$ by induction even for complex
coefficients. The potential equation follows first on that interval
and then everywhere as a meromorphic identity in $x$ for every
$\tau>0$. Use ⟨1⟩1 to pass the differentiated identities to the
limit on compact sets avoiding zeros, and continue again.

**⟨1⟩QED.** Steps ⟨1⟩1–2 supply the analytic data, normalization
and composition. Steps ⟨1⟩3–5 give the nonlinear evolution and its
normalized linear waves. Signed measures need no probabilistic
interpretation. Additional positivity is needed to interpret their
determinants as counting laws.
