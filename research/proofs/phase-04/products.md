# P4-OPE · The entire geometric product, with convergent sewing

**Inputs.** Take [P4-FIELD](fields.md), [P4-CIRCLE](circle.md) and
the Hilbert tensors of [P4-SEW](sewing.md). Use a finite cluster of
chart insertions in $|x|<\rho$, with $\rho<R$. The ambient coordinate
is the inverse of an embedding $f$ defined past $|x|=R$. Require
the closed disc of radius $R$ to avoid the remaining insertions and
any old boundary. Inside charts are specified in the $x$ coordinate.
Use any joint orthonormal basis $e_j$, with $D e_j=\delta_j e_j$,
$S e_j=s_j e_j$. Vectors inserted as individual fields have finite
energy support. No convergence as the intervening annulus collapses
is assumed.

**Output.** The product at the centre of any such cluster is a vector
$m$ in the **product** of the finite-dimensional energy spaces,
determined up to the single graded unitary in P4-SEW.
For every admissible radius $R$, $R^{-D}m$ belongs to the actual
Hilbert space. In every exterior amplitude there is an absolutely
convergent expansion
$$
 A_{X,h}(\mathrm{cluster},\mathrm{rest})
   =\sum_j \langle e_j,m\rangle\,
               A_{X,h}((f,e_j),\mathrm{rest}).                    \tag{11}
$$
This includes higher genus and operator-valued exterior amplitudes.
Convergence for maps is absolute in Hilbert–Schmidt norm. Repeated
separated expansions give consistent products in every common domain.

For the ordinary product $Y(u,z)v$ take the two embeddings
$\xi\mapsto z+\xi$ and $\xi\mapsto \xi$, $z\ne0$, with states $u,v$.
The complete coefficients, including all descendants, are
$$
 \langle w,Y(u,z)v\rangle =
 C_{wuv}|z|^{\delta_w-\delta_u-\delta_v}
          e^{i(s_w-s_u-s_v)\arg z},\qquad
 C_{wuv}=\langle w,Y(u,1)v\rangle                                \tag{12}
$$
for joint homogeneous vectors. Single-valuedness uses signed integral
spins. Equivalently the two powers are the corresponding differences
of $(\delta+s)/2$ and $(\delta-s)/2$. The series is an expansion inside
correlators or with a positive outer collar. In general it is not an
everywhere defined bounded product on $\mathcal H$.

**⟨1⟩1.** On the disc $|x|\le R$ use the cap metric $k_R$ pulled back
from $k$ by $x\mapsto x/R$ and the standard output. Put
$$
 b_R=\lambda^{-1} A_{\{|x|\le R\},k_R}(\mathrm{cluster}),
 \qquad \lambda=\|\eta\|.
$$
Then $b_R=(\rho/R)^D b_\rho$.

**Proof.** Glue the smaller cap to a cylinder of length
$t=\log(R/\rho)$. Its ambient metric differs from the radius-$R$
cap by a change supported away from the outer edge, with exponent
$ct/12$ by P4-CIRCLE ⟨1⟩6. P4-FIELD ⟨1⟩4 gives
$e^{ct/12}b_R=e^{-tH} b_\rho$. Since $D=H+c/12$, this proves the
formula. Hence $m=R^D b_R$ level by level does not depend on $R$.
For the empty cluster $b_R=\Omega$. For one state $v$ at the centre
in the identity chart, $b_R=R^{-D}v$. Indeed choose a smaller input
radius $r$, use the annulus as exterior in (9), and the factor
$e^{-ct/12}$ just computed with $t=\log(R/r)$.

**⟨1⟩2.** There is a bounded exterior map $L_R$ independent of
the cluster such that
$$
 A_{X,h}(\mathrm{cluster},\mathrm{rest})=L_R(b_R),\qquad
 A_{X,h}((f,e_j),\mathrm{rest})=R^{-\delta_j} L_R(e_j).
$$

**Proof.** Give the exterior $F_R$ a metric $h_{\rm out}$ with
logarithmic input collar at $R$ and unchanged old collars. Its gluing
to $k_R$ gives $e^{2\sigma}h$ on $X$. Set
$L_R(\cdot)=\lambda e^{-L_h(\sigma)}
 A_{F_R,h_{\rm out}}(\mathrm{rest})(\cdot)$ on the new leg, retaining
all old ones. The first equality is external sewing and ambient Weyl
covariance in P4-FIELD. The second follows by the one-state calculation
of ⟨1⟩1. As a map from this new leg to the Hilbert space of tensors on
the old legs, $L_R$ is Hilbert–Schmidt by P4-FIELD ⟨1⟩1. For a scalar
exterior its Hilbert–Schmidt norm equals its functional norm.

**⟨1⟩3.** Equation (11) has the claimed convergence, with cutoff error
including absolute values bounded by
$$
 \sum_{\delta_j>M} |\langle e_j,m\rangle|\,
       \|A_{X,h}((f,e_j),\mathrm{rest})\|_{\rm HS}
 \ \le\ (\rho/R)^M\,\|b_\rho\|\,\|L_R\|_{\rm HS}.                 \tag{13}
$$

**Proof.** Expand $b_R$ in the orthonormal basis. Apply ⟨1⟩1–2 and
Cauchy–Schwarz to its entries and the norms of the columns of $L_R$.
For the tail use $(\rho/R)^{\delta_j}\le(\rho/R)^M$.
The estimate is uniform on families with common separation ratio
strictly below one and common bounds on the displayed norms. Those
norms are themselves double contractions of the prepared pieces.
They may depend on the states, geometry and other insertions.

**⟨1⟩4.** Every coefficient is a normalized sphere amplitude. For
the two-state product this gives (12).

**Proof.** In (11) use the sphere with its standard coordinate and
the remaining state $Jw$ in the chart $\xi\mapsto1/\xi$ at infinity.
P4-FIELD (8) gives
$$
 \langle w,m\rangle =
  \frac{A_{\mathbb P^1,h}(\mathrm{cluster},(1/\xi,Jw))}
       {\mathcal Z(\mathbb P^1,h)}.                              \tag{14}
$$
Here $(1/\xi,Jw)$ abbreviates the stated embedding and state.
This quotient is independent of the ambient metric. Carry the
configuration at $1,0,\infty$ to $z,0,\infty$ by $x\mapsto zx$.
In the local embeddings the factors are $z,z,1/z$, respectively.
P4-FIELD ⟨1⟩3 and the fact that $J$ preserves both grades give (12).
Deleting the unit gives $Y(\Omega,z)v=v$.

**⟨1⟩5.** The expansion is consistent across all choices of separated
cuts and orders of fusion.

**Proof.** For disjoint cuts one can tensor the $b_R$ and apply the
same proof to the simultaneous exterior. For any finite nested system
with distinct seams, expose positive collars on both sides of each
seam. Include the interior insertions on each remaining piece by
(9), away from these collars. P4-SEW ⟨1⟩3 applies to the resulting
tensors, since the finite evaluations in (9) leave positive external
collars. Thus the raw sewn series over all shared basis indices is
absolutely convergent. The normalizing cap factors, radius powers
and Weyl factors at each cut in ⟨1⟩1–2 cancel between the inner
coefficient and the outer insertion **term by term**, giving exactly
this same series with the appropriate overall frame. Regroup in any
order. Different systems of separated cuts both evaluate the original
amplitude by ⟨1⟩2, giving crossing on their common domain without
analytic continuation at a collision.

**⟨1⟩QED.** Steps ⟨1⟩1–3 give the product and error estimate,
⟨1⟩4 determines its matrix coefficients on every finite grade,
and ⟨1⟩5 proves consistency. For $r>|z|$ the damped vector
$r^{-D}Y(u,z)v$ is well defined, including when $r<1$, subject to
the stated strict separation. Equivalence acts by the same unitary
on the output and all input states. The three-cut conclusion uses
the geometric definition of states in P4-FIELD and its frame.
It yields neither canonical names for equal-weight states nor
bounded pointlike operators at zero separation.
