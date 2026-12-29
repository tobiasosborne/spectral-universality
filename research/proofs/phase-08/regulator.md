# P8-BLOCK · Can one supplied-theory regulator handle growing product diagrams on few sites?

[Register](../../dag.md#p8-block) · [Exact tiles](tile.md)

**Inputs.** Start with the **supplied ordinary boundary theory** of
[P1-BLOCK](../phase-01/compression.md) and
[P1-GRID](../phase-01/grid.md), on **one fixed grid of three cuts**,
with the positive unit-vacuum boundary coefficients of P1-GRID step 1
at lengths $1,2,4$, vacuum gap $\Delta_*>0$ and $c\ge0$. Use (1)
of [P1-HOLES](../phase-01/holes.md) at the three fixed outer discs,
and standard smooth Hilbert sewing also on cuts of the perforated
pieces in step 2. Require finite Hilbert tensors with their usual
adjoints on the finitely many piece types used there. This is
supplied, for example, by the ordinary collared representation after
the stated circumference identifications and frame changes.
Assume the metric choices and ordinary interval sewing of P1-BLOCK,
so the raw permutation of the normalized one-copy open tensor is
computed by gluing the smooth physical-boundary surfaces.

Fix $a$, an even mesh $D$ in [P8-TILE](tile.md) and a finite
set of positive integer widths for the torus grids, including one.
At each size use just this same tripartition. Allow the following
**unbounded** collection of words.

* Every closed matching of the four-ended vertex and its adjoint,
  with all inserted $k_e\ge1$ and arbitrary allowed twists, and
  the reflected double $B$ of [P8-RATIO](quotient.md).
* All torus grids $Z(b/d+ik)$ at the listed widths $d$,
  arbitrary $k\ge1$, and the rotated index-two square. Include
  the ordinary rectangles. Equivalence of the straight period
  choices is as in [P3-TORUS](../phase-03/torus.md).

Let $t=\log(1/\epsilon)$ for the physical hole radius $\epsilon$,
with $t$ independent of site count. Put $\nu=\Delta_*/4$,
$x_j=c(j-1/j)/12$, and let $X_f$ be the sum of $x_j$ over
relative cycles. Use the fixed smooth frames of P8-TILE or the
flat torus. All implicit constants may depend on the supplied
theory, fixed cuts, widths, vertex profile and collar parameter,
but not on graph size, word degree or $t$. To compute numerical
budgets require numerical bounds on the indicated fixed norms,
gaps, positive factors and the constants in P1-BLOCK.

**Output.** For all sufficiently large $t$ there is **one** pure
state on three blocks of $O(1+t)$ qubits each with
$$
 W_t(f)=B_f e^{-X_f t}(Z_f+\eta_f),\qquad
 e^{-Cn}\le B_f\le e^{Cn},\qquad
 |\eta_f|\le e^{Cn-\nu t},                                  \tag{1}
$$
simultaneously for all the indicated words of $n$ copies.
The $B_f$ are positive and factor in exactly the pattern of
P8-RATIO (2) after removing $e^{-X_f t}$. For a graph of $V$
vertices and torus degree $m$ or a pure torus word ($V=0$),
$$
 X_f=(7c/8)m+(c/8)V,\qquad n=4m .                            \tag{2}
$$
In particular normalized errors vanish exponentially in $t$
uniformly through $n=o(t)$. For $c>0$ the linear order of
sites in $t$ is necessary for this specified raw square law.
There is no assertion of a fixed interaction, an efficient state
synthesis, growing menus of cylinder widths, or all moving cuts.

**⟨1⟩1.** At positive radius, before compression, the exact
permutation overlap of the one-copy vector $\Phi_\epsilon$ of
P1-BLOCK has the scaling form of (1). Its normalized error is
bounded by
$$
 \frac{\|C_f\|}{A_1^n G_f}
 \left[
   (1-u)^{-n}\sqrt{(1+C_0 e^{-2\nu t})^{3n}-1}
      +(1-u)^{-n}-1
 \right],\qquad 0\le u\le C_0 e^{-\nu t}.                   \tag{3}
$$
Here $C_f,A_1$ are the exterior functional and positive one-sheet
value of P1-HOLES and $G_f$ is the metric conversion of P1-FRAME.

**Proof.** Use the exact finite-radius sewing in P1-GRID step 2,
before any fixed-word asymptotic estimate. Each lifted physical
boundary has length type $1,2$ or $4$. The vacuum coefficient
of a sufficiently propagated boundary has its fixed positive
constant times $e^{cT/(12j)}$ at type $j$ and the orthogonal
remainder relative to it is $\le C e^{-\Delta_*t/j}$, since
$T=t+O(1)$ with all outer radii fixed. There are at most $3n$
circles. Apply P1-HOLES (1), replacing the normalized amplitude
by its exterior norm bound. This gives (3) after division by
$G_f$. Each local ratio contributes a fixed positive number
times $e^{-x_jt}$, including the fixed outer-radius factors.
The product of these constants times $G_f$ is $B_f$.
P8-TILE (3) and [P1-LIFT](../phase-01/lifts.md) step 2 give
the stated factorization and exponential bounds. In particular
$G_f^{\pm1}\le e^{C n}$. The square has
$2x_4+2x_2=7c/8$ and each of $2V$ simple points replaces
two order-two cycles by one order-four, costing $x_4-2x_2=c/16$.
This proves (2). All these calculations use the common local
frame. The choice of interpolated metric away from the little
discs can be made separately for the estimate, since the
physical-boundary numerator and denominator are an unramified
lift there, as in P1-BLOCK step 1 and P1-GRID step 2.

**⟨1⟩2.** For these words $\|C_f\|\le e^{C n}$ uniformly.
Consequently (3) is bounded by $e^{C' n-\nu t}$.

**Proof.** Choose the fixed outer discs sufficiently small. In
the square torus they lie over small neighbourhoods of the
two-torsion points, whose real coordinate is zero or one half
modulo one. On an inserted cylinder with log coordinate
$w=s+i\theta$ of length $2\pi k$, formula P8-TILE (2)
gives $p=1/2+Dw/(2\pi)$. Cut at
$$
 s=\pi/(2D)+2\pi j,\quad 0\le j<k,\qquad
 s=2\pi k-\pi/(2D).
$$
Their torus real parts are $3/4$ and $1/4$. Small collars avoid
all the holes. Use a base metric inducing flat product collars
there, which is possible away from the cone points by the
square quotient. Pieces between cuts have only two lengths,
with repeating hole data. The vertex with its short end strips
also has only finitely many types, since twists are modulo $D$.
The same decomposition on a torus at width $d$ uses cuts a
full time unit apart with the analogous offset. A length-one
torus and the distinguished double and rotated square can be
handled as individual fixed pieces. Thus every remaining
network has $O(n)$ pieces from a finite library, with **no
self-edge** at the piece level. Even a cylinder returning to
the same vertex has an intervening piece.

The norm of a partially contracted network of Hilbert tensors
without self-edges is bounded by the product of their norms.
Merge two adjacent tensors, summing all their common indices
at once. Cauchy–Schwarz bounds the squared norm of the result
by the product of their squared norms. The same estimate for
absolute entries and finite truncation proves convergence.
No self-edge is created by this merge. Iterate and multiply
over components. Apply to the external circles left open in
$C_f$. In (3) now use $(1+z)^b-1\le b z e^{bz}$ for $z\ge0$
and $(1-u)^{-n}-1\le2nu e^{2nu}$ for $0\le u\le1/2$.
All polynomial factors in $n$ fit in the exponential constant.

**⟨1⟩3.** There is a second cut, on **whole replica edges**,
which controls compression. The elementary open tensors here
are one four-ended vertex and a single length-$2\pi$ cylinder
for each prescribed width. Their reflected doubles are fixed
closed words. Their Hilbert–Schmidt norms on the arc indices of
the **uncompressed** vector satisfy
$$
 \|U_P(t)\|\le C_P e^{-X_P t},\qquad
 X_F=(7c/8)4aD^2+c/8,\quad X_{\mathrm{tube},d}=(7c/8)d^2.    \tag{4}
$$
In (4) $X_P$ is half the exponent of the corresponding double.

**Proof.** Cut the vertex at its prescribed boundary and cylinders
at successive integer multiples of $2\pi$, without displacing the
cuts as in step 2. The image of each cut lies on the vertical
line of real part $1/2$ in the square torus, a union of whole
real edges of the quarter-turn decomposition. Rotations at the
chosen twists are translations by whole lattice units. Thus one
cuts between triangles, leaving exactly their arc indices at the
boundary. Each open tensor is a contraction of a fixed number of
normalized $\Phi_\epsilon$ and conjugates. Its Hilbert–Schmidt
norm squared is the contraction obtained by gluing in its reflected
copy along those same indices. The torus reflection $p\mapsto-\bar p$
across the seam induces complex conjugation on the quotient.
Consequently the word of the doubled piece is the one of the
geometric reflected double in P8-TILE, or a torus at width $d$
and height two. The equality here is finite tensor algebra and
does not identify microscopic indices with cylinder states.
Steps 1–2 on these finitely many doubles prove (4). A twist only
relabels the exposed legs. The exponents in (4) sum to (2) on
every tiled matching. For a torus they sum to its exponent too.

**⟨1⟩4.** For any fixed $b_0>0$ a one-copy product projection
onto three spaces of $O(1+t)$ qubits each changes the normalized
vector by at most $C e^{-b_0t}$.

**Proof.** In P1-BLOCK (1) choose the open energy cutoff
$E_o=H t^2$ with $H$ a sufficiently large **constant** that
the omitted probabilities on the three legs are
$O(e^{-2b_0t})$. Use P1-BLOCK steps 5–7 for the simultaneous
normalized projection. Its rank per interval is $\le C e^{C\sqrt H t}$.
Embed the retained spaces isometrically into three equal blocks
of qubits. Arc permutations on entire blocks give the same
contractions. This choice needs only the supplied single-copy
marginals and the fixed constants.

**⟨1⟩5.** Choose $b_0>\nu+\max_P X_P$, enlarging it further
to cover the exponents of the finitely many exceptional whole
words of step 2. The resulting projected vector satisfies (1)
at every degree.

**Proof.** On each fixed open piece telescope its triangle tensors.
All unchanged triangle norms are one. There is no self-edge
of a triangle since a ket always meets a bra across an uncut
edge. The partial contraction estimate of step 2 therefore bounds
the open tensor error by its fixed number of triangles times
$C e^{-b_0t}$. This comparison takes place in the original arc
spaces by embedding the projected vector there. By (4), after
multiplication by $e^{X_P t}$ both piece norms are bounded and
their difference is $O(e^{-\nu t})$. Contract the scaled pieces
with the actual matching. Each positive integer-length edge
contains at least one separate cylinder piece, so there is no
self-edge, including at a returning tube. A pure torus of length
at least two is a cycle of such pieces. Telescope again using
step 2, at cost $e^{C n-\nu t}$ in absolute value for the
scaled contraction. Return the factor $e^{-X_f t}$ and use
$B_f^{-1}\le e^{Cn}$. Exceptional whole words use the direct
triangle estimate with the enlarged $b_0$. Combined with step 2
this gives (1) for the very same vector at every order.

**⟨1⟩6.** If $c>0$ any equal-arc qubit realization of the
specified square law needs at least
$7ct/(16\log2)-O(1)$ sites.

**Proof.** At $N$ qubits in three equal blocks,
[P8-CAL](calibration.md) (3) implies $W_4\ge2^{-2N}$.
By (1)–(2) at the square, $W_4=O(e^{-7ct/8})$.
Take logarithms.

**⟨1⟩QED.** The continuum truncation loss is bounded uniformly in
step 2. The independent replica-edge cut in steps 3–5 keeps the
one-copy projection cost linear in $t$ by charging the exponent
of a **fixed piece**, not of the entire graph, to its local
replacement. Step 6 proves optimal linear order for the specified
raw law. If instead padding to $N$ sites at radius $1/N$, (1)
becomes $e^{Cn}N^{-\Delta_*/4}$ for the normalized bias at these
fixed cuts, uniform in this word family. The construction does
not infer such a bound from any fixed-chain assumption, or
from the increasing-grid diagonal choice of P1-GRID. It uses
a supplied boundary theory, fixed widths and one fixed cut triple.
