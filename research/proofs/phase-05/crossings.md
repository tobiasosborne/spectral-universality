# P5-CROSS · How many levels meet at a multiple Hankel zero?

[Register](../../dag.md) · [Hankel inverse](hankel.md) · Proposed

**Inputs.** Let $f$ be real on the real axis in
[P5-HANKEL](hankel.md), with its additive Hankel operators $H_s$.
Fix any $a>0$. Use $B_s=\sqrt a H_s$ with positive square root,
$D_\pm=\det(I\pm B_s)$, $D=D_-D_+$ and
$r=(\log(D_-/D_+))'$. These are (2) of P5-HANKEL for profile
$\sqrt a f$. Use [P5-FRED](../../glossary.md#p5-fred) for trace
ideals and ordinary determinants. No simplicity or nonvanishing
boundary-value assumption is made.

**Output.** For every real zero $p$ put
$m=\dim\ker(I-aH_p^2)$. There is an orthonormal real basis of this
space with boundary vanishing orders $j=0,\ldots,m-1$ and respective
$B_p$ eigenvalues $\epsilon(-1)^j$, for a sign $\epsilon$. Then
$$
 \operatorname{ord}_p D=m^2,\qquad
 \operatorname{Res}_p r=(-1)^{m-1}\epsilon m .
 \tag{1}
$$
In particular for all real $s$
$$
 \#\{\lambda_j(H_s^2)>1/a\}
 =\sum_{\substack{p>s\\D(p)=0,\ p\in\mathbb R}}
       |\operatorname{Res}_p r|
 =\sum_{\substack{p>s\\D(p)=0,\ p\in\mathbb R}}
       \sqrt{\operatorname{ord}_p D}.
 \tag{2}
$$
The left count includes multiplicities. At equality the crossing is
excluded on both sides. No conclusion that all crossings are simple
is built into the formula.

**⟨1⟩1.** At most one of the two eigenspaces of $B=B_p$ for eigenvalues
$\pm1$ can contain a vector nonzero at the boundary. Differentiating
an eigenfunction zero at the boundary gives an eigenfunction of the
opposite sign.

**Proof.** Each such eigenfunction $v$ is entire in the spatial
variable, by its integral equation, Cauchy's inequality and (1)
of P5-HANKEL. It and its fixed derivatives decay exponentially on
the real right tail. For $Bv=\eta v$, integration by parts gives
$$
 (\eta I+B)v'=-\sqrt a\, f_p\, v(0).
 \tag{3}
$$
Pair with a real eigenvector $w$ for $-\eta$. The left side vanishes,
and $\sqrt a(f_p,w)=(Bw)(0)=-\eta w(0)$. Thus $v(0)w(0)=0$.
When $v(0)=0$, (3) gives the derivative assertion. The derivative
cannot vanish identically for a nonzero decaying function.

**⟨1⟩2.** The boundary orders and signs are as in the output.

**Proof.** The two eigenspaces have finite dimension by compactness.
On either one the subspaces vanishing through increasing jets decrease
to zero by analyticity and hence eventually vanish. Let $k$ be the
largest vanishing order among individual eigenvectors of either sign.
Successive derivatives as in ⟨1⟩1 yield every order down to zero,
with alternating signs. Any eigenvector of order $j$ must have sign
$\epsilon(-1)^j$ by its $j$th derivative and ⟨1⟩1. Within each
eigenspace the available jet quotients at a fixed order have dimension
at most one since evaluation is scalar. Thus these $k+1$ functions
span both eigenspaces. They are the full kernel by self-adjointness.
Orthogonalize in descending order, affecting only higher terms of
each vanishing expansion apart from a nonzero constant scaling.
This gives $k=m-1$.

**⟨1⟩3.** For $\eta=\pm1$ let $J_\eta$ be the set of orders of sign
$\eta$. With $v_j(x)=c_j x^j+O(x^{j+1})$ in the basis of ⟨1⟩2 and
$P$ projection onto that eigenspace, $Q_0=I-P$, as $t\downarrow0$
$$
 \begin{split}
 \det(I-\eta B_{p+2t})={}&
 \det\nolimits_{Q_0}(I-\eta Q_0 B Q_0)
 \left(\prod_{j\in J_\eta} c_j^2\right)
 \det\left[\frac1{i+j+1}\right]_{i,j\in J_\eta}\\
 &{}\cdot t^{\sum_{j\in J_\eta}(2j+1)}(1+o(1)).
 \end{split}
 \tag{4}
$$
Empty products and determinants are one.

> **⟨2⟩1.** This determinant equals
> $\det(I-\eta B+\eta B E_t)$, where $E_t$ is multiplication
> by $\mathbf1_{[0,t]}$.
>
> **Proof.** Translating $x,y$ simultaneously by $t$ compresses
> $B$ to $[t,\infty)$. In the splitting at $t$ the operator
> $B(I-E_t)$ is block triangular with this compression and a zero
> diagonal block. Apply the ordinary trace-class product or finite
> compression followed by trace-norm convergence.
>
> **⟨2⟩2.** The $Q_0$ block is invertible for small $t$, and its
> determinant tends to the first nonzero factor of (4). In the
> Schur complement on $P$, entry $i,j$ is
> $$
> t^{i+j+1}\left(\frac{c_i c_j}{i+j+1}+o(1)\right).
> $$
>
> **Proof.** The perturbation $B E_t$ tends to zero in trace norm
> by finite-rank approximation and strong convergence of $E_t$.
> At zero the restriction of $I-\eta B$ to $Q_0$ is invertible.
> The direct $P$ entries are $\int_0^t v_i v_j$ since
> $\eta B v_i=v_i$. The off-diagonal row norm is at most
> $\|E_t v_i\|=O(t^{i+1/2})$. The corresponding column norm is
> at most $\|B E_t v_j\|=O(t^{j+1})$ since
> $\|B(\cdot,x)\|_2$ is bounded near zero. The inverse of the
> $Q_0$ block stays bounded, so the Schur correction is of strictly
> higher order.
>
> **⟨2⟩QED.** The Schur determinant factorization follows from
> block elimination by identity plus finite-rank strictly triangular
> operators. Extract $t^{i+1/2}$ and $t^{j+1/2}$ from rows and
> columns. The remaining Hilbert minor is positive definite as the
> Gram matrix of distinct monomials on $[0,1]$. This proves (4)
> with a nonzero coefficient.

**⟨1⟩4.** Formula (1) holds.

**Proof.** Analyticity in the cut makes the one-sided leading powers
in (4) the full complex zero orders, unchanged by the factor two in
the cut displacement. Sum them for $D$, giving
$\sum_{j=0}^{m-1}(2j+1)=m^2$. Subtract them for the log ratio,
giving $\epsilon\sum_{j=0}^{m-1}(-1)^j(2j+1)=(-1)^{m-1}\epsilon m$.

**⟨1⟩5.** Each ordered eigenvalue above threshold at $s$ crosses
exactly once to its right.

**Proof.** The derivative of $H_s^2$ is $-f_s\otimes f_s^{\mathsf T}$
by P5-HANKEL ⟨1⟩3. It is negative semidefinite for real $f,s$.
The ordered eigenvalues are continuous and nonincreasing by norm
continuity and min–max. They tend to zero by the tail norm estimate
there. A plateau at $1/a$ would make the entire $D$ vanish on an
interval, impossible by its right limit. Thus a level equal at
$s$ never meets the threshold again to the right, and each higher
level has a unique crossing by continuity. Only finitely many levels
at a fixed cut can exceed the positive threshold.

**⟨1⟩QED.** Steps ⟨1⟩1–4 give the exact cost and signs of a
simultaneous crossing. Counting the indices in ⟨1⟩5 proves (2).
For [edge](../../glossary.md#edge) take $a=1+e^E$. When the
Painlevé II equation forces unit residues, the weights on the
right are one, as in [A1](../airy.md). The proof of (2) uses no
nonlinear equation. For complex profiles transpose symmetry alone
does not justify the real spectral count or the positive Gram step.
