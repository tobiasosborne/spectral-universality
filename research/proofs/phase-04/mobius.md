# P4-MOBIUS · Does sewing force the light-cone spectrum?

**Inputs.** Use the normalized geometric insertions of
[P4-FIELD](fields.md), their [P4-OPE](products.md) and
[P4-CIRCLE](circle.md). In particular $D$ is bounded below with
finite-dimensional bounded energy windows, $S$ has integral spectrum
and commutes with $D$, and $J$ preserves both grades. No sign assumption
on the spectrum of $D$ or of $(D\pm S)/2$. Use the algebraic
finite-energy core $\mathcal H_{\rm fin}$.

**Output.** Put $L_0=(D+S)/2$, $\bar L_0=(D-S)/2$. There are canonical
raising and lowering operators $L_{-1},L_1,\bar L_{-1},\bar L_1$ on
the core satisfying the two commuting global conformal Lie algebras,
$[L_i,L_j]=(i-j)L_{i+j}$ for $i,j\in\{-1,0,1\}$ with the zero bracket
understood for equal indices, and similarly for bars. Opposite modes
are adjoints on the core. In particular
$$
             L_0,\bar L_0\ge0,\qquad D\ge |S| .                 \tag{15}
$$
This recovers the spin and energy range in the ordinary
[P2-trace](../../glossary.md#p2-trace), except that vacuum multiplicity
is an additional test. No input on an unbounded point operator,
Virasoro representation or differentiability of a field in a local
net is used.

**⟨1⟩1.** A holomorphic embedding germ $f$ near zero with finite
$f(0)$ specifies a linear map $B(f)$ from the core to the product
of the energy spaces. Write $T(a)=B(x\mapsto x+a)$ and
$R(\lambda)=B(x\mapsto\lambda x)$, $\lambda\ne0$. One has
$$
 B(g\circ f)=B(g)B(f),\qquad R(\lambda)
   =|\lambda|^D e^{i\arg(\lambda)S}.                              \tag{16}
$$
The composition formula holds in matrix entries whenever $g$ extends
as a holomorphic embedding with finite values on a neighbourhood of
a closed disc centred at zero containing $f(0)$ in its interior.

**Proof.** Use the one-state cluster $m$ in P4-OPE with chart $f$,
tested against any finite-energy vector at infinity by (14). Cut the
sphere at the image under $g$ of the indicated circle, leaving the
opposite insertion at infinity outside. Equation (11) gives exactly the
matrix product with absolute convergence. The second formula follows
from the chart convention in P4-FIELD ⟨1⟩3 and the one-state identity
in P4-OPE ⟨1⟩1. Thus $B(\mathrm{id})=1$. The entries for translations
are continuous in $a$ by P4-FIELD ⟨1⟩6.

**⟨1⟩2.** Translation is nondecreasing in energy with identity
blocks at equal energy. On every bounded truncation it has the form
$$
             T(a)=\exp(a L_{-1}+\bar a\bar L_{-1}),              \tag{17}
$$
where the generators commute and respectively raise $(D,S)$ by
$(1,1)$ and $(1,-1)$. The exponential on the full space is understood
entrywise.

> **⟨2⟩1.** For homogeneous $v,w$, the entry
> $\langle w,T(a)v\rangle$ for $a\ne0$ equals its value at one times
> $|a|^{\delta_w-\delta_v} e^{i(s_w-s_v)\arg a}$.
>
> **Proof.** In (16) conjugate $T(1)$ by $R(a)$. Continuity at zero
> and $T(0)=1$ imply both triangularity and the identity on the diagonal
> energy blocks.
>
> **⟨2⟩2.** Project both sides of the additive law
> $T(a+b)=T(a)T(b)$ to energies at most $M$. The compressions still
> multiply and give a continuous finite-dimensional unipotent
> representation of the additive plane.
>
> **Proof.** By ⟨2⟩1 no path through a higher energy returns to the
> truncation. All matrices are the identity plus a strictly raising
> nilpotent. Their finite logarithms commute and add, by the finite
> exponential and logarithm identities for commuting strictly triangular
> matrices. Continuity makes each logarithm real-linear in $a$. Write
> it as $a L_{-1}+\bar a\bar L_{-1}$, with compatible compressions
> as $M$ increases.
>
> **⟨2⟩3.** These logarithms define the stated operators on the core.
>
> **Proof.** Conjugating by $R(\lambda)$ replaces $a$ by $\lambda a$.
> Compare the coefficients of $a,\bar a$ independently. A nonzero
> entry of either generator must raise dimension by one, and their
> spin changes are respectively $+1,-1$. Thus each sends the core
> into itself, and the commutator vanishes on all truncations.
>
> **⟨2⟩QED.** The finite logarithms of ⟨2⟩2–3 prove (17). For fixed
> homogeneous input and output, a nonzero translation entry is one
> monomial in $a,\bar a$, since its changes in dimension and spin
> determine the exponents.

**⟨1⟩3.** For $F_b(x)=x/(1-bx)$ the operator on the core is
$$
 B(F_b)=T(\bar b)^*=\exp(b L_1+\bar b\bar L_1),\qquad
 L_1=L_{-1}^*,\quad\bar L_1=\bar L_{-1}^*.                       \tag{18}
$$
Here $*$ on an entrywise matrix means the formal adjoint on finite
blocks. The right side in (18) is a finite sum on each input.

**Proof.** Conjugating both charts in the sphere pairing gives
$J T(a)J=T(\bar a)$ entrywise by P4-CIRCLE ⟨1⟩4 and P4-FIELD (9).
For $\langle w,B(F_b)v\rangle$ apply the sphere automorphism
$x\mapsto1/x+b$ to (14). The first chart becomes $1/x$ and the chart
at infinity becomes $x+b$. The normalized amplitude is therefore
$\langle Jv,T(b)Jw\rangle=\langle T(\bar b)w,v\rangle$.
Use (17). Each adjoint lowers $D$ by one and $D$ is bounded below.
The adjoints on core vectors agree with the Hilbert adjoints of the
densely defined generators there, by finite-dimensionality of the
only possible source grade. No adjoint of a formal infinite output
on an arbitrary vector has been used.

**⟨1⟩4.** For $|ab|<1$ there is the matrix-entry identity
$$
 B(F_b)T(a)
  =T\left(\frac{a}{1-ab}\right)
    R\left((1-ab)^{-2}\right)
    B\left(F_{b/(1-ab)}\right).                                 \tag{19}
$$

**Proof.** The left composition is legal on an intermediate radius
between $|a|$ and $1/|b|$ (unrestricted above if $b=0$).
The rightmost germ on the right fixes zero. Direct multiplication
of the fractional linear maps gives
$(x+a)/(1-ab-bx)$ on both sides. Apply (16). On the right each
entry sum is finite by triangularity.

**⟨1⟩5.** Comparing coefficients of $ab,\bar a\bar b,a\bar b,\bar a b$
at zero gives the remaining Lie brackets on the core.

**Proof.** On the left of (19) fix homogeneous input and output.
Each intermediate basis vector contributes a monomial by ⟨1⟩2–3.
Absolute convergence at positive radii $A,B$ with $AB<1$, from
⟨1⟩1, majorizes the series on $|a|\le A,|b|\le B$ by monomial
homogeneity. It is an absolutely convergent real-analytic power series
inside. On the right use the analytic logarithm near one in the
finite sum. The two outside factors have no mixed terms of total
degree two in their parameters. The middle factor starts with
$1+2ab L_0+2\bar a\bar b\bar L_0$. Thus the $ab$ coefficient is
$L_1 L_{-1}$ on the left and $L_{-1}L_1+2L_0$ on the right.
The barred coefficient gives the barred bracket, and the other two
give zero mixed brackets. The brackets with zero modes follow from
the grade shifts. The lowering generators commute by taking finite
block adjoints of the raising relation.

**⟨1⟩6.** Both zero modes are nonnegative.

**Proof.** If a homogeneous vector had negative $L_0$ eigenvalue,
apply $L_1$ until the last nonzero vector $u$, which exists by the
lower bound on $D$. It has still smaller or equal negative $L_0$
eigenvalue and $L_1u=0$. The bracket gives
$\|L_{-1}u\|^2=2\langle u,L_0u\rangle<0$, impossible. The same proof
applies to the barred modes. Simultaneous diagonalization proves
(15) on the spectral domains.

**⟨1⟩QED.** Steps ⟨1⟩1–5 construct the generators and brackets and
⟨1⟩6 proves (15). The cap is now a ground vector by P4-CIRCLE.
The multiplicity of the entire zero space is
$\lim_{t\to\infty}e^{-tc/12}\mathcal Z(it/(2\pi))$, by finite heat
and dominated convergence. Requiring this number to be one is
equivalent to simplicity. On the dimensionless cylinder the strongly
continuous group $e^{itD+i\theta S}$ thus has positive light generators
and fixes the cap. The assertion here concerns the algebra on its
natural invariant core. It does not assert an integrated conformal
action on a local net.
