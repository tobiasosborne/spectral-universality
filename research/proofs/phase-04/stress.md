# P4-STRESS · Are the coordinate modes the modes of actual fields?

**Inputs.** Use [P4-VIR](virasoro.md), [P4-WARD](ward.md),
[P4-OPE](products.md) and [P4-MOBIUS](mobius.md) on the finite-energy
core, with the cap unit of [P4-CIRCLE](circle.md). Set
$\tau=L_{-2}\Omega$, $\bar\tau=\bar L_{-2}\Omega$ (the bar here labels
the second algebra). No assumption that these modes have a field
realization.

**Output.** As matrix entries on the core at $z\ne0$,
$$
 Y(\tau,z)=\sum_{n\in\mathbb Z}L_n z^{-n-2},\qquad
 Y(\bar\tau,z)=\sum_{n\in\mathbb Z}\bar L_n\bar z^{-n-2}.          \tag{33}
$$
In particular the geometric products contain the stress tensors
with their standard singular terms. The identities also hold after
radial damping on an enclosing circle. They do not assert pointwise
boundedness.

**⟨1⟩1.** The state $\tau$ has weights $(2,0)$ if nonzero, and
its insertion is holomorphic in any local translation coordinate away
from the other insertions. Moreover
$$
     \sum_n L_n\Omega\, z^{-n-2}=T(z)\tau .
$$

**Proof.** By (27) and the vacuum relations $\bar L_{-1}\tau=0$.
Apply P4-WARD ⟨1⟩1 to arbitrary separated correlators. On the vacuum,
all terms $n\ge-1$ vanish. The brackets with $L_{-1}$ give
$L_{-1}^j\tau=j!L_{-2-j}\Omega$. Use (17). The sum here is
componentwise, requiring no convergence in the undamped Hilbert space.

**⟨1⟩2.** Fix homogeneous core states $v,w$ and $x\ne0$. Introduce
two *formal* Laurent series in $z$,
$$
 \begin{aligned}
 P_>(z)&=\sum_n\langle w,L_n T(x)v\rangle z^{-n-2},\\
 P_<(z)&=\sum_n\langle w,Y(v,x)L_n\Omega\rangle z^{-n-2}.
 \end{aligned}
$$
They are the respective expansions for $|z|>|x|$ and $|z|<|x|$
of a single rational function, with only possible finite pole at $x$.

**Proof.** Every entry in the first series uses a single finite source
grade for each $n$. There are finitely many positive powers of $z$ in
it because $D\ge0$ and $w$ has fixed energy. The second series has
only nonnegative powers. Use $Y(v,x)\Omega=T(x)v$ by vacuum deletion
and (14). Subtract coefficients using (29). The result is the difference
of the exterior and interior expansions of
$$
 Q(z)=\sum_{j\ge0}\langle w,Y(L_{j-1}v,x)\Omega\rangle (z-x)^{-j-1}.
$$
The sum is finite. Indeed for each $j$ the coefficient of $z^{-n-2}$
in that difference of expansions of $(z-x)^{-j-1}$ equals
$\binom{n+1}{j}x^{n+1-j}$. For $n\ge-1$ expand in $x/z$ and for
$n\le-2$ take minus the expansion in $z/x$. Thus after subtracting
the respective expansions of $Q$, the two series agree coefficientwise.
What is left must be a polynomial by the two support conditions.
This proves the claim and absolute convergence in the stated regions.

**⟨1⟩3.** This rational function is the two-insertion cluster at
$z,x$ paired with $w$ at infinity, using $\tau$ at $z$ and $v$ at $x$.

**Proof.** For $|z|<|x|$ expand the insertion at $z$ about zero.
Its state is $T(z)\tau$ by (14). Step ⟨1⟩1 and (11) give $P_<(z)$.
As a function of $z$ the paired cluster is holomorphic on the connected
plane minus $x$ by ⟨1⟩1, including a neighbourhood of zero. It must
agree with the rational function there by the identity theorem.
For $|z|>|x|$ expanding $v$ about zero instead gives
$$
     \langle w,Y(\tau,z)T(x)v\rangle
          =\sum_n\langle w,L_n T(x)v\rangle z^{-n-2}.            \tag{34}
$$
On the left the expression is understood as the absolutely convergent
OPE with the inner translated state.

**⟨1⟩4.** Letting $x\to0$ in (34) gives the first identity of (33).

**Proof.** The left side tends to the paired cluster with $v$ at zero
by separated continuity. On the right each coefficient for fixed $n$
is a monomial in $x,\bar x$ or zero, by (17) and the unique possible
joint source grade of $L_n$ against $w$. The powers are nonnegative.
At any $0<x_0<|z|$ the exterior series converges absolutely by ⟨1⟩2.
It dominates the series for $|x|\le x_0$. The constant term in
$T(x)v$ is $v$, so the limit is exactly the required entry, with
only finitely many modes for any two core states.

**⟨1⟩5.** The second identity follows by the same coefficient
comparison in $\bar z$, and the radial versions follow as Hilbert
space equalities.

**Proof.** Exchange the two algebras and use $\partial_z$ to get
antiholomorphic dependence for the second state. Repeat ⟨1⟩1–4 with
$\bar x,\bar z$. For both series the entries in every grade are fixed
by (33). Equation (11) and the Hilbert vector $b_R$ of P4-OPE imply
norm convergence after multiplication by $R^{-D}$ for any $R>|z|$,
grouping by output grade.

**⟨1⟩QED.** The identities follow from ⟨1⟩1–5. For instance the
singular part of $Y(\tau,z)\tau$ is
$$
     \frac{c\Omega}{2z^4}+\frac{2\tau}{z^2}
                      +\frac{L_{-1}\tau}{z}.
$$
This uses (27) and $L_{-1}\Omega=0$. The opposite chiral stress
insertion has no singular term against $\tau$. The proof uses
separated sewing and the derived Ward identities, without identifying
a stress tensor by a derivative of unmeasured sources.
