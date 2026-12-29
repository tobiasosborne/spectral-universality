# P1-SLOTS · Can every literal cut be realized with fixed local dimension?

[Register](../../dag.md#p1-slots) · Proposed construction

**Inputs.** Use [P1-GRID](grid.md) and [P1-MOVE](move.md),
including smooth continuity and the physical boundary hypotheses
there. Fix $N$ qubits in a ring. For a grid of $q$ cells first
form the normalized projected $q$-leg vector at radius $1/N$,
without yet choosing where within each cell to store its qubits.
Use $h_N\ge1$ payload qubits per cell, padding as needed, with
$h_N=O(1+\log^{3/2} N)$ by [P1-BLOCK](compression.md) step 5.
The encoding below replaces the placement in P1-GRID steps 5–6.
It is independent of every cut and word. The finite argument in
steps 1–3 applies to **any** input state on these $q$ payloads.

**Output.** There is one sequence of $N$-qubit pure states with
the following property. For every fixed $w$ of any degree and every
fixed $\delta>0$, **all** integer cuts with minimum arc fraction
at least $\delta$ have
$$
 W_N(w)=N^{-X_w}g_b^{-R_w^{\rm ram}}
           D_w(P)\left(\prod_i t_{p(i),\ell_i,N}\right)
                 \big(z_w+o_{w,\delta}(1)\big).                 \tag{1}
$$
Here $P$ denotes the **literal** angles of those cuts, the notation
for the geometric factors is that of P1-GRID, and the real numbers
$t_{p,\ell,N}$ are computed solely from a local slot layout and the
cut, with $2^{-\ell}\le t_{p,\ell,N}\le1$ and $t_{p,1,N}=1$.
Errors are uniform on the stated set. In particular every sequence
approaching fixed positive fractions is covered. No exceptional set
of angles or rounding to a grid is required. At identical cuts
all additional factors cancel on unbranched lifts. Thus the qubit
states have the signed thermal conclusions of [P1-THERM](thermal.md)
for **all** these cuts. They may also be calibrated by the
positive inverse pairs of [P1-CAL](calibrate.md).
There is still no prescribed local Hamiltonian in this result.

### Proof

**⟨1⟩1.** There is a per-cell isometry implementing a coherent
choice between two storage locations, with a record at both ends
of each location.

**Proof.** Put $b_N=\lceil\log_2^2 N\rceil$ and use two disjoint
successive slots of $h_N+2b_N+2$ qubits each in the cell.
Each slot has the ordered registers
$$
 \text{flag},\quad L,\quad\text{payload},\quad R,\quad\text{flag},
 \qquad |L|=|R|=b_N .
$$
Here $|L|$ and $|R|$ count qubits. In an occupied slot both flags
are one and the $L,R$ registers contain $b_N$ independent Bell
pairs $(|00\rangle+|11\rangle)/\sqrt2$ across the payload. The
vacant slot is entirely zero. Map a vector $v$ of the payload to
the sum, divided by $\sqrt2$, of $v$ stored in slot one with
slot two vacant, and $v$ stored in slot two with slot one vacant.
These two maps are isometries with orthogonal ranges by the flags.
No copy of the payload remains in the vacant slot. All other
sites are fixed product vectors.

**⟨1⟩2.** Suppose no two cuts lie in a common cell. At a cut $p$
call the two portions of its cell previous and next in cyclic
order. A cut exactly on a cell boundary may use the cell beginning
there. Put $m_-,m_+$ equal to the numbers of whole slots on the two
sides. There is at most one split slot. In the contraction of a
relative cycle of length $\ell>1$, the flags allow exactly the
following alternatives when their specified slots exist.

| Occupation on the cycle | Weight after flags and Bell registers | Permutation read on the payload |
|---|---|---|
| Entirely on previous side | $(m_-/2)^\ell$ | Previous |
| Entirely on next side | $(m_+/2)^\ell$ | Next |
| Split slot, entire payload on one side | $2^{-\ell}2^{-a(\ell-1)}$ | That side |
| Split slot, cut in the payload | $2^{-\ell}2^{-b_N(\ell-1)}$ | Split |

In the third row $a$ counts Bell pairs with opposite endpoints
on the two sides. The last two rows are mutually exclusive.

> **⟨2⟩1.** The occupation category is constant on the cycle.
>
> **Proof.** Order the incident labels as in
> [P1-LOCAL](local.md) step 2. A bra occurrence reads previous
> flags from ket $t$ and next flags from ket $t+1$. The two
> flags of a split slot must agree in every bra. Thus its
> occupation indicator is equal at $t$ and $t+1$, hence constant.
> In its absence the bra must see exactly one whole occupied
> slot. It reads a previous whole slot precisely when ket $t$
> has one there and a next whole slot precisely when ket $t+1$
> has one there. This forces the previous-versus-next choice
> to be constant as well.
>
> **⟨2⟩2.** The weights and payload rules are those of the table.
>
> **Proof.** The two coefficients per incident ket and bra slot
> choice give $2^{-\ell}$ on a cycle. When the side is fixed,
> there are independently $m_\pm$ choices on each ket, with
> the matching bra determined. In a split occupied slot there
> is only one choice per copy. Each Bell pair on one side
> contributes one. A crossing pair gives the power sum
> $2(1/2)^\ell=2^{1-\ell}$ by contraction in its Schmidt basis.
> If the payload is split, every pair crosses. All payload bits
> read exactly the permutation of their own side.
>
> **⟨2⟩QED.** The alternatives are exhaustive by step 1 and
> give the displayed weights by step 2. For length one both
> permutations already agree on this label, so summing the
> choices gives one and the common payload rule even through
> its interior.

**⟨1⟩3.** Sum the weights in the first three rows to define
$t_{p,\ell,N}$, using one at length one. Let $T_w$ be the product
of these factors. With independent choices on the cycles among
those three rows, with probabilities proportional to their weights,
one has the exact estimate
$$
 \left| W_N(w)-T_w\,\mathbb E_v W_{\rm payload}(v)\right|
           \le 3n\,2^{-b_N}.                                    \tag{2}
$$
The word $v$ acts on whole cells. At a given cut each nontrivial
cycle of $w$ has moved independently to the **start or end** of
the cell containing that cut. The expectation is over these
locations, not a random preparation of the physical state.

**Proof.** At least one slot is whole, giving the lower bound on
$t$, and the sum of all rows is at most one. For each fixed pattern
of choices every physical payload bit is still paired by a
bijection of the replicas. Indeed the images of one relative
cycle under the two arc permutations coincide as sets and are
disjoint from the other cycles' images. A cut in a payload
may use two different bijections on its parts. Such a mixed
contraction is an expectation of a unitary in a unit product of
replicas and has absolute value at most one. The total weight of
patterns using the fourth row at least once is at most the sum of
the individual fourth-row weights, bounded by $3n2^{-b_N}$.
Without that row the permutation on the whole cell is the
previous permutation times the product of those disjoint cycles
already switched to the next one. This proves the claimed motion
and (2). Cells entirely inside one arc contribute the identity
of isometric contraction.

**⟨1⟩4.** A common increasing grid gives a bound for the
right-hand side of (2) and all the displaced payload words after
normalization.

**Proof.** At stage $j\ge4$ use $q_j=j!$ uniform cells as in
P1-GRID step 4, with physical cell boundaries at
$\lfloor Nl/q_j\rfloor$. Increase the thresholds $N_j$ to give
room for both slots, and impose (2) of P1-MOVE with normalized
error at most $N^{-\Delta_*/k_v+1/j}$ for all the finitely many
grid words of degree at most $j$ at this stage. Such thresholds
exist for all $N\ge N_j$ at this fixed grid. Use the same
state on $N_j\le N<N_{j+1}$ independent of any queries.
At minimum arc fraction $\delta>0$ the cut cells are eventually
distinct and nonadjacent, uniformly in the cuts. Hence all the
good words $v$ have exactly the original nontrivial cycles with
changed positions, giving the same $X_w,R_w^{\rm ram},k_w$.
Also $T_w\ge2^{-3n}$ since the lengths at each junction sum to
$n$. At fixed $w$ the right side of (2) times $N^{X_w}/T_w$
decays faster than any power of $1/N$.

**⟨1⟩5.** The expected normalized continuum value differs from
$D_w(P)z_w$ by a quantity tending uniformly to zero.

**Proof.** The start or end of the effective cell on the grid
is within $2\pi(1/q_j+2/N)$ in angle of the physical cut. At
each of the separated positions the displaced cycles have disjoint
supports. By P1-MOVE step 5 the continuum numbers $\mathcal A(f_v)$
all approach $\mathcal A(f_w)=D_w(P)z_w$ uniformly on the required
compact separated set, even if some of the positions coincide.
A convex average preserves the same error bound. By P1-SHAPE
(2) $D_w(P)$ has a positive minimum and a finite maximum there.

**⟨1⟩6.** The thermal and calibration assertions follow.

**Proof.** Combine steps 3–5. In (1) the absolute value of the
additive error in the parentheses is bounded by the sum of the
following quantities, divided by $D_w(P)$:
$$
 N^{-\Delta_*/k_w+1/j}
  +\max_v|\mathcal A(f_v)-\mathcal A(f_w)|
  +3n\,2^{-b_N+3n} N^{X_w}g_b^{R_w^{\rm ram}} .
\tag{3}
$$
This proves (1), with a modulus-dependent term in place of a
universal power for the second contribution. The factors
$t_{p,\ell,N}$ cancel exactly on unbranched lifts at identical
physical cuts. Step 7 of P1-GRID, using the positive square and
P1-THERM, gives the thermal conclusions with the error of (3).
At fixed separated positions put back the radius factors from
P1-SHAPE (2) to use P1-CAL with positive scales
$t_{p,\ell,N}g_b^{1-\ell}(1/(NR_p))^{x_\ell}$. On an approaching
sequence one may either use the actual positions or take the
limiting geometric factors with their continuous errors.

**⟨1⟩QED.** The exact finite encoding and estimate are steps 1–3.
The diagonal and the uniform limit are steps 4–6. The same
sequence works on each separated compact set before any further
limit of arc positions. The number of active qubits per cell is
$O(1+\log^2 N)$. The extra entanglement in the Bell registers
is deliberately localized. It ensures suppression of unwanted
partial-payload contractions, without any information about
their phases or relative sizes.

## Limits

The known cut-dependent factors can vary on the scale of a
single site. There is no assertion of one-site translation
invariance. The growing grid is qualitative unless the norms in
P1-GRID and the modulus in P1-MOVE are quantitatively controlled.
Arbitrary collisions at a fixed number of lattice sites are
excluded by the stated order of limits.
