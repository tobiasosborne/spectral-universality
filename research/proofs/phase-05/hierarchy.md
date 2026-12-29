# P5-HIER · Can one cut divisor recover the order, times and Stokes data of a hierarchy?

[Register](../../dag.md) · [Continuous problem](two-lines.md) · Proposed

**Inputs.** Let $n\ge1$ be an unknown integer,
$d=2n+1$, $\delta=(-1)^{n+1}$, $\tau_n=1$ and
$\tau_1,\dots,\tau_{n-1}\in\mathbb C$. Take $\kappa\ne0$, set
$\rho=\kappa^2$, and use
$$
 P(\lambda)=\delta\sum_{j=1}^n
       \tau_j\lambda^{2j+1}/(2j+1),\qquad
 f(x)=\frac{\kappa}{2\pi i}\int_{b+i\mathbb R}
      e^{P(\lambda)-x\lambda}\,d\lambda,\quad b>0 .
 \tag{1}
$$
In fixed coordinates supply only the full complex zero divisor, with
orders, in $s$ of $D=\det(I-H_{f,s}^2)$. The phase has no constant
or linear term and the leading coefficient fixes the scale.
Use [P5-HANKEL](hankel.md), [P5-RH](two-lines.md),
[P5-GAUGE](rational-gauge.md), [P5-SECTOR](sectors.md) and
[P5-CROSS](crossings.md). For the established forward correspondence
with real times and $0<\rho\le1$ see
[P5-CCG](../../glossary.md#p5-ccg), Theorem 1.1 and §2.
The argument below includes its own derivation to fix orientations,
complex parameters and divisors.

**Output.** The divisor recovers exactly $n$, every $\tau_j$ and
$\rho$, hence the formal phase and marked Stokes data below modulo
$\kappa\mapsto-\kappa$. Conversely these finite parameters compute
the normalized entire determinant and its signed factors, with
the latter exchanged by that sign. With $\partial=d/ds$, define
the Lenard polynomials by
$$
 L_0=\tfrac12,\quad
 \partial L_{j+1}[u]=(\partial^3+4u\partial+2u')L_j[u],
 \quad L_j[0]=0\quad(j>0).
$$
For $r=\partial_s\log(D_-/D_+)$,
$$
 -(\log D)''=r^2,\qquad
 \delta\sum_{j=1}^n \tau_j(\partial+2r)L_j[r'-r^2]=s r.
 \tag{2}
$$
Thus the hierarchy member in the usual time is $q(z)=r(\delta z)$.
Every zero has order $l^2$, $1\le l\le n$. For real times the kernel
with $\kappa=1$ is a positive contraction after squaring, strictly
below one in norm at each real cut. At $\rho>1$ a real zero of
order $l^2$ counts exactly $l$ levels.

**⟨1⟩1.** The integral is independent of $b>0$, lies in the class
of P5-RH, and in the real case gives the higher Airy kernel in
P5-CCG (1.1) after squaring and inclusion of the factor $\rho$.

**Proof.** On each fixed line the leading real part is
$-b k^{2n}+O((1+|k|)^{2n-1})$ for $\lambda=b+ik$, uniformly on
compact sets of parameters and of $b>0$. This gives the Schwartz
bounds with any exponential weight and the moment bound by maximizing
$a|k|-b|k|^{2n}/4$. Horizontal joins at large height give line
independence. Composing the two Hankel kernels and reflecting one
integration variable gives, in unshifted $x,y$,
$$
 \frac{\rho}{(2\pi i)^2}\int_R\!\int_L
 \frac{e^{P(\mu)-P(\lambda)-x\mu+y\lambda}}{\mu-\lambda}
 \,d\lambda\,d\mu
$$
with both lines upwards. Reversing the right line changes the
denominator to $\lambda-\mu$, as in the paired contour convention
there. The right ends can be deformed to angles $\pm n\pi/d$
and the left ends reflected. On the connecting right arcs at
radius $R_0$ the leading real part is bounded above by
$-c_b R_0^{d-1}$, since $\delta\cos(d\theta)$ goes from $-1$ to
zero only at the imaginary edge, cut off at real part $b$.
Lower terms cost $O(R_0^{d-2})$, and the reflected exponent on
the left has the same decay. This justifies the deformations.

**⟨1⟩2.** The profile, hierarchy and sign orbit of its finite data
are determined.

**Proof.** Recover $f$ up to sign by P5-HANKEL. By P5-RH (1) at
any fixed $b$, its density is $h(\lambda)=\kappa e^{P(\lambda)}$.
The log derivative identifies a polynomial on the whole line,
hence its degree $2n$ and coefficients $\delta\tau_j$.
Integration with $P(0)=0$ leaves one constant $\kappa$ modulo sign.
For arbitrary data in the P5-HANKEL image this is also a recognition
test. Require the Fourier line hypotheses and the displayed
polynomial form, then Fourier inversion gives (1). For $\kappa=0$
all phases would instead give $D=1$.

**⟨1⟩3.** At any cut off the divisor the marked rank-two problem
has exponential $\exp((P-s\lambda)J/2)$ and right jumps
$I-\kappa E_{12}$ on $R$, $I+\kappa E_{21}$ on $L$, both oriented
upwards. The corresponding Stokes factors are these matrices on
the two upper outward ends and their inverses on the lower ends,
with identity on all other rays, in counterclockwise order.

**Proof.** Use P5-GAUGE with $W=e^{PJ/2}$. Its spectral coefficient
is polynomial. On the deformed contours of ⟨1⟩1 the normalized
frame retains its full expansion, since switching sides in the
exterior regions swept out changes it by an exponentially small
triangular term after removing the phase. The bounding rays may
equally be followed by the curves where $P-s\lambda$ is real with
the same leading directions. These lie in the same decay wedges
asymptotically. The transformed frame is canonical there by
P5-SECTOR. To check its eigenvalue assumption, conjugate (3) of
P5-GAUGE by $\Gamma^{-1}$. The diagonal term is
$(P'-s)J/2$ and the remaining term $\Gamma^{-1}\Gamma_\lambda$
is $O(\lambda^{-2})$. The ordering is by the exponent with the
plus sign first. A counterclockwise crossing of an outward end
goes from minus to plus, and an inward end reverses this.
Under $\lambda=2i\zeta$ the phase becomes $-i\Theta$ as in
P5-CCG (2.26). The upper and lower horizontal contours there are
the images of $L,R$ respectively, both oriented left to right.
Thus this identifies the actual Stokes data, beyond the scalar
right asymptotic. The involution conjugates the frames by $J$.

**⟨1⟩4.** The expansion of a single matrix gives the Lenard
recursion with its integration constants.

> **⟨2⟩1.** Set $X=E_{12}+E_{21}$, $Y=E_{12}-E_{21}$,
> $M=\Gamma J\Gamma^{-1}=\mathsf a J+\mathsf b X+\mathsf c Y$.
> Write the Laurent coefficients of these three scalar functions
> at $\lambda^{-k}$ as $a_k,b_k,c_k$, respectively. Then $b_0=c_0=0$.
> The constant diagonal coefficient is $a_0=1$, and
> $$
> a_k'=-2r c_k,\qquad b_k'=-c_{k+1},\qquad
> c_k'=-b_{k+1}-2r a_k .
> \tag{3}
> $$
>
> **Proof.** Equation (4) of P5-RH gives
> $M_s=[-\lambda J/2+rX,M]$. Use $[J,X]=2Y$,
> $[J,Y]=2X$ and $[X,Y]=-2J$. The expansion and differentiation
> follow from P5-RH ⟨1⟩3. Here and below a Laurent expansion at
> infinity is asymptotic to all finite orders and need not converge.
>
> **⟨2⟩2.** The coefficients $a_{2j+1},b_{2j},c_{2j+1}$ vanish.
> Put $F_j=-b_{2j+1}/2$ and $L_j=(a_{2j}+c_{2j})/2$. Then
> $$
> F_j=(\partial+2r)L_j,\quad
> c_{2j+2}=2 F_j',\quad a_{2j+2}'=-4rF_j',\quad
> F_{j+1}=F_j''+r a_{2j+2}.
> \tag{4}
> $$
>
> **Proof.** The algebraic identity $M^2=I$ reads
> $\mathsf a^2+\mathsf b^2-\mathsf c^2=1$ for the three functions. It determines
> $a_k$ for $k>0$ from lower coefficients because the off-diagonal
> constant coefficients vanish. In succession (3) determines the
> next off-diagonal coefficients, starting with $b_1=-2r,c_1=0$.
> Induction gives the stated parities, and all positive-index
> coefficients are differential polynomials vanishing at $r=0$.
> Adding the first and third relations in (3) gives the first
> identity of (4), and the others follow from (3).
>
> **⟨2⟩QED.** The identities (4) give
> $L_{j+1}'=(\partial-2r)\partial F_j$. Factoring the differential
> operator yields
> $$
> (\partial-2r)\partial(\partial+2r)=
> \partial^3+4(r'-r^2)\partial+2(r'-r^2)' .
> $$
> The recursion therefore gives the stated Lenard polynomials
> evaluated at $r'-r^2$, with zero integration constants by the
> vanishing just proved. Equivalently these identities can be
> read as differential polynomial identities by using (3) and
> $M^2=I$ formally. Their consistency in the diagonal equation
> follows by differentiating $\mathsf a^2+\mathsf b^2-\mathsf c^2=1$ and using the other
> two equations, since the series for $\mathsf a$ is invertible.

**⟨1⟩5.** Equation (2) holds and the signed residues are bounded
in magnitude by $n$.

**Proof.** The spectral coefficient
$\Gamma_\lambda\Gamma^{-1}+(P'-s)M/2$ is polynomial by ⟨1⟩3.
Its entry along $X$ at degree $-1$ vanishes. This reads
$\delta\sum_{j=1}^n\tau_j b_{2j+1}=s b_1$. Use ⟨1⟩4 and
P5-HANKEL (3) to obtain (2), extended meromorphically in $s$.
In (4) each $F_j$ is odd in $r$ and unchanged in form by reflecting
the argument, since $a_{2j+2}$ is even in $r$ and in total derivative
parity by the same coefficient induction. Thus $q(z)=r(\delta z)$
satisfies $\sum\tau_j F_j[q]=zq$.

At a pole put $t=s-s_0$ and $r=l/t+O(1)$. By P5-HANKEL (4),
$l$ is a nonzero integer. Put $D_0=l(l+1)$. From the recursion
$L_j[r'-r^2]=A_j t^{-2j}+O(t^{1-2j})$ with
$$
 A_0=\tfrac12,\quad
 A_{j+1}=\frac{2(2j+1)}{j+1}(j(j+1)-D_0) A_j.
$$
This follows by equating coefficients after differentiation. The
coefficient of $t^{-2n-1}$ in $F_n$ is $2(l-n)A_n$. No lower
term in (2) reaches this order. Hence $l=n$ or
$l(l+1)=j(j+1)$ for some $0\le j<n$, implying $1\le |l|\le n$.

**⟨1⟩6.** The real-weight assertions and the count hold.

**Proof.** For real deformation times and unit $\kappa$, the
full-line transform with kernel $f(x+y)$ is a unitary involution.
Indeed send $b\downarrow0$ against Schwartz tests in the Fourier
formula for $e^{bx} f(x)$. The real part of $P(b+ik)$ is
$-b k^{2n}+O(b(1+|k|)^{2n-2})$ for $0<b\le1$, so the Fourier
side is uniformly bounded. On compact spatial tests the limit
is $f$ itself. This identifies the tempered kernel with multiplier
$e^{P(-i\xi)}$ times reflection in the convention of P5-RH (1).
The multiplier has unit modulus and inverse under reflection,
and conjugating $k$ to $-k$ in (1) shows reality. Translate the
two variables by $s/2$ to obtain the compression. If its norm
were one, compactness would give a nonzero half-line input whose
unitary image has no component below the cut. The image is entire
by (1) and the uniform exponential tail, and cannot vanish on a
real interval. The integral represents this unitary image by
compact approximation and local uniform convergence. Thus
$\|H_{f,s}\|<1$. Apply P5-CROSS to that real unit profile with
$a=\rho>1$ for the claimed count, using (4) of P5-HANKEL and
⟨1⟩5 for its bound.

**⟨1⟩QED.** Steps ⟨1⟩1–3 identify the finite generating data in
both directions with fixed contour signs. Steps ⟨1⟩4–6 give the
nonlinear equation, allowable multiplicities and real count. The
data go beyond unmarked Stokes multipliers, which by ⟨1⟩3 alone
would omit the lower coefficients of the formal exponential.
No claim of a physical edge realization for complex deformation
times is made.
