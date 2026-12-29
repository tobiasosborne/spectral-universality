# P7-SECT · What quantum state survives a rare XXZ edge event?

**Standing.** Proposed. [P7-KRR](../../glossary.md#p7-krr) gives
the fixed-anisotropy rare counting hierarchy and diagonal densities.
This module controls the *operator* on a postselected charge sector,
uniformly also along a vanishing anisotropy outside the crossover
window. It uses [P7-REM](removal.md), [P7-STAT](static.md) and
the contour and trace-norm method of [P7-SAD](saddle.md).

**Inputs.** In [P7-wall](../../glossary.md#p7-wall) take $\nu=1$,
$\ell=(2t)^{1/3}$ and $x=\lfloor4t+s\ell\rfloor$. Use real $s$
in an arbitrary fixed compact set and
$$
 d=2\Delta\in(0,D],\qquad \theta=(d^2\ell)^{-1}\to0
$$
for arbitrary finite $D$. Take the thermodynamic limit first and
then this joint limit. In the following use the carrier and cell maps
of P7-SAD. Superscript $c$ means conjugation by the carrier followed
by the exterior cell isometry, in decreasing coordinates as in
[P7-PAIR](connected.md). Fix any charge $q\ge1$ independent of time.
Put
$$
 \Phi_q(U)=\det_{i,j=1}^q
        [\operatorname{Ai}^{(j-1)}(s+U_i)],\qquad
 M_q=\left[\int_s^\infty \operatorname{Ai}^{(i)}(u)
                          \operatorname{Ai}^{(j)}(u)\,du\right]_{i,j=0}^{q-1}.
$$
For small $u,v$ abbreviate
$$
\begin{aligned}
 w(u)&=i e^{-d^2 u},& z(v)&=-i e^{-d^2 v},\\
 P(u,v)&=p(w(u),z(v))/d,&
 Q(u,v)&=d_1(w(u),z(v))/d^2,\\
 P(u,v)&=e^{-d^2(u+v)}+\tfrac i d(e^{-d^2v}-e^{-d^2u}),&
 Q(u,v)&=(1-e^{-d^2(u+v)})/d^2+P(u,v).
\end{aligned}
$$
Use $p,d_1,f$ of P7-SAD (S). The scalar
$$
 c_q(d)=\det_{0\le i,j<q}
       \big[[u^i v^j]\{P(u,v)Q(u,v)\}^{-1}\big]
 \tag{1}
$$
is positive and continuous on $[0,D]$ by continuation at zero.

**Output.** Uniformly in the stated regime, in trace norm,
$$
 \rho^c_{t,q}=\theta^{q^2}
       \big(c_q(d)|\Phi_q\rangle\langle\Phi_q|+O_1(\theta)\big).
 \tag{2}
$$
In particular $\Pr(N_x=q)=\theta^{q^2}
(c_q(d)\det M_q+O(\theta))$, and the state conditioned on this event
converges with error $O_1(\theta)$ to the **pure** normalized
derivative Slater state $\Phi_q/\sqrt{\det M_q}$ in these coordinates.
For each fixed integer $n\ge1$ this gives
$$
 [\zeta^q] Z_n(\zeta)
   =\theta^{n q^2}\big((c_q(d)\det M_q)^n+O_n(\theta)\big).
 \tag{3}
$$
One has $c_q(0)=1$, $c_1(d)=1$, $c_2(d)=1+d^2$.
The conditional shape is universal, even though its event
probability retains an interaction-dependent amplitude.

## Proof

**⟨1⟩1.** The contour reduction of P7-SAD ⟨1⟩1–2 remains valid
for bounded $d$, through orders $k\le1+\lfloor\log\ell\rfloor$,
with errors smaller than every inverse power of $\ell$.

**Proof.** Write $b>0$ for the vertical line parameter and choose
$0<\beta<b/2$. Use the full oriented boundary of
$$
 |z|<e^{-b/\ell},\qquad
 |z|<e^{-\beta/\ell}|1-dz| .
$$
For large $d$ the second region can be the exterior of a disc.
Include any inner boundary with its induced orientation. The total
length inside the first disc is uniformly bounded, since each
curve is circular or a line with bounded arc length in the unit
disc. In the closure $|1-dz|\ge1/(1+D)$ by the second inequality
and the triangle inequality. Hence all denominator and homology
arguments of P7-SAD apply using the full boundary. In particular
the polynomial loss is at most $\ell^{C k^2}$.

On the additional boundary write $z=e^{-u+i\varphi}$, $u\ge b/\ell$.
The equation $|e^{u-i\varphi}-d|=e^{\beta/\ell}$ gives
$|\sin\varphi|\le e^{-u+\beta/\ell}$ and $u\le \log(D+e^{\beta/\ell})$.
Thus $\sinh u|\sin\varphi|-u\le -c u^2$ uniformly there:
for small $u$ use $\beta/\ell\le u/2$ and the expansion of
$\sinh u\,e^{-u/2}$, and for $u$ bounded away from zero use
$(1-e^{-2u})/2<u$ and compactness. This supplies damping
$e^{-c'\ell}$ after absorbing the bounded-cut cost $O(\ell u)$.
On each outer saddle window
$|1-dz|^2\ge\sin^2\varphi\ge1-O(\ell^{-2+1/8})$ by minimizing
over real $d$. Thus the entire window lies on the outer circle.
Use its Gaussian bound from P7-SAD. All estimates retain the
external position factors of P7-SAD (6).

**⟨1⟩2.** On the windows, define
$$
 F_+(u,v)=f(w(u),w(v))/(-i d),\qquad
 F_-(u,v)=f(z(u),z(v))/(i d).
$$
For $u_i=\theta a_i$, $v_i=\theta b_i$ in the notation of
P7-SAD (3), the exact static amplitude is
$$
 \ell^{-k}\mathcal W_k=
 \theta^k\frac{\prod_{i,j}P(u_i,v_j)}
  {\prod_{i<j}F_+(u_i,u_j) F_-(v_i,v_j)}
 \det_{i,j}\frac{1}{P(u_i,v_j) Q(u_i,v_j)} .
 \tag{4}
$$
For each fixed $k$ it has the expansion
$$
 \theta^{k^2}\big(c_k(d)V(a)V(b)+O_k(\theta (1+R)^{C_k})\big),
 \qquad V(a)=\prod_{i<j}(a_j-a_i),
 \tag{5}
$$
on the restricted windows $R=1+\max_i(|a_i|,|b_i|)\le\theta^{-1/4}$.
The error on the discarded part of the original windows is smaller
than any power of $\theta$ **after integration**.

> **⟨2⟩1.** Formula (4) and its uniform boundedness on the full
> windows follow by substitution into P7-STAT (1).
>
> **Proof.** Each matched $\mathcal W_1/\ell$ equals $\theta/Q$.
> The factors $P,F_\pm$ equal
> $1+O(d\theta R+d^2\theta R)$ and
> $Q=1+\theta(a_i+b_j)+O(d\theta R+d^2\theta R+d^2\theta^2 R^2)$
> on the full windows. Since $d\sqrt\theta=\ell^{-1/2}$,
> $\theta\le1$ eventually and $R=O(\ell^{1/16})$, the errors are
> uniformly small. The leading part of $Q$ has real part at least
> one. Hadamard gives an absolute bound
> $\theta^k C^k k^{k/2}$, even through the order range of ⟨1⟩1,
> since $k^2$ times the near-unit error tends to zero. The Gaussian
> tail beyond $\theta^{-1/4}$ is smaller than every power of
> $\theta$. The earlier discarded arcs of ⟨1⟩1 have the same
> property since $\theta\ge1/(D^2\ell)$.
>
> **⟨2⟩2.** The local determinant has a uniform Taylor expansion
> after division by $V(u)V(v)$.
>
> **Proof.** The factors have removable limits at $d=0$ and all
> equal one at $u=v=0$, so one common polydisc works for $0\le d\le D$.
> Antisymmetry gives both Vandermondes, by holomorphic division
> at each pair of coinciding variables. The constant term after
> division is the determinant of Taylor coefficients (1), by
> multilinearity and collection of the lowest distinct row and
> column degrees. All derivatives on a smaller polydisc are bounded
> uniformly for fixed $k$ by compactness. The remaining scalar
> prefactor in (4), apart from $\theta^k$, equals one at the origin.
>
> **⟨2⟩QED.** The Vandermondes contribute $\theta^{k(k-1)}$.
> Combining ⟨2⟩1–2 proves (5).

**⟨1⟩3.** The constants $c_k(d)$ have the asserted positivity,
continuity and low-order values.

**Proof.** At zero the matrix kernel is $(1+u+v)^{-1}$ and its
normalized Cauchy determinant has leading Vandermonde coefficient
one. At $d>0$ take $u,v$ on the imaginary axis and use
$w=\overline{z}$ at conjugate parameters $u=\bar v$. For a ket
point $z$ near $-i$ on the unit circle put
$\alpha(z)=d/2-1/z$, $\beta(z)=d-1/z$.
Locally $\Re\alpha>0$, $|\beta|>1$. The Gram vectors
$$
 g_j(t;z)=d^{3/2} z^{-2} e^{-t\alpha(z)} \beta(z)^{-j},
 \qquad t\ge0,\quad j=1,2,\ldots
$$
in the direct sum of $L^2(dt)$ spaces give exactly $1/(P Q)$.
Indeed $p(w,z)=wz(d-1/w-1/z)$ and
$d_1(w,z)=wz((d-1/w)(d-1/z)-1)$. Integrate the exponential and
sum the geometric series to get $d^3/(p d_1)$, also analytically
on a neighborhood in independent variables. Thus (1) is the Gram
determinant of the Taylor vectors at $v=0$. They are independent
already on $j=1$, since each successive derivative introduces a
nonzero new top power of $t$ from $\alpha'(z)z'(0)\ne0$.
This argument uses the Gram structure in P7-KRR (5.65)–(5.68)
with the present local variable. Continuity follows from ⟨1⟩2.
At order two the mixed log derivative at zero of $1/(P Q)$ is
$1+d^2$: explicitly $P_u=-d^2+i d$, $P_v=-d^2-i d$,
$P_{uv}=d^4$, $Q_u=1+P_u$, $Q_v=1+P_v$,
$Q_{uv}=d^4-d^2$. Substitute into
$P_uP_v-P_{uv}+Q_uQ_v-Q_{uv}$.

**⟨1⟩4.** For $q+m=k$ fixed, the leading term of the embedded
$C_{q,m}$ after division by $\theta^{k^2}$ is the integral over
ordered common $Y$ of the outer product of
$\Phi_k((X,Y))$ with $\Phi_k((X',Y))$, times $c_k(d)$, with trace
norm error $O_k(\theta)$.

**Proof.** Use P7-SAD (6) and ⟨1⟩5 with (5). Integrating one
Vandermonde against the vertical exponentials gives the determinant
of the Airy derivatives with column signs $(-1)^j$ for degrees
$j=0,\ldots,k-1$ by differentiating the Airy formula. The two
overall signs cancel. The scalar propagation error is
$O_k(\ell^{-1})$ in the integrated trace norm, hence $O_k(\theta)$.
The Taylor errors of (5) are controlled there by the same Gaussian
and rank-one norms. For the leading product, if two rounded positions
in one external list or the common list coincide, its determinant
vanishes. Thus in passing to the cell embedding one can integrate
over the full ordered chambers with every coordinate rounded down,
without a same-cell exclusion cost. Replacing rounded by continuous
exponentials in the contour factors costs $O_k(\ell^{-1})$ by
the derivative bound as in P7-PAIR ⟨1⟩3. These bounds are on
absolute operator norms integrated in the common coordinates,
using the trace norm on the resulting external matrix.

**⟨1⟩QED.** At $m=0$ step ⟨1⟩4 is (2) for the unprojected block.
By P7-REM (1) the error from the tail projector is at most
$\operatorname{Tr}C_{q,1}=O_q(\theta^{(q+1)^2})$ by ⟨1⟩4.
The squared norm of $\Phi_q$ on the ordered chamber is $\det M_q$
by expansion of its square and integration. This is strictly positive
since the Airy derivatives are independent by their distinct leading
powers after division by the Airy function at positive infinity.
For example differentiate the contour or use the Airy equation
recurrence and [P7-Ai](../../glossary.md#p7-ai).
This positivity and ⟨1⟩3 are uniform on the compact parameter sets.
Take the trace, divide by the event probability, and telescope the
fixed powers for (3). No finite-time Wick property has been used.
