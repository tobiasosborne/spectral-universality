# P1-GROUND · Do even all twist amplitudes force the parent dynamics?

[Register](../../dag.md#p1-ground) · Proposed construction and obstruction

**Inputs.** Let a target be **any** ordinary bosonic boundary theory
satisfying [P1-GRID](grid.md) and [P1-MOVE](move.md), including
continuity, finite closed heat sums and the positive boundary vacuum
coefficient $g_b$. Use the actual central charge $c$ of its
[P4-frame](../../glossary.md#p4-frame) scalar for the geometric
factor $D_w(P)$ of [P1-SHAPE](collisions.md) and P1-GRID.
Fix an independent real $c_{\rm raw}>0$. If $c>0$ the choice
$c_{\rm raw}=c$ reproduces the usual powers. For a word $w$ define
$$
 Y_w=\sum_i(\ell_i-1/\ell_i),\quad X_w(c')=c'Y_w/12,\qquad
 R_w^{\rm ram}=\sum_i(\ell_i-1),\qquad z_w=\mathcal Z(X_w^{\rm surf},h_w).
$$
Here $X_w^{\rm surf}$ denotes the oriented source curve, $h_w$
its reference metric, and $i$ runs over all three sets of relative
cycles. The input is a continuum source of **single-copy** boundary
tensors at positive cutoffs. No lattice Hamiltonian or lattice
overlap convergence is assumed.

Use [P1-BLOCK](compression.md), [P1-SLOTS](slots.md),
[P1-CLOCK](clock.md) and [P1-PROGRAM](program.md). Distinguish the
following scopes. The programmed class allows the interaction type
at each site to vary with size and position, within one finite
library with bounded strengths and bounded range. It has a
distinguished origin. It is not the class of translates of one
fixed local interaction.

**Output.** For every sufficiently large $N$ there is an $N$-site
nearest-neighbour spin system of fixed local dimension with a
unique frustration-free ground line. A bounded number of fixed
projectors per site suffice, from a finite library independent of
the theory. Its unit ground vector has, for every fixed replica
order and every word, uniformly on all literal cuts with minimum
arc fraction at least any fixed $\delta>0$,
$$
 W_N(w)=N^{-X_w(c_{\rm raw})}\,D_w(P)
  \left(\prod_i b_{p(i),\ell_i,N}\right)\left(z_w+o_{w,\delta}(1)\right).
                                                                  \tag{1}
$$
The positive factors are local to the indicated cuts and lengths,
bounded above and bounded away from zero at each fixed length,
and one at length one. They may change with the cut and size.
The formula also holds on **qubit rings** with fixed finite range
by step 6. Consequently all the calibrated amplitudes and the
rectangular and signed skew ratios are those of the target.

In contrast, for constants $\alpha,\beta>0$ and all large $N$
the parent Hamiltonian has at least $e^{\alpha N}$ eigenvalues
in $[0,e^{-\beta N^2}]$. Even with the canonical raw powers and
complete twist data this parent fails any circle limit requiring
a finite low-energy count or bounded heat trace after multiplication
of energies by $O(N)$. The theorem gives a state realization and
an obstruction about **dynamics**. It is not a counterexample to
an implication that assumes separate spectral control.

### Proof

**⟨1⟩1.** A slow preliminary spatial cutoff allows the entire
active quantum payload of the all-cut construction to fit in
$o(\log N)$ qubits.

**Proof.** Write $l=\log N$ and take
$M=\lceil e^{l^{1/4}}\rceil$ and $\epsilon=1/M$.
In P1-MOVE (2) and P1-SLOTS use $M$ in place of the inverse
radius parameter. The physical grid is on the **$N$** sites.
Take the common diagonal of P1-SLOTS step 4, with thresholds
on $M$ for the projected interval tensors and the finite grids.
Increase the thresholds so $q_j=j!\le l^{1/8}$ throughout a
stage. Explicitly one may require $q_j\le(\log M)^{1/3}$,
which suffices eventually since $\log M\sim l^{1/4}$.
At fixed stage $M$ tends to infinity and all the required
bounds hold beyond a threshold, so this extra delay is possible.
There is ample physical room in each cell. The active slots
use $O(1+\log^2 M)$ qubits per cell, including the two records
and both sets of Bell registers. Thus the total $s$ is
$O(l^{5/8})$. Select two successive sites at the start of the
first slot as the first two active payload sites. Here “payload”
in P1-PROGRAM means **all** slot data including the records.
The projections and inter-cell amplitudes are chosen before the
program is synthesized.

**⟨1⟩2.** On one data track of P1-CLOCK one can produce a
terminal vector $\widetilde\Phi_N$ with the spin law
$$
 W_{\widetilde\Phi_N}(w)=
   M^{-X_w(c)} g_b^{-R_w^{\rm ram}}D_w(P)
       \left(\prod_i t_{p(i),\ell_i,N}\right)(z_w+o_{w,\delta}(1)),
                                                                  \tag{2}
$$
with $t$ the explicit slot factors of P1-SLOTS.

**Proof.** Apply P1-PROGRAM to the active sites with
$\eta_N=e^{-l^{3/4}}$. Both $s$ and $\log(1/\eta_N)$ are
$o(\log N)$. Every inactive payload site remains a product.
For the ideal vector, P1-SLOTS steps 1–3 are independent of
the spatial placement. Its steps 4–6 apply with $M$ in the
cutoff and error powers and $1/q_j+2/N$ in the positional
error. The right side of the normalized estimate (3) there
tends to zero, uniformly on the stated sets. The additional
error in **this factor's** raw amplitude is at most $2n\eta_N$
by telescoping. Division by $M^{-X_w(c)}$ preserves convergence
since the order is fixed, and the other divisors are bounded
away from zero by P1-SLOTS and P1-SHAPE. This proves (2)
before any other data track is included.

**⟨1⟩3.** The independent pair track changes the cutoff power
in (2) to $N^{-X_w(c_{\rm raw})}$.

**Proof.** Use P1-PROGRAM (1) with
$$
  D_N=(c_{\rm raw}\log N-c\log M)/12 .
$$
This has the required positive limiting ratio to $\log N$.
The product of its pair factors is
$N^{-X_w(c_{\rm raw})} M^{X_w(c)}(1+o_w(1))$. All three
tracks of this part and the prepared slot data are a tensor
product at the end. Finite spin overlaps multiply exactly under
such on-site products by independent index summation. Thus the
errors of the sparse computation have already been divided
by their own scale in step 2. They never have to compete with
$N^{-X_w(c_{\rm raw})}$ in absolute norm. The pair placements
in P1-PROGRAM apply equally to cuts in the unused end remainder.
The static type list is still finite.

**⟨1⟩4.** The actual ground state satisfies (1).

**Proof.** By P1-PROGRAM the data fit in fewer than $N-2$
instructions eventually. Pad by identities and use P1-CLOCK
steps 1–3 with $b=\lceil l^2\rceil$. It gives a unique ground
line, with a vector differing by at most $2^{1-b}$ from the
terminal data times the terminal clock. At the specified cuts
at most one junction intersects the final $b$-site clock
segment, for all sufficiently large $N$. Its pure bipartite
state contributes one power sum $u_{p,k,N}$ per cycle at that
junction, by Schmidt contraction as in [P1-CAL](calibrate.md)
step 1. Its Schmidt rank is at most two, so
$2^{1-k}\le u_{p,k,N}\le1$. Use $u=1$ elsewhere.
Take $b_{p,k,N}=g_b^{1-k}t_{p,k,N}u_{p,k,N}$ in (1).
The clock truncation costs at most $2n\,2^{1-b}$ in a raw
amplitude, smaller than every inverse polynomial. Combine
steps 2–3 and divide by the bounded geometric and local factors.
The $o(1)$ in (1) is additive inside the parentheses, also at
zeros.

**⟨1⟩5.** The claimed low-energy count and spectral failure hold.

**Proof.** P1-CLOCK step 4 gives at least $2^{dN}$ levels at
most $C N4^{-(N-1)(2N+1)}$ for the fixed positive number $d$
of data qubits per site. This is the asserted bound with, for
example, $\alpha=(\log 2)/2$ and $\beta=\log 2$ for large $N$.
At fixed positive heat time, multiplying by $O(N)$ leaves a
contribution at least $e^{\alpha N}(1-o(1))$. Counting only
levels above the unique ground state loses one. Shifting the
rescaled ground energy by a bounded amount cannot restore a
bounded heat sum.

**⟨1⟩6.** A constant-size qubit representation gives (1) on all
sufficiently large qubit rings with fixed range.

> **⟨2⟩1.** Take a block of $a$ qubits per programmed site, with
> fixed $a$, separate bits for each data register and a fixed
> computational-basis encoding of the clock. On $N$ qubits use
> $N'=\lfloor N/a\rfloor$ programmed sites and fix the remaining
> fewer than $a$ bits in zero.
>
> **Proof.** Add a local projector forbidding unused clock
> basis words in each block. Extend each original projector on
> the code subspace of its support by zero off that local
> subspace. This is still an orthogonal projector. The common
> kernel is exactly the encoded original one since the code
> penalties are present. All terms have range at most $2a$
> on the line. The original low-energy trial space embeds
> isometrically with unchanged quadratic form. Thus the
> exponential count persists with smaller positive constants.
>
> **⟨2⟩2.** At literal qubit cuts the limiting formula changes
> only by bounded positive local factors and vanishing errors.
>
> **Proof.** In the terminal approximation, a cut through a
> block assigns its single slot-data bit to one side or the
> other. On that track this is just a literal cut of the
> programmed ring, up to $O(1/N')$ in angle. Therefore (2)
> applies and the continuous geometric factor changes by
> $1+o_{w,\delta}(1)$ by P1-SHAPE. On the pair track, splitting
> the block changes membership of at most the two incident
> pairs, each contributing a positive power sum between
> $2^{1-k}$ and one, or its reciprocal for removal. A pair
> cannot meet two separated junctions. Thus compared with
> step 3 the correction is a bounded factor at this cut and
> length only. The marker string remains a product.
> For the clock sum, the head may lie strictly to the left,
> strictly to the right, or in this one split block. Each of
> the first two groups is product across that cut as in
> P1-CLOCK. In the last group the position is fixed and its
> encoding is a basis string. Hence the rank is at most three,
> giving the same conclusion for the clock factor. Near the
> cyclic seam the remainder bits are product and can be
> assigned either way. All these corrections are local.
> Finally $(N')^{-X_w(c_{\rm raw})}$ differs from
> $N^{-X_w(c_{\rm raw})}$ by
> $a^{X_w(c_{\rm raw})}(1+o(1))$, itself a product of
> fixed positive cycle factors up to the vanishing error.
>
> **⟨2⟩QED.** The two steps preserve the claimed finite library,
> bounded range, uniqueness, uniformity on separated triples
> and spectral obstruction. The exponentially small clock
> approximation in step 4 stays superpolynomial in the new size.

**⟨1⟩7.** The normalized lifts and calibrated closed amplitudes
are those of the target even when $c_{\rm raw}\ne c$.

**Proof.** At fixed identical cuts the products of all positive
local factors and all cutoff powers balance on unbranched lifts.
The metric factors use the **true** target $c$ and multiply by
the appropriate power by [P1-LIFT](lifts.md) step 2 and
P1-SHAPE. The square base is nonzero, so the ratio argument
in [P1-THERM](thermal.md) applies. For arbitrary words incorporate
$N^{-(c_{\rm raw}/12)y_k}$ and the radius correction
$R_p^{-x_k}$ into the positive local factors, with
$y_k=k-1/k$, and use P1-CAL (2) in the true geometric frame.
The sign and occurrence order of the measured cuts are the same
at every size of each comparison. In particular adjusting a
raw slope is independent of changing the geometric coefficient
used in the smooth compatibility tests.

**⟨1⟩QED.** Steps 1–4 construct the programmed ground states,
step 5 proves the independent failure of spectral convergence,
step 6 proves the qubit version and step 7 proves the full
amplitude claim. The limit fixes the word before taking $N$
large. The slow grid and threshold choices need no inversion
of measured overlaps.

## Physical interpretation

The unmarked closed measurements see a theory supplied by the
boundary tensors. The generator on its full bosonic circle space
is not identified with a rescaled version of this engineered
Hamiltonian. Even knowing a unique ground state, a bounded
finite-range realization and **every** fixed-word amplitude is
insufficient for that claim in this programmed class. The result
does not settle the implication for a fixed translation-invariant
chain. It assumes the ordinary continuum boundary axioms on the
target, and supplies no independent verification for a named
critical chain.
