# P4-VIR · Recover both Virasoro algebras in the product basis

**Inputs.** The geometric sewing and fields of [P4-CIRCLE](circle.md),
[P4-FIELD](fields.md), [P4-OPE](products.md) and
[P4-MOBIUS](mobius.md), the centred germ action [P4-JET](jets.md)
and the smooth spherical comparison [P4-ANNULUS](annulus.md).
Use [P2-modes](../../glossary.md#p2-modes) as the target definition.
All mode equalities below are pairing identities on the invariant
algebraic core, then operator identities there. No prior Virasoro
action, integrability to diffeomorphisms or stress tensor is assumed.

**Output.** The modes of P4-JET satisfy
$$
 [L_m,L_l]=(m-l)L_{m+l}+\frac{c}{12}(m^3-m)\delta_{m+l,0}1,
 \qquad [L_m,\bar L_l]=0                                       \tag{27}
$$
and the barred formula with the **same** $c$ as in the Weyl law,
for every $m,l\in\mathbb Z$. They have the prescribed adjoints and
nonnegative zero modes. This determines the representation together
with the product coefficients, not merely the isomorphism class of
a representation with those weight multiplicities.

**⟨1⟩1.** Fix $n\ge1$. Write $U(b)=B(F_{n,b})$ as in (21) and
$V(a)=U(\bar a)^*$ entrywise. Thus $V(a)$ has formal exponential
$\exp(aL_{-n}+\bar a\bar L_{-n})$, understood grade by grade.
For $|na|,|nb|<1/4$ put $k=1-n^2ab$, $\lambda_*=k^{-1/n}$,
with branches near one. Then, as a scalar equality between any
finite-energy test vectors,
$$
 U(b)V(a)=
 |k|^{-\frac c6(n-1/n)}
   V(a/k)\,R(\lambda_*^2)\,U(b/k).                             \tag{28}
$$

> **⟨2⟩1.** The matrix element of the left side between $w,v$ is
> the sum over a joint orthonormal basis $e_j$ of products of two
> *sphere-normalized* two-insertion amplitudes. Take
> $A=na$, $B=nb$ in (22). On the $x$-sphere use the identity chart
> at zero with $v$ and $X(1/\xi)$ at infinity with $J e_j$. On the
> $y$-sphere use $Y(\xi)$ at zero with $e_j$ and the chart $1/\xi$
> at infinity with $Jw$. Here each sphere amplitude is divided by
> the uninserted value in the same metric.
>
> **Proof.** $X(1/\xi)=1/F_{n,a}(\xi)$ and $Y=F_{n,b}$.
> Chart conjugation gives $J B(f)J=B(\bar f)$ where
> $\bar f(x)=\overline{f(\bar x)}$, by P4-FIELD and OPE (14).
> Apply inversion to the $x$-sphere. Its coefficient becomes
> $\langle Jv,U(a)J e_j\rangle=\langle e_j,V(a)v\rangle$.
> The $y$-sphere gives $\langle w,U(b)e_j\rangle$ directly.
> The meaning of the sum is established next.
>
> **⟨2⟩2.** Its value is $\mathcal K$ times the sphere-normalized
> amplitude with $v,w$ retained on $I\cup O$ of (23), and the sum
> converges absolutely.
>
> **Proof.** In P4-ANNULUS take $U_-$ to be the standard cap and
> $U_+$ its reflection under $\xi=1/\zeta$, so their union has
> scalar $\|\eta\|^2$. Choose the metrics on $I,O$ logarithmic
> in $\zeta$ near the seam. Use radius one at the two seam insertions
> of ⟨2⟩1 in P4-FIELD (9), possible since their charts extend past
> that radius. The filled metrics there are precisely those with
> the two caps, so the two seam factors multiply to $\|\eta\|^2$.
> The other insertions can use small discs away from the seam with
> the same choices before and after gluing. The remaining piece
> functionals on the two incoming seam circles are bounded, so
> Cauchy–Schwarz gives absolute convergence. The angular parameters
> on those circles are opposite. P4-CIRCLE ⟨1⟩3 therefore implements
> the stitching by the sum on $J e_j,e_j$. Equivalently insert a
> positive-length bent cylinder, evaluate its pairing, then shrink it.
> Its contractions converge by the heat limit, and the geometric
> limit follows from smooth continuity on the existing collars.
> Dividing by the two original sphere scalars and multiplying by
> the new sphere scalar gives exactly (23). This argument uses no
> Hilbert vector corresponding to a zero-length bare cup.
>
> **⟨2⟩3.** The normalized remaining amplitude is the matrix
> element of $V(a/k)R(\lambda_*^2)U(b/k)$.
>
> **Proof.** In coordinate (24), the charts at zero and in the
> inverse coordinate at infinity are the centred germs
> $\lambda_* F_{n,b/k}$ and $\lambda_* F_{n,a/k}$ respectively.
> Centred chart changes act on each state by $B$ of the germ.
> Indeed apply P4-OPE (11) inside the old chart and its coefficient
> definition (14). The result is a finite sum since the change
> preserves the bounded subspace by P4-JET ⟨1⟩1. Thus (8) gives
> $$
> \big\langle J R(\lambda_*)U(a/k)Jw,\,
>                       R(\lambda_*)U(b/k)v\big\rangle .
> $$
> Using the conjugation rule of ⟨2⟩1, and
> $R(\overline{\lambda_*})^*=R(\lambda_*)$ on each finite block,
> proves the formula. Its entry involves only finitely many indices.
>
> **⟨2⟩QED.** Combining ⟨2⟩1–3 and (23) proves (28), including its
> scalar, branches, independent parameters and convergence.

**⟨1⟩2.** The opposite equal-index brackets have exactly the central
term in (27).

**Proof.** For homogeneous $w,v$ each intermediate summand on the
left of (28) is a monomial in $a,\bar a,b,\bar b$, since raising and
lowering by $n$ in the two chiral grades fixes both powers. The absolute
convergence in ⟨1⟩1 at positive radii majorizes the series on smaller
polydiscs. As in P4-MOBIUS ⟨1⟩5, real-analytic coefficient comparison
is justified. The scalar in (28) contributes
$\frac c{12}(n^3-n)(ab+\bar a\bar b)$ in degree two by expanding
$\log k$. The middle dilation contributes
$2n(ab L_0+\bar a\bar b\bar L_0)$. Replacing $a,b$ by $a/k,b/k$
changes neither linear nor quadratic terms. Thus the $ab$
coefficient says
$$
 L_n L_{-n}=L_{-n} L_n+2n L_0+\frac c{12}(n^3-n)1 .
$$
The barred coefficient gives the same formula, and the mixed
coefficients $a\bar b$ and $\bar a b$ give zero cross commutators.

**⟨1⟩3.** These relations force every remaining bracket on the core.

**Proof.** Same-sign and index-one cases are P4-JET ⟨1⟩5–6.
For $i>j\ge2$ write $L_i=[L_1,L_{i-1}]/(2-i)$. Expand its
commutator against $L_{-j}$ by Jacobi and induct on $i+j$. The first
term uses $[L_{i-1},L_{-j}]$, whose possible central term commutes
with $L_1$. The second uses $[L_1,L_{-j}]=(1+j)L_{1-j}$.
The numerator multiplying $L_{i-j}$ is
$$
 (i+j-1)(2-i+j)-(1+j)(i+j-2)=(2-i)(i+j).
$$
No central term is possible in the second bracket since $i\ne j$.
For a barred negative index both terms vanish by the corresponding
lower cross brackets. Run the same argument with the roles of the
two algebras exchanged, and take adjoints for $j>i$. Together with
⟨1⟩2 this proves (27).

**⟨1⟩4.** The modes respect the common product equivalence and the
cap vacuum. In particular $c\ge0$.

**Proof.** All maps in (21) are recovered from normalized sphere
amplitudes and the graded adjoints. Hence any equivalence intertwines
the modes. The cap is killed by all positive modes by (15), and by
both translation generators by the zero-weight norm calculation.
The squared norm of $L_{-2}\Omega$ is $c/2$ by ⟨1⟩2, and the same
holds for the barred descendant.

**⟨1⟩QED.** Steps ⟨1⟩1–3 establish the algebra and ⟨1⟩4 gives its
compatibility with the other data. One may now apply the grade and
null-space procedure of [P2-V](../phase-02/virasoro.md) to these
weights. Existence here was deduced directly from the sewing
representation. No assertion about a preferred primary basis or an
action on a pre-existing interval algebra follows from (27).
