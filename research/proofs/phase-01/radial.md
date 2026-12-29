# P1-RADIAL · Can a microscopic end select the vacuum without exact scale invariance?

[Register](../../dag.md#p1-radial) · Proposed

**Inputs.** Fix one junction and cycle length $\ell\ge1$ for
[P1-LOCAL](local.md), step 1. Suppress the junction and $N$.
Take a factorization of its finite end tensor from the centre out,
with intermediate complex spaces $V_j$, $0\le j\le r$, a vector
$a\in V_0$, matrices $T_{j,x,y}:V_{j-1}\to V_j$ for $1\le j\le r$
and covectors $O_{u,x,y}\in V_r^*$ linear in the auxiliary input $u$.
In product bases on the two ends,

$$
 (E u)_{{\bf x},{\bf y}}=
 O_{u,x_{r+1},y_{r+1}}T_{r,x_r,y_r}\cdots T_{1,x_1,y_1}a .
$$

Local end isometries, trivial physical legs, grouping several layers
into one and a finite region absorbed into the initial vector of the
**doubled** calculation are allowed. The data are a factorization of
a single tensor, independent of any three-arc overlap.

Set $U_j=(\overline{V_j}\otimes V_j)^{\otimes\ell}$, with chosen
Hilbert norms and unit reference vectors $e_j$. Test the matrices

$$
 S_j^{\rm raw}=\sum_{\mathbf x,\mathbf y}
 \bigotimes_{t=1}^{\ell}
  \left(\overline{T_{j,x_t,y_{t+1}}}\otimes T_{j,x_t,y_t}\right)
   :U_{j-1}\longrightarrow U_j,\qquad y_{\ell+1}=y_1.           \tag{1}
$$

The labels in the sum refer to this layer alone. The terminal map
$O:U_r\to\mathcal B(K_p^{\otimes\ell})$ has matrix element on a
product bra $\mathbf b$ and ket $\mathbf u$ given by the same sum using
$\overline{O_{b_t,x_t,y_{t+1}}}\otimes O_{u_t,x_t,y_t}$.
The initial vector $v_0$ is $(\bar a\otimes a)^{\otimes\ell}$ or
the result of contracting a specified inner region as in (1).

The following are sufficient numerical inequalities. They refer solely
to one cyclic array of local layers. “Vacuum” here names the line to
be matched to an ordinary continuum collar by the terminal test.

* Decompose $U_j=\mathbb C e_j\oplus e_j^\perp$ orthogonally. Take
  $v_0=\alpha_0(e_0+y_0)$ with $\alpha_0\ne0$, $y_0\perp e_0$,
  $\|y_0\|\le B_0$ for some $B_0>0$. For positive $s_j$ require
  $$
  S_j=S_j^{\rm raw}/s_j=
    \begin{pmatrix}1+a_j& b_j\\ d_j&D_j\end{pmatrix},
  \quad |a_j|,\|b_j\|,\|d_j\|\le\delta_j\le\delta_*,
  \quad \|D_j\|\le q<1 .
  $$
  Put $\beta=(1+B_0)\delta_*<1/2$, require $q<1-\beta$ and
  $\delta_*\le B_0(1-\beta-q)$. Bounds can vary with $\ell$.
* For a positive scalar $s_{\rm out}$ put $O'=O/s_{\rm out}$ and
  assume $\|O'\|\le M$. Compare $O'e_r$ to a specified bounded operator
  $J^\circ$ on the external auxiliary legs. A local phase test uses
  one unit $u$ with
  $d=\langle u^{\otimes\ell},J^\circ u^{\otimes\ell}\rangle>0$
  real. A separate determination of the phase can replace this test.
  The comparison and $u$ use the same leg identifications.

No external result is needed for the finite-dimensional part. For the
continuum specialization use [circle](../../glossary.md#circle) and the
cylinder convention of [P1-BR2](../../glossary.md#p1-br2), (B.23),
as an explicit additional hypothesis.

**Output.** Compute
$v_j=S_j v_{j-1}=\alpha_j(e_j+y_j)$ with $y_j\perp e_j$. Then
$\alpha_j\ne0$ and positive
$\lambda_{p,\ell}=s_{\rm out}|\alpha_r|\prod_{j=1}^r s_j$ is
admissible in P1-LOCAL with

$$
\begin{aligned}
 \|y_r\|&\le h_r:=
  \left(\frac{q}{1-\beta}\right)^r\|y_0\|
   +\frac{1}{1-\beta}\sum_{j=1}^r
   \left(\frac q{1-\beta}\right)^{r-j}\delta_j,\\
 \left|\log\frac{|\alpha_r|}{|\alpha_0|}\right|
  &\le 2(1+B_0)\sum_{j=1}^r\delta_j .                            \tag{2}
\end{aligned}
$$

In particular the normalized test has norm $\le M(1+B_0)$.
If $M,B_0$ are bounded uniformly with $q/(1-\beta)$
bounded away from one, $r\to\infty$ and errors tend to zero in
every fixed number of last layers, then $h_r\to0$. Bounded weak
operator convergence $O'e_r\to J^\circ$ then gives the same
convergence for $J_{p,\ell}$ at fixed $d>0$. The finite estimate is in step 4.

**⟨1⟩1.** The unscaled test $\lambda_{p,\ell}J_{p,\ell}$ is
$O S_r^{\rm raw}\cdots S_1^{\rm raw}v_0$.

**Proof.** Substitute the matrix product for $E$ in P1-LOCAL step 1.
The pair $x_t,y_{t+1}$ in the bra and $x_t,y_t$ in the ket occurs
independently at each layer. Summing from the centre out gives (1)
and the terminal rule. No symmetry of the matrices has been imposed.

**⟨1⟩2.** The bounds (2) hold and $\|y_j\|\le B_0$ throughout.

**Proof.** If the bound holds at $j-1$, put
$z_j=1+a_j+b_j y_{j-1}$. Then
$|z_j-1|\le(1+B_0)\delta_j\le\beta$,
$\alpha_j=\alpha_{j-1}z_j\ne0$ and
$y_j=(d_j+D_j y_{j-1})/z_j$. Thus
$\|y_j\|\le(\delta_j+q\|y_{j-1}\|)/(1-\beta)\le B_0$.
Iterate this recursion and sum
$|\log|z_j||\le2(1+B_0)\delta_j$.
For the asserted limit split the sum at the last $k$ terms.
The earlier contribution is bounded by a constant times a geometric
tail in $k$. Take limits first at fixed $k$, then send $k$ to infinity.

**⟨1⟩3.** For $\xi=\alpha_r/|\alpha_r|$ and
$b_* = |\langle u^{\otimes\ell}, (O'e_r-J^\circ)u^{\otimes\ell}\rangle|
+Mh_r$, one has $|\xi-1|\le 2 b_*/d$.

**Proof.** By steps 1–2,
$J_{p,\ell}=\xi O'(e_r+y_r)$, giving the norm assertion. Its all-equal
diagonal entry is nonnegative real by P1-LOCAL step 1. It is within
$b_*$ of $\xi d$, so its distance to $d$ is at most $b_*$ by the
reverse triangle inequality. Add the distances. This controls the
scalar multiplying the whole operator. It does not erase the phases
of mixed entries.

**⟨1⟩4.** For every orthogonal projection $Q$ on $K_p^{\otimes\ell}$,

$$
 \|Q(J_{p,\ell}-J^\circ)Q\|
 \le \|Q(O'e_r-J^\circ)Q\|+Mh_r+2b_* \|J^\circ\|/d.              \tag{3}
$$

**Proof.** Write the difference as
$\xi(O'e_r-J^\circ)+\xi O'y_r+(\xi-1)J^\circ$. Use steps 2–3.
The same decomposition works for matrix elements. With a phase
bound from another test use that bound in place of $2b_*/d$.

**⟨1⟩5.** Suppose layers for all lengths at the same end use
$s_{j,\ell}=b_j'{}^\ell \exp(c t_j/(12\ell))$ with common positive
$b_j'$, log-widths $t_j>0$ and $T=\sum_j t_j$. Then

$$
 \frac{\lambda_{p,\ell}}{\lambda_{p,1}^{\ell}}
 =
 \frac{s_{{\rm out},\ell}|\alpha_{r,\ell}|}
      {(s_{{\rm out},1}|\alpha_{r,1}|)^\ell}\,e^{-x_\ell T}.
                                                                    \tag{4}
$$

Uniformly summable layer errors keep the prefactor between positive
constants if so bounded at $r=0$ with the same outer factors. Sums
$o(T)$ instead allow subexponential drift.

**Proof.** Divide the two products. The common factors cancel,
$c/(12\ell)-\ell c/12=-x_\ell$, and (2) bounds each change in log
magnitude. With exact heat steps $e^{-t_j D/\ell}$ after division,
where $D=H+c/12$, the off-vacuum bound is
$e^{-\Delta_*t_j/\ell}$ for any gap $\Delta_*>0$ below or equal to
the first positive dimension. Such a gap exists by the heat bound and
simple vacuum, with arbitrary positive gap for a one-dimensional space.
The product gives $h_r=e^{-\Delta_*T/\ell}\|y_0\|$ as a valid bound
by direct iteration with variable $q_j$, even for small individual
$t_j$. A rotation commuting with $D$ and fixing the vacuum is harmless.

**⟨1⟩QED.** Steps 1–4 prove the test and its limits, and step 5 proves
the ultraviolet normalization under its additional scale hypothesis.
Apply separately at every length occurring in the word. At growing
length or with a moving terminal tensor check (2)–(3) quantitatively.

## What must be tested

A gap measured only in eigenvalues of nonnormal layer matrices does
not give the bound on $D_j$. A change of Hilbert norms to achieve it
must also preserve the initial and terminal estimates. Even if every
$\delta_j$ is zero, the initial projection can vanish, or the terminal
vector can correspond to a decorated boundary. The argument requires
neither positivity of the layer entries nor free-particle factorization.
It does require these estimates on *one end*, including how this end
is identified with the exterior at finite scale.
