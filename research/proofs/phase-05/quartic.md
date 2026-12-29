# P5-QUART · Which radial quartic oscillators carry one Painlevé II spectrum?

[Register](../../dag.md) · [Marked II system](flaschka-newell.md) · Proposed

**Inputs.** Use the exact $\lambda$ coordinate, sectors, bases, right
jumps and sign orbit of [P5-FN](flaschka-newell.md). Let $\mathcal P$
be a full Painlevé II pole set as in [P5-PII](painleve-i-ii.md),
possibly finite. Compare [P5-BCG](../../glossary.md) §2 for a
different pole reduction using the Jimbo–Miwa system. Here the
Flaschka–Newell system is reduced directly, including the origin
flag. Use [P5-SECTOR](sectors.md), [P5-LEVELT](levelt.md) and
[P5-SHIM](../../glossary.md), Theorem 1.1, for global meromorphic
continuation of II. Choose any $p\in\mathcal P$, write $U=q^2$ and set
$$
 \nu_p=-1-2[(z-p)^1]U,\qquad
 C_p=\frac{p^2}{3}-60\sum_{b\in\mathcal P,\ b\ne p}(p-b)^{-4}.
 \tag{1}
$$
Neither signed residues nor a connection constant enter (1).

**Output.** For arbitrary $(p,\nu,C)\in\mathbb C^3$ define the scalar
spectral equation
$$
 \phi_{\lambda\lambda}=
 \left(-16\lambda^4-8p\lambda^2+C+
           \frac{\nu(\nu-1)}{\lambda^2}\right)\phi .
 \tag{2}
$$
Give its two ordered solutions in each sector the respective asymptotics
$$
 \lambda^{-1}(1+O(\lambda^{-1}))e^{\pm Q(\lambda,p)},\qquad
 Q(\lambda,z)=-i(4\lambda^3/3+z\lambda).
 \tag{3}
$$
Take the constant right transitions between those pairs. Keep the
**label** $\nu$, since the scalar potential alone confuses $\nu$ and
$1-\nu$. Record the regular singular data in the following convention.

* For the II list use exponents $\pm\nu$ and monodromy inverse to
  the ordered product of the jumps. When a line must be specified
  because $2\nu$ is a nonzero integer and the monodromy is scalar,
  use the line of the larger scalar exponent among $\nu,1-\nu$
  in (2), expressed in sector-zero solution coordinates. The case
  $\nu=1/2$ with scalar monodromy is impossible.
* Pass to the simultaneous sign orbit of P5-FN. Denote the resulting
  data by $\mathcal S(p,\nu,C)$.

For any admissible II list $\mathfrak s$ modulo sign, with pole set
$\mathcal P$ of its solution,
$$
 \{(p,\nu,C):\mathcal S(p,\nu,C)=\mathfrak s\}
   =\{(p,\nu_p,C_p):p\in\mathcal P\}.
 \tag{4}
$$
Thus the entire fibre of this linear spectral problem is a graph
over the pole sites, with accessory constant given by the other sites.
The empty pole set gives the empty fibre. No closure or large-pole
limit is taken.

**⟨1⟩1.** At the selected pole use the signed representative of II
of residue $+1$. Its parameter is $\nu_p$. For $V=q^2+q'$ one has
$$
 V(p)=-p/2,\qquad V'(p)=-1-\nu_p,\qquad -4V''(p)=C_p .
 \tag{5}
$$

**Proof.** In P5-PII (2) change signs of both $q,\alpha$ if needed,
so $\nu_p=\epsilon_p\alpha$ by the linear term in $U$. In the new
representative write $b_*$ for the cubic Laurent coefficient. Then
$V$ is regular with quadratic coefficient $p^2/36+5b_*$, and
$2b_*+p^2/36=3\sum_{b\ne p}(p-b)^{-4}$ by P5-PII (4). This gives
(5), including the numerical factors in (1).

**⟨1⟩2.** Conversely every $p,\nu,C$ gives exactly one meromorphic
II solution of parameter $\nu$, residue $+1$ at $p$ and
$-4V''(p)=C$.

**Proof.** Put $s_0=-1-2\nu$ and solve the regular polynomial initial
problem
$$
 u'=1-Vu^2,\qquad T'=V(s_0+2uT),\qquad
 V=\tfrac12\big(u(s_0+uT)-z\big),\qquad u(p)=0,\quad T(p)=-C/4.
 \tag{6}
$$
Differentiation gives $V'=s_0+uT+\nu$, $V''(p)=T(p)$.
Since $u'(p)=1$, $q=1/u$ has residue $+1$ and satisfies
$q'=V-q^2$, $V'=(2V+z)q+\nu$, hence II. P5-SHIM extends this
solution from any nearby regular point meromorphically to the plane.
Conversely for such a pole, $u=1/q$ and
$T=((2V+z)/u-s_0)/u$ are regular by the first two relations of
(5), and satisfy (6). This proves uniqueness.

**⟨1⟩3.** In the signed system of ⟨1⟩2 the spectral reduction at the
pole is exactly (2).

> **⟨2⟩1.** For an arbitrary column of a P5-FN frame put $f$ equal
> to the sum of its entries and $g$ to their difference. At regular
> times one has
> $$
> f_z=q f-i\lambda g,\qquad g_z=-qg-i\lambda f,\qquad
> f_{zz}=(V-\lambda^2)f ,
> $$
> $$
> f_\lambda=-\frac{V'}{\lambda}f+
>        \left(4\lambda+\frac{z+2V}{\lambda}\right)f_z .
> \tag{7}
> $$
>
> **Proof.** The time equations are direct sums and differences of
> P5-FN (1). In the spectral equation the first row in this basis is
> $(4\lambda q-\nu/\lambda,-i(4\lambda^2+z+2V))$.
> Eliminate $g$ and use $V'=(z+2V)q+\nu$.
>
> **⟨2⟩2.** The rows $(f,f_z)$ for the two columns form a fundamental
> matrix through $z=p$ whenever $\lambda\ne0$.
>
> **Proof.** The time equation for $f$ in (7) is regular there. This
> gives holomorphic continuation jointly with $\lambda$ away from
> zero on the fixed lifts. At regular times the determinant of these
> rows is $2i\lambda$ by P5-SECTOR and the row operations. The
> scalar time equation preserves it.
>
> **⟨2⟩3.** At $p$, writing $v=f_z$ there, the $\lambda$ system is
> $$
> f_\lambda=\frac{\nu+1}{\lambda}f+4\lambda v,\qquad
> v_\lambda=
> \left(\frac{C}{4\lambda}-2p\lambda-4\lambda^3\right)f
> -\frac{\nu}{\lambda}v .
> \tag{8}
> $$
>
> **Proof.** Differentiate (7) in time, use $f_{zz}$ there, and
> specialize with (5). In particular $z+2V=0$ at the pole.
>
> **⟨2⟩QED.** Eliminate $v$ and substitute $f=\lambda\phi$ in
> (8). This gives (2). The map to a scalar solution with derivative
> is invertible for $\lambda\ne0$ since
> $v=(\lambda\phi_\lambda-\nu\phi)/(4\lambda)$.
> The $\lambda$-Wronskian of the resulting pair is $8i$.

**⟨1⟩4.** This construction preserves precisely the normalization
(3) and hence the right Stokes matrices.

**Proof.** On a small circle in time around $p$ with no other poles,
the frames of P5-FN have the uniform estimates of P5-SECTOR. To
use the same exterior sectors for every point of the circle, first
take closed interior subsectors of the limiting angular sectors.
Near their common bounding direction, the actual curves
$\operatorname{Im}Q=0$ move with $z$. In a fixed narrow angular
neighbourhood of such a direction,
$|\operatorname{Re}Q|\ge c|\lambda|^3$ with fixed sign for large
$|\lambda|$, uniformly for bounded $z$. Continue one frame a short
distance into the neighbouring sector by its constant triangular
jump. Conjugation of the jump or its inverse by $e^{QJ}$ differs from
identity by $O(e^{-2c|\lambda|^3})$ there, by the triangular directions
of P5-SECTOR. Hence both continued frames retain the same bounds
through this neighbourhood. This covers the closed sectors at $p$.

For each column the product $f(\lambda,z)e^{\mp Q(\lambda,z)}$
is holomorphic in time through $p$ by ⟨1⟩3 and equals $1+O(1/\lambda)$
on the small circle. The maximum principle gives that estimate at $p$.
Divide by $\lambda$ to get (3). These two scalar solutions are unique
with those asymptotics, since adding the opposite column violates the
bound on an interior ray where its exponential dominates, and the
leading coefficient fixes scaling. All row operations commute with
the constant right transitions. This argument controls the sectorial
limit, beyond pointwise convergence of the potential.

**⟨1⟩5.** The line prescription at zero transports exactly the extra
datum of P5-FN.

> **⟨2⟩1.** The monodromy is unchanged. For scalar monodromy and
> $2\nu\in\mathbb Z\setminus\{0\}$, put $e=|\nu|$. A vector in the
> original larger-exponent line has $\phi=O(\lambda^e)$ at zero
> along any fixed slit sector at the pole.
>
> **Proof.** The continuation and row operations above are
> single-valued in $\lambda$ off zero along a fixed local loop.
> By P5-LEVELT a solution in this line at regular time has both
> entries equal to $\lambda^e$ times holomorphic germs. Divide
> $(f,f_z)$ by $\lambda^e$ and propagate to the pole by the regular
> time equation in (7), whose coefficients are holomorphic at
> $\lambda=0$. The leading coefficient of $f/\lambda^e$ at zero
> solves $a'=qa$ away from $p$ by the first equation of (7).
> It vanishes at $p$, since $q$ has residue $+1$ there and every
> such solution is zero or a constant times $(z-p)$ times a unit.
> Thus $f(\lambda,p)=O(\lambda^{e+1})$, as needed.
>
> **⟨2⟩2.** The only line of (2) with this bound is that of its
> larger exponent, whenever scalar monodromy is possible.
>
> **Proof.** In the first-order coordinates $(\phi,\lambda\phi_\lambda)$
> the indicial roots are $\nu,1-\nu$. For $\nu=1/2$ the residue
> $\left(\begin{smallmatrix}0&1\\\nu(\nu-1)&1\end{smallmatrix}\right)$
> has a nonzero nilpotent part at the repeated exponent.
> P5-LEVELT then gives nonscalar monodromy. Otherwise in the case
> under study the roots are distinct congruent real numbers. Scalar
> monodromy removes all log terms by P5-LEVELT. The leading eigenvectors
> have nonzero first component. The smaller root is strictly less
> than $e$, and the larger is at least $e$, proving the statement.
>
> **⟨2⟩QED.** The lines coincide by dimension. For nonscalar Jordan
> monodromy the invariant line is unique. Nonresonant or coincident
> original exponents need no extra line. In particular no flag is
> required in II when $\nu=0$, even though (2) then has ordinary
> scalar exponents $0,1$.

**⟨1⟩6.** The equality of fibres (4) follows.

**Proof.** Given a pole, ⟨1⟩1 and ⟨1⟩3–5 give its signed jumps
and all the required marked origin data. Conversely any tuple on
the left produces the solution in ⟨1⟩2 with that same marked orbit
by ⟨1⟩3–5. Use P5-FN uniqueness at a common regular time. Such a
time exists because both pole sets are discrete and the marked data
are time invariant. Its pole set is therefore the given set. At $p$
the representative has residue $+1$, so (1) is forced by ⟨1⟩1.

**⟨1⟩QED.** Steps ⟨1⟩1–2 identify the parameters in both directions,
⟨1⟩3–5 preserve the marked data including the resonant exception, and
⟨1⟩6 proves (4). This compares a deformation-plane divisor with
oscillators in a different complex variable. It gives no identification
with permutation or conformal-block transport.
