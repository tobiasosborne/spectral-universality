# P3-NECK · What does an unramified transfer predict at a long tube?

**Inputs.** Start with a finite connected graph with at least one edge,
loops and multiple edges allowed. At each vertex $v$ give a connected
oriented compact smooth piece with one standard collared boundary circle
per incident half-edge. Use the Hilbert sewing and
[circle](../../glossary.md#circle) assumptions of
[P1-FRAME](../phase-01/frame.md), in the Euler scheme $S=1$ of
[P4-frame](../../glossary.md#p4-frame). In particular $c>0$,
$D=L_0+\bar L_0\ge0$ has a simple vacuum, a gap $\Delta_*>0$ to any
excitation and finite positive-time heat traces. On circumference
$2\pi l$ a length-$t$ cylinder propagates by
$\exp[-t(D-c/12)/l]$. Allowed rotations are unitary, commute with $D$
and fix the vacuum. Use Hilbert tensors and ordinary bosonic contractions
on the fixed pieces and all lifts in this calculation. No singular
metric amplitude is used.

Glue by cylinders of lengths $t_e>0$ and arbitrary twists, giving the
smooth connected $X_{\mathbf t}$ of genus $g$. Use a fixed marking of
the seams and paths for transport. A Dehn twist may change the labelling
of individual covering homomorphisms. Use the smooth caps $C_l$ of
P1-FRAME, with vacuum norm $b_l=e^{k_l/2}$, so $b_l=b_1 l^{c/6}$.
Denote by $X_v$ the vertex capped with $C_1$ at every end and by $g_v$
its genus. Assume $Z_v=\mathcal Z(X_v)\ne0$ for every vertex.
These are values on the **capped metrics**, with Weyl conversion if
necessary.

Use [P3-TRANSFER](transfer.md) for all finite sums. Fix $G\le S_m$,
$m\ge1$. For a homomorphism $\phi:\pi_1(X_{\mathbf t})\to G$ write
$Y_\phi$ for the associated degree-$m$ cover. Let $l_{e,j}$ be the
cycle lengths of the core holonomy of seam $e$. On cutting and lifting a
vertex, fill each lifted boundary with the cap $C_{l_{e,j}}$ to get the
possibly disconnected $Y_{v,\phi}$. Define
$$
B_v= Z_v/b_1^{\deg v},\qquad
B_{v,\phi}=\mathcal Z(Y_{v,\phi})/
               \prod_{\text{ends at }v,\ j} b_{l_{e,j}},\qquad
a_e(\phi)=\frac{c}{12}\sum_j(l_{e,j}-1/l_{e,j}).
$$
A loop contributes two ends. For physical access additionally assume
the calibrated fixed-word limit and continuity in P3-TRANSFER ⟨1⟩4–5,
including for any independently used capped metrics. No connected or
orbifold eigenfunction hypothesis.

**Output.** As $t_*=\min_e t_e\to\infty$ at fixed graph and degree,
uniformly in all allowed twists and the relative growth of the lengths,
$$
\frac{\mathcal Z(Y_\phi)}{\mathcal Z(X_{\mathbf t})^m}
 =e^{-\sum_e a_e(\phi)t_e}
 \left(\prod_v\frac{B_{v,\phi}}{B_v^m}
            +O(e^{-\Delta_*t_*/L_\phi})\right),
\quad L_\phi=\max_{e,j} l_{e,j}.                                     \tag{1}
$$
This remains additive inside the parentheses at a zero. The normalized
permutation sum $P_G(X)=(\mathcal A_G\mathcal Z)(X)/\mathcal Z(X)^m$
satisfies
$$
P_G(X_{\mathbf t})=
 \prod_v P_G(X_v)+O(e^{-\min(\Delta_*,c/8)t_*}).                      \tag{2}
$$
Step ⟨1⟩5 gives the corresponding prediction for connected transfer
sums. Step ⟨1⟩6 predicts a two-sheet coefficient using a **different**
set of capped surfaces, including two simple branch points.

**⟨1⟩1.** Each lifted cylinder for a length-$l$ cycle has circumference
$2\pi l$ and length $t_e$. Its vacuum-rescaled propagator differs from
the unit vacuum projector by a trace-class operator of norm
$O(e^{-\Delta_*t_e/l})$, uniformly in the twist.

**Proof.** Cut the cylinder along a generator and assemble $l$ copies
in cyclic order. The lift of the twist may include an integral shift
around the original circle. It contributes a commuting rotation on
the longer circle, and a permutation of ends may be recorded in the
matching. Strip $e^{ct_e/(12l)}$. The remaining trace-norm error is
$\sum_{\Delta>0}g_\Delta e^{-t_e\Delta/l}$, bounded for $t_e\ge1$ by
$e^{-\Delta_*(t_e-1)/l}\operatorname{Tr}e^{-D/l}$.
The same estimate applies on the original cylinder with $l=1$.

**⟨1⟩2.** After all vacuum exponentials are stripped, the closed scalar
on the lift is $\prod_v B_{v,\phi}+O(e^{-\Delta_*t_*/L_\phi})$.

**Proof.** Expand each propagator in an orthonormal energy basis or by
singular values. For fixed unit entries on each end the absolute
contraction is bounded by the product of the vertex tensor norms.
The sum of absolute weights is bounded by the product of the edge
trace norms, even for self-gluings. Telescope replacing each propagator
by its projector using ⟨1⟩1. The finite number of factors and the
bounds at length one control the constant. The remaining contraction
inserts a unit vacuum on every lifted end. P1-FRAME gives this by
filling with the named cap and dividing by $b_l$ there. Conformally
the capped lift extends across a centre by $z=w^l$ in normalized
disc coordinates. The smooth cap metric on top is specified independently
of the singular pullback at that point.

**⟨1⟩3.** Formula (1) holds.

**Proof.** On the base ⟨1⟩2 gives the nonzero leading product
$\prod_v B_v$, hence the denominator after stripping is bounded away
from zero for large $t_*$. Its inverse $m$th power incurs
$O(e^{-\Delta_* t_*})$ error. For each tube the exponential quotient
is $\exp[(c/12)t_e(\sum_j 1/l_{e,j}-m)]$. Since $\sum_j l_{e,j}=m$,
this is exactly the claimed factor. The constants can be maximized
over the finite list of homomorphisms at the fixed degree.

**⟨1⟩4.** Formula (2) holds with the sphere-normalized weight of
P3-TRANSFER and no extra constant.

**Proof.** A nonidentity permutation has
$\sum(l-1/l)\ge3/2$ and therefore costs at least $e^{-ct_*/8}$ on
one edge. For all core holonomies trivial the capped lifts are
unramified and all $b_1$ factors cancel. Killing the core circles
in the fundamental group leaves the free product of the groups
$\pi_1(X_v)$ and a free group of rank
$q=\#\text{edges}-\#\text{vertices}+1$. Indeed cut the graph of pieces
along non-tree edges, identify basepoints along a spanning tree, and
set every boundary loop to identity. The vertex relations become those
of the capped pieces, all conjugation relations on the glued circles
become vacuous and one free path generator remains per non-tree edge.
Thus there are independent vertex homomorphisms and $|G|^q$ choices
of path transports with no effect on the vacuum coefficient. The
identity $g=q+\sum_v g_v$ follows from adding Euler characteristics.
The weight $|G|^{-g}|G|^q$ in (2) of P3-TRANSFER is precisely the product
of vertex weights. All surviving errors have $L_\phi=1$. This proves (2).

**⟨1⟩5.** The connected degree-$m$ ratio
$H_m(X)=(\mathcal T_m\mathcal Z)(X)/\mathcal Z(X)^m$ is predicted to
the same absolute order by
$$
[z^m]\log\!\left(
 1+\sum_{j=1}^m z^j (j!)^{g-1}\prod_v P_{S_j}(X_v)\right).            \tag{3}
$$

**Proof.** Substitute $z/\mathcal Z(X)$ in the formal exponential
identity P3-TRANSFER (5), take the logarithm and use
$\mathcal B_{S_j}=(j!)^{g-1}\mathcal A_{S_j}$. Each fixed coefficient
is a polynomial in the first $m$ entries. Apply (2) simultaneously
to these entries. For example, with just one nonseparating tube the
degree-two prediction is $2H_2(X_v)+1/2$, using
$H_2(X)=2^{g-1}P_{S_2}(X)-1/2$.

**⟨1⟩6.** For a single nonseparating tube of length $t$, put $X_0=X_v$
of genus $h=g-1$, with the two cap centres $p,q$. Let $\mathscr D$
be the set of connected degree-two projections to $X_0$ branched
exactly at $p,q$, up to isomorphism over that base. Use the lifted
exterior and the same two smooth caps $C_2$ for each $Y\in\mathscr D$,
writing $Y$ for the marked projection in the sum. Then
$$
\begin{aligned}
P_{S_2}(X_t)
 &=P_{S_2}(X_0)+e^{-ct/8} C_{\rm br}
       +O(e^{-\Delta_* t}+e^{-(c/8+\Delta_*/2)t}),\\
C_{\rm br}
 &=2^{-h}\frac{b_1^4}{b_2^2}
       \sum_{Y\in\mathscr D}\frac{\mathcal Z(Y)}{\mathcal Z(X_0)^2}.
\end{aligned}                                                         \tag{4}
$$
The contribution with nontrivial core alone, multiplied by $e^{ct/8}$,
converges to $C_{\rm br}$ for **any** gap $\Delta_*>0$. For the full
difference this holds if $\Delta_*>c/8$.

**Proof.** The core takes either value of $S_2$. With trivial core
apply ⟨1⟩4, retaining its $O(e^{-\Delta_*t})$ error. With transposition
core both boundary loops of the cut piece have transposition monodromy,
and the $2h$ handle generators have arbitrary binary images. The
punctured surface relation holds since the product of the two boundary
images is one. Every such action is transitive, and the conjugation
action is trivial. Thus these are exactly $2^{2h}$ marked branched
covers, each admitting two choices on the free matching path when
the tube is restored. The weight $2^{-g}$ becomes $2^{-h}$. In (1)
the only lifted cylinder has $l=2$. This gives the cap norm quotient,
the suppression $c/8$ and the remaining gap $\Delta_*/2$.
If all the capped numbers in the sum are positive real then the
coefficient is strictly positive. In general (4) makes no such assumption.

**⟨1⟩7.** The coefficient on the right of (4) can be specified by
replica experiments independently of the long-tube family.

**Proof.** Approximate $(X_0,p,q)$ with the two marked vertices of
P3-NET. Each branched double over this approximation composes to a
three-point cover by P3-LIFT ⟨1⟩1–2. The marked deformation is
conformal and unchanged on smaller discs about $p,q$. Lift it off
the points and extend there in the unchanged root coordinates.
On the punctured cover multiply the lifted approximating metric by
the fixed ratio of the desired smooth capped metric to the original
punctured pullback. This ratio can diverge at the centres but the
product is exactly the desired metric near them since P3-NET (3)
leaves smaller discs unchanged. It extends smoothly there. On the
remaining compact part convergence is smooth by pullback.
Alternatively approximate each of the finitely many smooth capped
surfaces directly by P3-NET, which uses only cycles of lengths $1,2,4$.
Use continuity after calibration. For the left side take each finite
$t$ first and apply P3-TRANSFER ⟨1⟩5 to the unramified sum. At each
stage take fixed-word microscopic limits before refining the surface,
then the large-$t$ limit last. No rate exchanging these steps is required.

**⟨1⟩QED.** The single-lift law is ⟨1⟩1–3, the finite-group and
connected transfer predictions are ⟨1⟩4–5, and ⟨1⟩6–7 give the
independently accessible two-sheet test.

## Scope of the prediction

The powers and coefficient in (4) are not fitted to the long-tube
observations. They use separately specified capped data, cap norms,
central charge and spectral gap. The hypotheses on Hilbert sewing and
the vacuum are necessary inputs to this derivation. A microscopic
prediction at simultaneous large length and finite size needs remainder
control on the scale of the displayed exponentials.
