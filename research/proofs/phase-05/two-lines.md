# P5-RH · Can one recover continuous jump data from a single scalar divisor?

[Register](../../dag.md) · [Hankel inverse](hankel.md) · Proposed

**Inputs.** Fix $b>0$. Orient the two lines $R=b+i\mathbb R$,
$L=-b+i\mathbb R$ upwards, with plus on the left. On $R$ take a
scalar $h$ such that $k\mapsto e^{a k}h(b+ik)$ is Schwartz for
every real $a$, and for some $p\ge1$, $C>0$,
$$
 \int_{\mathbb R}e^{a|k|}|h(b+ik)|\,dk
 \le C e^{C(1+a)^p}\qquad(a\ge0).
$$
Define $d\ell(u)=du/(2\pi i)$ on the lines,
$$
 f(x)=\int_R h(u)e^{-xu}\,d\ell(u),\qquad
 g(u)=h(u)e^{-su}.
 \tag{1}
$$
Use [P5-HANKEL](hankel.md) with this $f$, $D=\det(I-H_{f,s}^2)$
and $r=r_f$. Set $J=\operatorname{diag}(1,-1)$, $X=E_{12}+E_{21}$.
Use [P5-FRED](../../glossary.md#p5-fred) for trace ideals.
For comparison see [P5-BOTH](../../glossary.md#p5-both) §2.1 and
[P5-CCG](../../glossary.md) §2. The following two-line convention is
derived here.

**Output.** The divisor in $s$ determines $h$ up to global sign.
The normalized inverse problem for $\Gamma(\lambda;s)$ is
$$
 \begin{array}{ll}
 \Gamma_+=\Gamma_-(I-g(\lambda)E_{12})& \lambda\in R,\\
 \Gamma_+=\Gamma_-(I+g(-\lambda)E_{21})& \lambda\in L.
 \end{array}
 \tag{2}
$$
Require piecewise holomorphy, continuous boundary values and
$\Gamma=I+O(1/\lambda)$ uniformly at infinity including both banks.
This problem is solvable exactly for $D(s)\ne0$, for all complex $s$.
There its solution is unique, has determinant one, and
$$
 \Gamma=I+\Gamma_1/\lambda+O(\lambda^{-2}),\qquad
 \Gamma_1=\begin{pmatrix}D'/D&r\\-r&-D'/D\end{pmatrix}.
 \tag{3}
$$
In the frame $\Phi=\Gamma e^{-s\lambda J/2}$ the jumps are independent
of $s$, with $g$ replaced by $h$, and
$$
 \partial_s\Phi=(-\lambda J/2+rX)\Phi .
 \tag{4}
$$
Thus the function on one line and the normalized cut determinant
determine each other modulo the indicated involution. Rank two here
allows a function of one continuous variable in the input.

**⟨1⟩1.** The profile belongs to the input class of P5-HANKEL,
and $h$ is recovered from it in the chosen line convention.

**Proof.** The weighted norm bound in (1) gives (1) of P5-HANKEL
with $c=b$, also joint local convergence for all derivatives by
increasing the weight slightly. On the real line $e^{bx} f(x)$
is Schwartz and
$h(b+ik)=\int_{\mathbb R}e^{(b+ik)x} f(x)\,dx$ by Fourier inversion.
Apply P5-HANKEL to the divisor. Reversing the sign of $h$ conjugates
(2) by $J$.

**⟨1⟩2.** On $L^2(R,d\ell)$ the operator
$$
 (\mathcal K v)(u)=\int_R\frac{g(t)v(t)}{t+u}\,d\ell(t)
 \tag{5}
$$
is compact and $I-\mathcal K^2$ is invertible exactly for $D\ne0$.

**Proof.** Put
$(\mathcal L w)(u)=\int_0^\infty e^{-ux}w(x)\,dx$ and
$(\mathcal E v)(x)=\int_R e^{-ux}g(u)v(u)\,d\ell(u)$.
The first is bounded by Plancherel, the second is Hilbert–Schmidt
by $\operatorname{Re}u=b$ and $g\in L^2$. Direct integration gives
$\mathcal E\mathcal L=H_s$, $\mathcal L\mathcal E=\mathcal K$.
Use $I-AB$ invertible iff $I-BA$ is, by the explicit inverse
$I+B(I-AB)^{-1}A$ for the latter, and P5-FRED (3.5) and following.
The same kernels apply to constants at the input of $\mathcal E$
or $\mathcal K$ since $g$ is rapidly decreasing.

**⟨1⟩3.** For $D\ne0$ solve for the continuous columns
$a(u)=\Gamma^{[1]}(u)$, $d(u)=\Gamma^{[2]}(-u)$ on $R$ by
$$
 a=e_1-\mathcal K d,\qquad d=e_2-\mathcal K a
 \tag{6}
$$
with $a-e_1,d-e_2\in L^2$. The full columns are
$$
 \Gamma^{[1]}(\lambda)=e_1+\int_L
 \frac{g(-u)d(-u)}{u-\lambda}\,d\ell(u),\qquad
 \Gamma^{[2]}(\lambda)=e_2-\int_R
 \frac{g(u)a(u)}{u-\lambda}\,d\ell(u) .
 \tag{7}
$$

**Proof.** Eliminate either column in (6) and use ⟨1⟩2, subtracting
the constants before inversion. The integral parts in (6) are smooth
with bounded derivatives by the denominator gap $2b$ and integrability
of $g$ times a constant or $L^2$ function. Thus the densities in (7)
are Schwartz. On the other line the integrals give precisely (6)
by reflection, including the sign from the denominator. The unit
jump of a Cauchy integral gives (2). For clarity, subtract the value
of a density at the projected point on a symmetric unit interval
to get an absolutely bounded continuous remainder there. The integral
of the constant on the interval has boundary difference one times
the constant with our $d\ell$ and orientation. Outside the interval
use absolute convergence. The same subtraction bounds the Cauchy
transform uniformly on both banks by a constant times the $L^1$
norm and the first two sup norms of the density and its derivative.
Expand $1/(u-\lambda)$ to any finite order. The remainder is a
power of $1/\lambda$ times a bounded Cauchy transform of a Schwartz
density multiplied by a power of $u$. This proves the uniform
asymptotics and applies also to $\lambda$ derivatives by integration
by parts. Dependence on $s$ is holomorphic near each regular value
by inverse continuity in (6), and estimates on compact regular
sets are uniform by the same bounds.

**⟨1⟩4.** There is no normalized solution at a zero of $D$.

**Proof.** Any solution has determinant one by the unit determinant
jumps and Liouville, and the ratio of two solutions is entire and
identity at infinity. At a zero of $D$ take a nonzero vector
$v\in\ker(I-\mathcal K^2)$ by compactness. In the homogeneous
version of (6) set $a=v e_1$, $d=-\mathcal K v e_1$.
Formula (7) with constants omitted gives a nonzero matrix with
the same jumps and zero at infinity. Multiplying it on the right
by the inverse of any normalized solution would give a nonzero
entire matrix vanishing at infinity. This is impossible.

**⟨1⟩5.** Equation (3) recovers both logarithmic observables.

**Proof.** Put $v=(I-\mathcal K^2)^{-1}1$ in the affine sense
$v=1+(I-\mathcal K^2)^{-1}\mathcal K^2 1$. Then
$a=(v,-\mathcal K v)^t$, $d=(-\mathcal K v,v)^t$.
The $\lambda^{-1}$ coefficient of (7) has the pattern in (3) with
upper right entry $\int_R g v\,d\ell$ and first diagonal entry
$\int_R g\,\mathcal K v\,d\ell$. The first equals $(\mathcal E v)(0)$.
Since $\mathcal E v=(I-H_s^2)^{-1}f_s$ by (5), the second is
$\int_0^\infty f_s(x)(\mathcal E v)(x)\,dx$. These are $r$ and
$D'/D$ by P5-HANKEL ⟨1⟩2–3, extended on the regular locus.
The normalization $D(+\infty)=1$ removes the integration constant.

**⟨1⟩6.** The time system is (4).

**Proof.** Conjugating the jumps by the exponential in $\Phi$
cancels the $s$ phases. Thus $\Phi_s\Phi^{-1}$ extends through both
lines. Its expansion is $-\lambda J/2-[\Gamma_1,J]/2+O(1/\lambda)$.
Use (3) and Liouville.

**⟨1⟩QED.** Step ⟨1⟩1 supplies the inverse up to sign. Steps
⟨1⟩2–4 give the exact solvability divisor, and ⟨1⟩5–6 the scalar
and normalized time equation in the reverse direction. The line
$b$ is part of the convention. An analytic deformation of it needs
common decay and avoidance or explicit tracking of crossed
singularities. No rational spectral equation for arbitrary $h$ has
been assumed.
