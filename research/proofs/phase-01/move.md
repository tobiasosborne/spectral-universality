# P1-MOVE · Can cycles at one cut approach it from different positions?

[Register](../../dag.md#p1-move) · Proposed continuity and regulator lemma

**Inputs.** Start with [P1-GRID](grid.md) and its ordinary
boundary assumptions, including the disc scaling law. Assume in
addition that the closed smooth $\mathcal Z$ of
[P4-frame](../../glossary.md#p4-frame) is continuous on positive
smooth metrics in $C^\infty$ on a fixed oriented surface. A modulus
on the specific compact families below suffices for rates. No
microscopic triple limit is imposed. Use any fixed finite cyclic
grid with $q\ge3$ points on the equator and the projective coordinates
of [P1-BLOCK](compression.md), taken by rotation from one chart.
For the first part allow a permutation per elementary interval
on $n$ copies, forming a word $v$. The relative permutations are
always previous inverse times next, with the ket above. Let
$f:X\to S^2$ be the resulting oriented cover. Index by $i$ just
the **ramified points on $X$**, with local degrees $\ell_i>1$,
target coordinates $z_i$ and dimensions $x_{\ell_i}$. Write
$X_v=\sum_i x_{\ell_i}$, $R_v^{\rm ram}=\sum_i(\ell_i-1)$,
$k_v=\max(\{1\}\cup\{\ell_i\})$. The symbols $k_\ell$ **with
integer subscript** denote the log double-cap Weyl integrals of
[P1-FRAME](frame.md), not this maximum.

Here is a local way to compute a complex number $\mathcal A(f)$.
Choose **disjoint source** neighbourhoods in which the map in
$z_i$ is an $\ell_i$th power onto a disc. These image discs may
overlap. For each choose a small coordinate radius $R_i>0$.
On a separate copy of the unit round sphere with metric $h_0$,
change to $|dz_i/z_i|^2$ in an annular neighbourhood of $R_i$,
continuing out to $h_0$ by a smooth interpolation supported in the
image disc. Fill inside $R_i$ with the unit radial cap of P1-FRAME.
Call the resulting smooth metric $e^{2u_i}h_0$ and let $I_i=L_{h_0}(u_i)$.
On $X$ start with $f^*h_0$ off the ramified points, making the same
change in the corresponding **source** annulus and filling with the
cap of circumference $2\pi\ell_i$ in the root chart
$z_i=R_i\xi^{\ell_i}$. This gives a smooth positive metric $h^*$.
Define
$$
 \mathcal A(f)=\mathcal Z(X,h^*)\prod_i R_i^{-x_{\ell_i}}
       \exp\left(-\ell_i I_i+\tfrac12(\ell_i k_1-k_{\ell_i})\right).
                                                                  \tag{1}
$$

**Output.** Formula (1) is independent of these radii and interpolations.
At a three-cut word it equals $D_w(P)z_w$ of P1-GRID.
At fixed grid the normalized projected tensor of P1-GRID step 3
has the following generalization of its estimate, for **every**
finite grid word:
$$
 W_N(v)=g_b^{-R_v^{\rm ram}}N^{-X_v}
       \left(\mathcal A(f)+O_{q,v}(N^{-\Delta_*/k_v})\right).    \tag{2}
$$

Fix an ordinary three-cut word $w$. Independently move each of
the **disjoint cycles** of a relative permutation to a point
near the original junction, with the same side orientation. The
intermediate arc labels multiply the corresponding disjoint cycles
in order. As the displacements tend to zero the resulting
$\mathcal A(f')$ tends to $\mathcal A(f)$, including at a zero.
This holds uniformly on compact sets of separated original cuts
at fixed $w$, without any lower bound on the separation of distinct
cycles within a group. No claim concerns the collision of cycles
with common support.

**⟨1⟩1.** The formula is independent of the choices claimed.

**Proof.** In an interpolation change supported off the cap the
additional closed Weyl integral on the source annulus is $\ell_i$
times its base counterpart, by unramified pullback. This cancels
in (1), by the Weyl cocycle. To shrink the radius keep a longer
cylindrical region. The local computation in P1-FRAME steps 2
and 6 changes the source exponent by $c\log(R_i/R'_i)/(12\ell_i)$
and the subtracted base term by $-\ell_i c\log(R_i/R'_i)/12$.
This cancels the change of $R_i^{-x_{\ell_i}}$. Changes may be
compared at smaller common discs and radii. All computations use
multipliers and remain valid at a zero. The same profile change
in a cap and its double cancels as in P1-FRAME step 5. All of
these changes are local on the source.

**⟨1⟩2.** On a fixed grid, the unit-vacuum exterior scalar divided
by its one-sheet value to power $n$ is
$\mathcal A(f)\prod_i R_{p(i)}^{x_{\ell_i}}$, using one radius per
target mark and sufficiently small disjoint **target** discs.

> **⟨2⟩1.** The Euler and cap normalization proof of P1-FRAME applies
> with all $q$ junctions, including nontrivial ones.
>
> **Proof.** Glue the $n$ discs of each colour along their $q$ edges.
> The argument of [P3-TRIPLE](../phase-03/triples.md) step 2
> identifies an $\ell$-fold root chart at each relative cycle,
> since only the two adjacent edges are used there. With $b$
> the total number of cycles including fixed points, the Euler
> count is $\chi(X)=b-(q-2)n$ from $2n$ faces and $qn$ edges.
> In the cap calculation the power of the unit sphere value in
> the exterior amplitude is therefore $(1-q/2)n$ and cancels.
> The remaining double-cap exponent in the ratio is
> $\tfrac12\sum_i(\ell_i k_1-k_{\ell_i})$.
>
> **⟨2⟩2.** The lifted metric change at each unramified preimage
> cancels the corresponding base exponent.
>
> **Proof.** The fully capped metric differs from $h^*$ by
> ordinary copies of the smooth change on each regular disc.
> Each contributes its own $I_p$ to the exponent. The $n$ base
> copies subtract $n I_p$, leaving
> $-\sum_{i:p(i)=p}\ell_i I_i$ since the preimage degrees sum to
> $n$. Summing gives (1) without its radius powers.
>
> **⟨2⟩QED.** The two steps give the normalized exterior scalar.
> By step 1 on the main level it may be computed with larger
> disjoint source charts even if their images overlap.

**⟨1⟩3.** Equation (2) holds.

**Proof.** In P1-GRID steps 1–3 the open labels may be permuted
on each separate interval, by exactly the same normal-convergence
argument. The unramified physical-boundary sewing is unchanged.
There is one cylinder per relative cycle with the local factors
and error of those steps. The only other input was the normalized
exterior scalar, now supplied by step 2. Hence (2), including
truncation since there are still only $q$ open legs and the
permutation has norm one. At three junctions the expression in
P1-SHAPE (2) gives $\mathcal A(f)=D_w(P)z_w$. Any number of
unused cuts leaves (1) unchanged.

**⟨1⟩4.** The moved covers are represented on the same smooth
source with maps converging smoothly away from the unchanged
root-coordinate description of their centres.

> **⟨2⟩1.** Carry out the moves on disjoint source discs.
>
> **Proof.** In a fixed target neighbourhood about a junction
> each cycle has its own source power disc. On that disc alone,
> postcompose $f$ with a small diffeomorphism $H_i$ of the target
> disc, identity on an outer annulus. Take it on an inner disc
> to be the small equatorial rotation carrying the old position
> to its desired one, and cut its displacement off smoothly
> between the two circles in a real coordinate. Use a cutoff
> invariant under conjugation. The maps preserve the real locus
> and both sides, and converge in $C^\infty$ to the identity.
> For small moves they are diffeomorphisms by the derivative
> bound on the displacement, extending by identity. This is the
> local source operation used for a different purpose in
> [P3-NET](../phase-03/net.md) step 3. Use the new maps as
> complex charts on the transition annuli and the original
> structure elsewhere. The descriptions agree near the inner
> and outer rims. In particular the new structure varies
> smoothly, and the original one remains near each ramification.
>
> **⟨2⟩2.** The map so obtained is the indicated split word.
>
> **Proof.** On each sector a lifted half-disc stays on its own
> side and covers the same target half-disc. Its two equatorial
> gluing rules switch at the image of its own centre. The
> switching sets of sheet labels at that original junction
> are disjoint. Hence sorting the new centres inserts exactly
> those cycle factors in order. Additional regular preimages
> of a neighbour's centre are ordinary interior or edge points,
> and coincident new centres simply share one branch value.
> All arc labels outside the target neighbourhood are unchanged.
>
> **⟨2⟩QED.** The construction handles arbitrarily different
> displacement scales within the group. No common map on the
> smooth base is used to separate coincident values.

**⟨1⟩5.** The asserted convergence of $\mathcal A$ holds.

**Proof.** Keep fixed positive source chart sizes, with the
smoothing supports inside the inner rotation regions of step 4.
Use the rotated projective coordinates on the target. Then $I_i$
and $R_i$ are unchanged, as are the metrics on the filled charts.
The remaining metrics $h^*$ are smooth pullbacks by maps converging
smoothly on the unramified region. The limit is a positive smooth
metric everywhere. Apply the assumed continuity to (1).
If the original triple varies in a compact separated set, any
sequence has a subsequence converging to a separated triple.
Perform the same disc construction from that limiting triple
for both original and moved maps. This proves uniform convergence
by contradiction. With a modulus on these families in a fixed
$C^k$ norm the metric perturbation is $O(\max_i|\delta_i|)$,
where $\delta_i$ are the angular displacements. Indeed the charts
in the inner discs are fixed after rotation, and the pullback on
the fixed transition annuli is smooth in these parameters.

**⟨1⟩QED.** Steps 1–3 give the source-local formula and its
finite-grid realization. Steps 4–5 establish continuity at
disjoint collisions. The constants in (2) need not be uniform in
$q$ or a degenerating marked configuration. In using this result
one must take the size large enough for each finite list before
refining the grid.
