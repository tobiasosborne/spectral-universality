# P8-CHART · Can one four-ended tensor recover the canonical products and modes?

[Register](../../dag.md#p8-chart) · [Four-ended sphere](tile.md)

**Inputs.** Use the geometric theory of [P4-FIELD](../phase-04/fields.md),
[P4-OPE](../phase-04/products.md), [P4-MOBIUS](../phase-04/mobius.md),
[P4-JET](../phase-04/jets.md) and [P4-VIR](../phase-04/virasoro.md),
with $D_{\rm en}=H+c/12\ge|S|$, simple vacuum and
[P4-radial](../../glossary.md#p4-radial). Choose the
[P8-TILE](tile.md) sphere $F$ with fixed $a\ge1$ and
$r=e^{-2\pi a}$. At any fixed $\Delta\le E$ cutoff take the
complete graded space $V_E$ with all its true joint blocks.
Use the compression to $V_E$ on **all four legs** of
$T=\lambda' T_F$ for one unknown positive scalar $\lambda'$.
The order of the ports is $1,-1$ for inputs and $i,-i$ for outputs.
The data are this tensor and the joint grades up to one simultaneous
unitary on the joint blocks. The unit cap vector $\Omega$ has a
one-dimensional block. No choice of its phase relative to the tensor,
of a real basis, or of primary bases is supplied.

**Output.** The compressed tensor determines, under the same change
of bases, the following full finite data.

* The cap, duality $J$, every coefficient
  $C_{wuv}=\langle w,Y(u,1)v\rangle$ on the cutoff, and all
  products of (12) in P4-OPE with inputs and output compressed.
* All compressed matrices $L_n,\bar L_n$ including adjoints in
  the **product basis**. Modes of absolute index $>E$ compress
  to zero. This output is stronger than an abstract multiplicity
  calculation.
* Step 6 gives effective error propagation, linear at fixed grade
  labels, gap decisions, norm and vacuum floor. The statement
  does not decide which approximate entries vanish exactly.

**⟨1⟩1.** Put $t=\langle\Omega\otimes\Omega,
T(\Omega\otimes\Omega)\rangle$. It is strictly positive.
For homogeneous vectors define
$$
 A(w,w';u,v)=
 \frac{r^{-(\Delta_w+\Delta_{w'}+\Delta_u+\Delta_v)}}{t}
       \langle w\otimes w',T(u\otimes v)\rangle.                \tag{1}
$$
This is the sphere-normalized four-insertion amplitude in the
inverse charts of $q$ at the two inputs and of $1/q$ at the two
outputs, where the states at the outputs are $Jw,Jw'$.
Use the inner product conjugate linear in the first variable.

**Proof.** Denote the four inverse germs by $f_p$, $f_p(0)=p$.
They are holomorphic embeddings on the open unit disc at each end
and define disjoint closed subdiscs at radius $r$. Turning an output
into an input reverses the angular parameter, exactly as the chart
$1/q$ requires. By [P4-CIRCLE](../phase-04/circle.md) steps 3–4
the contraction against $w$ is insertion of $Jw$ on the turned
leg. Equivalently pair by the two-input cylinder on that block
and cancel its positive heat factor. Apply P4-FIELD (9), using
the same caps and filled metric for all states. All prefactors
are positive, common except for the radius powers. At four unit
insertions the amplitude divided by the empty sphere is one
by P4-FIELD step 3. This proves positivity and (1).
One may fix $\Omega$ to the first coordinate vector. A common
scalar phase on **every** grade sends the actual unit vector
to this choice after any graded identification and acts trivially
on the balanced tensor $T$.

**⟨1⟩2.** Let
$$
 m(z)=\frac{1-i}{2}\frac{z+1}{z-i},\quad
 g_v=m\circ f_{-1},\quad g_u=m\circ f_1-1,\quad
 h=1/(m\circ f_i),\quad h'=1/(m\circ f_i-1).
$$
All four germs at zero are centred. For $B$ of P4-MOBIUS (16)
put
$$
 X_v=B(g_v),\quad X_u=B(g_u),\quad
 Y_0=B(\bar h),\quad Y_1=B(\overline{h'}),
$$
where conjugation means coefficientwise conjugation in the chart.
These maps preserve $V_E$. The measured three- and two-point
expressions satisfy
$$
 \begin{aligned}
 A(w,\Omega;u,v)&= C_{Y_0w,\,X_u u,\,X_v v},\\
 A(w,\Omega;\Omega,v)&=\langle w,Y_0^*X_v v\rangle,\\
 A(w,\Omega;u,\Omega)&=\langle w,Y_1^*X_u u\rangle .
 \end{aligned}                                                \tag{2}
$$

**Proof.** Delete the vacuum insertions. The transformation $m$
places $1,-1,i$ at $1,0,\infty$ respectively. The normalized
sphere amplitude is independent of the ambient metric by the
common Weyl multiplier. Local centred chart changes insert the
state transformed by $B$ by P4-OPE (11),(14) and P4-JET step 1.
The latter map lowers or preserves dimension and is therefore
exact on $V_E$. At infinity $B(h)Jw=J B(\bar h)w$ by chart
conjugation, as in P4-VIR step 1. This gives the first line.
For the second apply P4-FIELD (8). For the third, translate the
post-$m$ coordinate by $-1$ before applying (8), producing $h'$.
These identities extend by the indicated sesquilinearity.
The first line uses the full coefficient tensor, even on descendants.

**⟨1⟩3.** All four maps in (2) are recovered by triangular
factorization, so (2) recovers the canonical product tensor.

**Proof.** Order blocks by increasing **total** dimension.
A centred chart $f$ acts by an upper block triangular matrix with
diagonal
$$
 R(f'(0))=|f'(0)|^{D_{\rm en}}\exp(i\arg(f'(0))S)
$$
by P4-JET step 1 and P4-MOBIUS (16). This diagonal is known
and invertible on every block, without splitting any spin
multiplicity. Each two-point matrix in (2) is therefore a
lower times upper product $L U$ with prescribed invertible
diagonal blocks in each factor. In order $j=1,2,\ldots$ subtract
from every remaining entry the contributions of previous block
indices. The remaining $j$th row satisfies
$M_{jk}=L_{jj}U_{jk}$ for $k\ge j$ and the remaining $j$th column
satisfies $M_{kj}=L_{kj}U_{jj}$. They determine the next row and
column exactly. No contribution runs through a higher omitted
grade. Recover the first line by substituting $Y_0^{-1}w$,
$X_u^{-1}u$, $X_v^{-1}v$ in its left side. These inverses require
only triangular solves with the known diagonals.

**⟨1⟩4.** The antiunitary $J$ is determined in the same basis
without additional measured pieces.

**Proof.** In $A(\Omega,\Omega;u,v)$ use the Möbius map
$p(z)=(z-1)/(z+1)$ sending $1,-1$ to $0,\infty$.
By P4-FIELD (8) and symmetry of the bilinear pairing the matrix
with row $v$ and column $u$ is
$$
 M=Y^t G X,\qquad
 X=B(p\circ f_1),\quad Y=B(1/(p\circ f_{-1})),\qquad
 v^t G u=\langle Jv,u\rangle .
$$
Here $t$ as a superscript denotes ordinary transpose. By P4-CIRCLE
step 3, $G$ is symmetric unitary and block diagonal. In the
elimination of step 3 the residual diagonal is now
$Y_{jj}^t G_j X_{jj}$. The diagonals of $X,Y$ are known and
this determines $G_j$. Recover the residual row and column
using $G_j^{-1}=G_j^*$ and the known diagonals, then subtract
the recovered block contribution before advancing. Thus all of
$G$ is recovered and $Jv=G^*\bar v$.

**⟨1⟩5.** The single map $X_v$ also determines both positive
mode families. The adjoints give the compressed negative modes.

**Proof.** Write $f_{-1}(\xi)=-\sqrt{(1+\xi)/(1-\xi)}$.
Substitution gives
$$
 g_v'(0)=-i/2,\qquad
 \phi(\xi):=g_v(\xi)/g_v'(0)
     =\xi+(i/2)\xi^2+0\cdot\xi^3+O(\xi^4).
$$
Hence $U=R(-i/2)^{-1}X_v=B(\phi)$ is unipotent.
Take its **finite** nilpotent log on $V_E$. The terms of this
log lowering total dimension by 1 and 2, respectively, are
$$
 (i/2)L_1-(i/2)\bar L_1,\qquad
 (1/4)L_2+(1/4)\bar L_2 .                                    \tag{3}
$$
Indeed the germ agrees through degree three with
$F_{1,i/2}\circ F_{2,1/4}$ of P4-JET, whose cubic coefficient is
$(i/2)^2+1/4=0$. Eliminate higher terms by the finite-jet
factorization of P4-JET step 4, taking jet order $>\max(E,3)$.
Higher factors lower by at least three. In the log the square
of the first-order term cancels the second-order term from
its own exponential, leaving (3). Split each expression by
its two distinct spin changes. For $n\ge3$ use
$L_n=[L_1,L_{n-1}]/(2-n)$ and the barred recurrence of
P4-VIR (27). Both factors lower dimension, so compression loses
no intermediate contributions. Taking adjoints compresses the
negative modes. The zero modes are the supplied joint weights.
For noisy dimensions the extraction of shifts need not test exact
equalities. Since the only shifts of the log are integer lowerings
by P4-JET, retain all blocks for which the estimated difference
is within $1/2$ of the desired shift, using errors strictly below
$1/4$ per dimension. Other blocks of the exact matrix are zero
in this mask.

**⟨1⟩6.** There is an effective uniform Lipschitz estimate at
fixed finite grades with $\|T\|_{\rm HS}\le B_0$ and $t\ge t_->0$,
given the exact grouping and order, spin labels, and upper cutoff
$E$. Approximate representatives need not satisfy the identities
of a true theory.

**Proof.** Align one representative within its orbit error of the
other and correct the common phase as in step 1. An error in
Hilbert–Schmidt norm bounds each entry. Every formula above uses
finite sums, products, conjugation, preassigned masks, the scalar
division by $t$, and known chart diagonals or their reciprocals.
Use the finite log polynomial of degree at most the number of
distinct dimensions for the noisy $U$ too. In step 4 use the
adjoint of the recovered $G_j$ for the inverse operation, which
is exact on true data. No inversion of a noisy null Gram matrix
occurs. For an explicit tolerance algorithm carry pairs $(M,u)$
of true magnitude bound and absolute error. Add componentwise
for addition, preserve under conjugation, and for products use
$$
 (M,u)(N,v)\ \mapsto\ (MN,Mv+Nu+uv).
$$
Use $(1/t_-,u/[t_-(t_--u)])$ for a reciprocal with true modulus
$\ge t_-$ and error $u<t_-$. Use
$(e^M,e^M(e^u-1))$ for exponentiation, with the exponent computed
from the known chart derivative and the real grade. All other
divisors are nonzero constants. Numerical rounding is added at
each operation. The resulting bounds tend linearly to zero with
the maximum input error below the fixed thresholds. Sum squared
entry errors to obtain tensor norm errors. One may halve the
requested input tolerance until the propagated error is below
the target. A positive lower bound on $t$ may itself be obtained
from successively refined estimates of its scalar contraction on
the vacuum block, by step 1. With $P=\dim V_E$ the dense algorithms
use $O((1+\lfloor E\rfloor+P)P^4)$ scalar operations after the
input tensor is obtained, by sequential single-leg contractions
and ordinary matrix products.

**⟨1⟩QED.** The vacuum calibration in step 1, two triangular
factorizations in steps 2–3, the bilinear factorization in step 4
and the two jet coefficients in step 5 give all claimed outputs.
Step 6 makes them stable at the specified finite cutoff.
No extra closed observations of this tensor at higher internal
grades are needed once its **compressed** entries are obtained.
This does not assert primary rank stability, a canonical basis,
or a norm bound on undamped products on the full Hilbert space.
