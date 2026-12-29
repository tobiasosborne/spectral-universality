# P5-PII · Can unlabelled poles recover Painlevé I and II, including the parameter?

[Register](../../dag.md) · [Polar interpolation](polar.md) · Proposed

**Inputs.** In a fixed complex coordinate $z$, supply the pole set
$\mathcal P$, with no residues, of a meromorphic solution on the
plane of one specified equation
$$
 \mathrm{I}:\ y''=6y^2+z,\qquad
 \mathrm{II}:\ q''=2q^3+zq+\alpha,\qquad \alpha\in\mathbb C .
$$
In II even $\alpha$ may be unknown. Use
[P5-STEIN](../../glossary.md#p5-stein) §2.1, Remark 2.1 and §2.3(a)
for transcendental solutions and [P5-POLAR](polar.md). The I
partial-fraction principle is already in
[P5-HZ](../../glossary.md#p5-hz), (16), (23). Use
[P5-DIV](divisor.md) ⟨1⟩5 only for marked asymptotic ratios. Fix a
regular $z_0$ to normalize a scalar.

**Output.** The set determines $y$ in I. In II it determines the
pair $(q,\alpha)$ modulo exactly
$(q,\alpha)\mapsto(-q,-\alpha)$. For fixed nonzero $\alpha$ there
is no sign freedom. Each inverse gives a finite test of the remaining
polynomial coefficients using the **full** pole sum, and a range
test by the differential equation. It gives the scalar
$\mathcal T(z_0)=1$ in the following Hamiltonian conventions
$$
 H_{\rm I}=\tfrac12(y')^2-2y^3-zy,\qquad
 H_{\rm II}=(q')^2-q^4-zq^2-2\alpha q,\qquad
 \mathcal T'/\mathcal T=H .
 \tag{1}
$$
This specifies a scalar convention even when a different Hamiltonian
or tau power is used in a Lax representation.

**⟨1⟩1.** Put $w=z-p$ at a pole. The expansions are
$$
 \begin{aligned}
 y&=w^{-2}-\tfrac p{10}w^2-\tfrac16 w^3+h_p w^4+O(w^5),\\
 q&=\epsilon_p w^{-1}-\tfrac{\epsilon_p p}{6}w
     -\tfrac{\alpha+\epsilon_p}{4}w^2+b_p w^3+O(w^4),
 \quad\epsilon_p\in\{1,-1\}.
 \end{aligned}
 \tag{2}
$$

**Proof.** The highest pole orders in the equations force respectively
a double pole with coefficient one and a simple pole of residue
$\epsilon_p$. Substituting Laurent series, the multiplier of a new
coefficient at power $j$ in the equation at power $j-2$ is
$j(j-1)-12$ in I and $j(j-1)-6$ in II. The lower coefficients give
(2) and the free slots are $4$ and $3$ respectively, in agreement
with P5-STEIN (2). In particular $U=y$ or $U=q^2$ has double poles with
coefficient one and no simple term. The regular constant at $p$ is
$0$ or $-p/3$ respectively, and for II the linear coefficient is
$-(1+\epsilon_p\alpha)/2$.

**⟨1⟩2.** For infinitely many poles, the following algorithm recovers
$U$.

**Proof.** Apply P5-POLAR (1) with $c_p=1$ and the table
$$
 \begin{array}{c|ccccc|c}
 U&\lambda&\gamma&\rho&\ell&k&\deg P\ \text{at most}\\ \hline
 y&1/4&1/2&5/2&2&1&0\\
 q^2&1/2&1&3&2&2&1 .
 \end{array}
$$
The disjointness and off-disc bounds are exactly those of P5-STEIN
after squaring in II. At one pole in I, or any two distinct poles in
II, subtract the regular constant of the computed series from the
constant in ⟨1⟩1. The resulting values determine $P$ by interpolation.
If $\alpha=0$ is specified, one pole in II suffices for this step
by using the regular linear coefficient $-1/2$ as well.

**⟨1⟩3.** For finitely many poles, I is impossible and in II
$$
 q^2(z)=\sum_{p\in\mathcal P}(z-p)^{-2},\qquad
 \#\mathcal P=\alpha^2 .
 \tag{3}
$$

**Proof.** A transcendental solution with finitely many poles would
be polynomially bounded at infinity by P5-STEIN §2.1, hence rational
by removing its principal parts. In I a rational dominant power
$z^j$ with integer $j\ge1$ leaves the square term unbalanced,
and for $j\le0$ the term $z$ is unbalanced. For a nonzero rational
II solution a power $j\ge1$ leaves the cube unbalanced, and $j=0$
leaves $zq$ unbalanced. Thus $q=O(1/z)$ with coefficient $-\alpha$
at $z^{-1}$. Subtract the indicated principal parts from $q^2$.
The difference is entire and vanishes at infinity. Compare coefficients
of $z^{-2}$. The zero solution gives the empty set and $\alpha=0$.

**⟨1⟩4.** In II there are exactly the stated possibilities for
$(q,\alpha)$. All free pole coefficients are computable.

**Proof.** If $U$ is nonzero, its meromorphic square roots on the
plane are opposite. Their existence is equivalent to even orders at
all zeros and poles, by exponentiating $\tfrac12\int U'/U$ with
one initial square root. Evaluate $q''-2q^3-zq$ for either choice.
It must be constant and equals the corresponding $\alpha$. Opposite
choices negate it. For $U=0$ use ⟨1⟩3. From (2) and P5-POLAR (2),
$$
 h_p=5\sum_{a\ne p}(p-a)^{-6},\qquad
 2\epsilon_p b_p+\frac{p^2}{36}
 =3\sum_{a\ne p}(p-a)^{-4}.
 \tag{4}
$$
These are absolutely convergent. In the rational case expand (3)
directly. The omitted-sum bounds of P5-POLAR (3) at fixed centre
are $O(R^{-7/2})$ and $O(R^{-1})$ respectively with its tail constants.
For a candidate infinite set require the geometric count for convergence,
perform ⟨1⟩2 and test the equation in I or the square-root and
constant tests in II. The prescribed double poles survive the
polynomial addition. Thus success is sufficient as well as necessary.
For finite sets use ⟨1⟩3 and the same equation tests.

**⟨1⟩5.** The normalized scalar from (1) is entire with simple zeros
exactly at $\mathcal P$, and is determined even without a sign choice.

**Proof.** Differentiation gives $H'=-U$. Thus $H$ has residue one
and only a simple pole at each $p$ by ⟨1⟩1. Exponentiate the integral
from $z_0$ to $z$ off the poles. The periods are in $2\pi i\mathbb Z$
by the residue theorem and the local extensions have order one.
Equation (1) is invariant under the simultaneous sign change. The
fixed Hamiltonian removes the otherwise invisible linear exponential
in integrating $-(\log\mathcal T)''=U$. Given marked models and
their asymptotic hypotheses use P5-DIV (3) for connection ratios.

**⟨1⟩QED.** Steps ⟨1⟩1–4 reconstruct the meromorphic solution and the
II parameter orbit, including empty and finite pole sets. Step ⟨1⟩5
gives the reverse scalar convention. The full zero divisor of this
scalar can equivalently serve as input. A partial set of real poles
in [A1](../airy.md) is not that input. No choice of spectral-plane
sectors is implicit in this theorem.
