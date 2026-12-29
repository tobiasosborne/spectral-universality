# P1-SEW · A microscopic criterion for all fixed permutation words

[Register](../../dag.md#p1-sew) · [Interface](INTERFACE.md) · Proposed for [T0](../../dag.md#t0)

**Inputs.** Let $\psi_N$ be any sequence of finite spin unit vectors.
Fix three ordered positive arc fractions and a common sequence of cuts
approaching them. The estimates below may include the error in using
the limiting coordinates. Fix $n\ge1$ and any word $w$, in the
[replica](../../glossary.md#replica) and
[P3-relative](../../glossary.md#p3-relative) conventions. No
transitivity, realness, Gaussianity, replica symmetry, integrability,
rational chiral spectrum or positivity of tensor entries is imposed.

Use the following three inputs. **C** is a continuum structure.
**M** consists of microscopic matrix and vector tests. **E** specifies
the allowed errors. None compares a closed lattice word to its proposed
continuum value.

### C · Ordinary sewing away from junctions

Assume [P1-FRAME](frame.md) and [P1-HOLES](holes.md) on the indicated
surfaces. In addition assume an ordinary interval cutting rule for this
continuum theory with a chosen physical boundary. An interval from
physical boundary to physical boundary carries a separable Hilbert
space, reflection gives its conjugate, and cutting one such interval
in a smooth surface gives a sum over a paired orthonormal basis with
the other external labels fixed. Use compatible local coordinates
and metric factors so the contraction implements isometric sewing.
Assume finite Hilbert tensors on the following separated pieces. This
is a hypothesis about ordinary surfaces with boundary, including the
specified corner convention. Compare the open-channel rules of
[P1-BR2](../../glossary.md#p1-br2) §3.3, especially (3.19).
No claim is made that every CFT admits the required boundary.

* Choose the metric in P1-FRAME cylindrical up to slightly beyond
  $|z_p|=2R_p$ in disjoint charts. The circle $|z_p|=R_p$ is the
  inner interface with the vacuum. Use a second semicircle at $2R_p$
  in each half as a cut. Its two intersections with the equator
  are **regular** points. Around all six such points choose disjoint
  discs, avoiding the inner circles. For example, in the local
  logarithmic coordinate centred at each intersection the two cut
  lines are orthogonal straight lines. Use a cylindrical metric there
  as in P1-HOLES, with the same interpolation on each sheet.
* Remove a smaller disc at each regular point with the prescribed
  physical boundary. Let the remaining cylindrical length from that
  boundary preparation to the outer regular disc be $t$ (or lengths
  at least $t$). Assume a state $b(0_1+y)$ on each such circle
  before propagation, $b>0$, $y\perp 0_1$, $\|y\|\le B_*$,
  as in P1-HOLES. The type may depend on the regular point.
  The positive-radius holes separate interval endpoints and avoid
  assigning Hilbert factorizations to touching continuum intervals.
  They are auxiliary regulators. $t$ will tend to infinity.
* The ket part **outside** the three $2R_p$ semicircles gives one
  tensor $B^\circ_t$ on the three middle intervals $M_D$ and the
  three outer semicircle intervals $K_p$, trimmed at the regular
  holes. The bra gives its adjoint.
* At $p$ take **one** annulus on the $\ell$-fold local cyclic cover
  between $R_p$ and $2R_p$. The outer boundary has $\ell$ ket and
  $\ell$ bra intervals on $K_p$ alternating around it, separated
  by the portions of the removed regular discs. Insert the unit
  vacuum $0_\ell$ at the inner circle. The ordinary tensor, read as
  an operator from the ket auxiliary labels to the bra labels in
  the contraction, is $J^\circ_{p,\ell,t}$. In detail, order the
  bra half-annuli by $j_1,\ldots,j_\ell$ and the ket half-annuli
  by $\sigma_{\rm prev}(j_1),\ldots,\sigma_{\rm prev}(j_\ell)$.
  The bra at slot $k$ touches ket $k$ at the preceding side and
  ket $k+1$ at the following side. This rule specifies a local
  disc calculation without reference to another junction. The
  matrix element contracts the coefficient of $\overline{B^\circ_t}$
  at its row and the coefficient of $B^\circ_t$ at its column.

These pieces use only one ordinary cut hemisphere and one type of
annulus per junction and length. The continuum limit of an exterior
**lattice** network on every cover is not an input.

### M · Microscopic tests before closing the replica word

At each $N,t$ supply the maps $E_p$, single-copy vector $B$ and arc
isometries of [P1-LOCAL](local.md), independent of the word. Compare
the middle and auxiliary legs with C in common Hilbert spaces, by
isometries on both sides and zero extension if necessary. Compute
$J_{p,\ell}$ by the mixed cyclic traces in P1-LOCAL step 1 with
positive $\lambda_{p,\ell,N,t}$ common to every use. The required
comparisons are only $B$ against $B^\circ_t$ and each $J_{p,\ell}$
against $J^\circ_{p,\ell,t}$. For example, the latter estimates may
be obtained from [P1-RADIAL](radial.md), steps 1–4, by testing one
array of transfer matrices and its terminal map. One can instead
compute the mixed traces directly. Only lengths occurring in $w$
and length one are needed.

### E · Error type and quantifiers

Let $L_w=\prod_i\lambda_{p(i),\ell_i,N,t}/\lambda_{p(i),1,N,t}^{\ell_i}$
as in [P1-cycle](../../glossary.md#p1-cycle). Use the right side of
P1-LOCAL (3) as $e^{\rm mic}_w(N,t)$, with the norm substitution
there to avoid needing any closed scalar of positive genus. Require
its denominator test $s_->0$. Use the right side of P1-HOLES (1)
as $e^{\rm reg}_w(t)$ with only the six **regular** holes propagated,
and unit vacua at the three original types. Require its $u<1$.
The exterior and $A_1$ in this latter estimate use the fixed **outer**
regular discs. For a finite estimate no limit is required. For the
limit take either of the following.

1. Choose $t=t_N\to\infty$ with both errors going to zero.
2. At every sufficiently large fixed $t$, require $\eta=o(L_w)$,
   $B\to B^\circ_t$ strongly, bounded weak convergence of the local
   tests as in P1-LOCAL step 5 and $s^\circ>0$. Then a common
   slowly increasing diagonal exists for all fixed words if these
   tests hold for every fixed length. This gives existence, without
   a numerical growth rate. When $L_w$ is independent of $t$ no
   diagonal choice is necessary.

For fixed geometry $e^{\rm reg}_w(t)=O_w(e^{-\Delta_*t})$ by
P1-HOLES. The microscopic norm budgets may depend on $t$.

**Output.** With $X$ the oriented cover and $G_w(R)>0$ from
P1-FRAME, the following inequality holds on every admissible comparison:

$$
 \left|\frac{W_N(w)}{L_w G_w(R)}-\mathcal Z(X,h_X)\right|
 \le e_w:=\frac{e^{\rm mic}_w(N,t)+e^{\rm reg}_w(t)}{G_w(R)}.
                                                                    \tag{1}
$$

In particular the normalized complex values converge in E, including
at zeros. At a nonzero value $z$ the relative error is at most
$e_w/|z|$. In the layer regime P1-RADIAL (4) supplies the raw
cutoff powers with explicit allowance for drift. Equation (1) is
conditional on C, M and E. It makes no claim that identifying a
low-energy spectrum verifies the tests.

**⟨1⟩1.** Contracting the continuum pieces by the instructions of
P1-LOCAL step 2 gives the $Y_w$ of P1-HOLES with only the auxiliary
regular holes propagated.

> **⟨2⟩1.** The pieces assemble the exterior with precisely these
> holes and vacuum circles, including for nonuniform cycle partitions.
>
> **Proof.** Glue each middle interval by the permutation for its
> arc. At each end the next side of bra $j_k$ goes to
> $\sigma_{\rm next}(j_k)=\sigma_{\rm prev}(j_{k+1})$, giving the
> cyclic annulus of C. At a regular point the same arc gluing occurs
> on both sides, so each removed disc has $n$ separate lifts.
> The outer semicircle intervals attach to the same ket and bra as
> in P1-LOCAL. This is the gluing of
> [P3-TRIPLE](../phase-03/triples.md) step 2 with the described discs
> removed. Each inner boundary sees one vacuum with the cap phase of
> P1-FRAME. Rotating a cyclic starting point has no effect.
>
> **⟨2⟩2.** All interval sums may be made in this order.
>
> **Proof.** In the final expansion each summed index occurs at
> exactly two distinct tensors, including when a cycle has length
> one. Take absolute values. At fixed other indices sum one label
> using Cauchy–Schwarz on the two tensors that contain it. Replace
> each by its square-sum norm in that variable. Repeat for all
> variables. The bound is the product of the original Hilbert
> norms, with the annular tensors read in their Hilbert tensor
> norms for this step. Monotone convergence gives the bound for
> infinite bases. Thus the expansion is absolutely convergent and
> iterating the single-cut rule of C is legitimate. In particular
> no unproved continuity of a trace on arbitrary bounded operators
> is used.
>
> **⟨2⟩QED.** The geometry in step 1 and the contraction in step 2
> identify $F_w(B^\circ_t,J^\circ_t)=Y_w$.

**⟨1⟩2.** The one-sheet scalar $s^\circ=Y_1$ is strictly positive at
all sufficiently large $t$, and
$|Y_w/Y_1^n-\mathcal V_w(R)|\le e^{\rm reg}_w(t)$.

**Proof.** At one sheet the construction is a reflected double of
the ket with its prescribed physical boundaries and inner unit
vacua. Equivalently replace those vacua by the corresponding caps
and divide by positive cap norms. The scalar is real nonnegative by
the interval pairing and reflection on the reflection-symmetric
metric, chosen throughout C. P1-HOLES step 3 also gives
$Y_1/(\prod\lambda^{\rm reg})$ within $E_1<A_1$ of $A_1>0$, so it
is nonzero. The regular factors cancel exactly in the ratio by
P1-HOLES step 5. Apply its (1).

**⟨1⟩3.** Equation (1) holds.

**Proof.** P1-LOCAL (3) bounds the difference of $W_N/L_w$ and
$F_w(B^\circ_t,J^\circ_t)/(s^\circ)^n$ by $e^{\rm mic}_w$.
Steps 1–2 and P1-FRAME (1) give the asserted estimate. The finite
state and its conjugate were used without replacing them by moduli.

**⟨1⟩4.** Both limit prescriptions in E imply the stated convergence.

**Proof.** For the first use (1) at fixed positive $G_w(R)$. For the
second, at fixed $t$ the estimates of P1-LOCAL steps 3–5 imply
$e^{\rm mic}_w\to0$ with suitable finite-rank compressions. Enumerate
the countably many words. At stage $j$ choose $t_j>j$ large enough
that the regular errors for the first $j$ words are at most $1/j$,
and then a strictly increasing threshold $N_j$ beyond which all
those microscopic bounds hold to $1/j$ at this $t_j$. Use the
stage-$j$ comparisons until the next threshold. The choices use
error bounds alone. With $t$-independent $L_w$, take the limit
superior at fixed $t$ and then let $t\to\infty$.

**⟨1⟩5.** The same estimates allow finite lists, compact sets of
separated cuts or a specified growing family if the corresponding
supremum of the right side of (1) tends to zero.

**Proof.** Apply (1) pointwise. At fixed degree, uniform bounds on
the exterior norms, inverse one-sheet vacuum values, $B_*$ and
$G_w^{-1}$ suffice for the regular portion, by P1-HOLES (1).
For uniformity of the weak tests at fixed $t$ one needs common
finite-rank tail and compressed-operator bounds in P1-LOCAL (2).
For growing degree the explicit counts, norm powers and denominators
in the cited estimates must be kept. Relative bounds also need a
uniform nonzero lower bound on the relevant targets, or direct
vanishing of $e_w/|z|$.

**⟨1⟩QED.** Steps 1–3 prove the finite inequality. Steps 4–5 give
the orders of limits and uniformity. This is a sufficient criterion
for T0. The independent physical question is whether a given
microscopic family realizes its single-copy tensor, ordinary
boundary and local cycle estimates.

## What information has been used?

No measurement at a second set of macroscopic cuts is assumed.
The auxiliary legs are mathematical tests on a candidate sequence,
possibly requiring state tomography or information on its preparation.
The nontrivial local continuum comparisons use only genus-zero pieces
with open legs. Closing the many-copy high-genus geometry follows by
contraction. The functional norm in the explicit regular error can
cost a high-genus double. Its **finiteness** suffices for the qualitative
fixed-word result. These statements do not deduce ordinary boundary
sewing from closed partition functions. A separate direct construction
can bypass the tests on the auxiliary semicircles when the single-copy
wavefunction is already given in an interval basis.
